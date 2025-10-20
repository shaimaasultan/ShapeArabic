def shape_arabic(text):
    # Presentation forms: (isolated, final, initial, medial)
    forms = {
        'ا': ('\uFE8D', '\uFE8E', '\uFE8D', '\uFE8E'),
        'أ': ('\uFE83', '\uFE84', '\uFE8D', '\uFE8E'),
        'إ': ('\uFE87', '\uFE88', '\uFE87', '\uFE88'),
        'ب': ('\uFE8F', '\uFE90', '\uFE91', '\uFE92'),
        'ت': ('\uFE95', '\uFE96', '\uFE97', '\uFE98'),
        'ث': ('\uFE99', '\uFE9A', '\uFE9B', '\uFE9C'),
        'ج': ('\uFE9D', '\uFE9E', '\uFE9F', '\uFEA0'),
        'ح': ('\uFEA1', '\uFEA2', '\uFEA3', '\uFEA4'),
        'خ': ('\uFEA5', '\uFEA6', '\uFEA7', '\uFEA8'),
        'د': ('\uFEA9', '\uFEAA', '\uFEA9', '\uFEAA'),
        'ذ': ('\uFEAB', '\uFEAC', '\uFEAB', '\uFEAC'),
        'ر': ('\uFEAD', '\uFEAE', '\uFEAD', '\uFEAE'),
        'ز': ('\uFEAF', '\uFEB0', '\uFEAF', '\uFEB0'),
        'س': ('\uFEB1', '\uFEB2', '\uFEB3', '\uFEB4'),
        'ش': ('\uFEB5', '\uFEB6', '\uFEB7', '\uFEB8'),
        'ص': ('\uFEB9', '\uFEBA', '\uFEBB', '\uFEBC'),
        'ض': ('\uFEBD', '\uFEBE', '\uFEBF', '\uFEC0'),
        'ط': ('\uFEC1', '\uFEC2', '\uFEC3', '\uFEC4'),
        'ظ': ('\uFEC5', '\uFEC6', '\uFEC7', '\uFEC8'),
        'ع': ('\uFEC9', '\uFECA', '\uFECB', '\uFECC'),
        'غ': ('\uFECD', '\uFECE', '\uFECF', '\uFED0'),
        'ف': ('\uFED1', '\uFED2', '\uFED3', '\uFED4'),
        'ق': ('\uFED5', '\uFED6', '\uFED7', '\uFED8'),
        'ك': ('\uFED9', '\uFEDA', '\uFEDB', '\uFEDC'),
        'ل': ('\uFEDD', '\uFEDE', '\uFEDF', '\uFEE0','\uFEFC'),
        'م': ('\uFEE1', '\uFEE2', '\uFEE3', '\uFEE4'),
        'ن': ('\uFEE5', '\uFEE6', '\uFEE7', '\uFEE8'),
        'ه': ('\uFEE9', '\uFEEA', '\uFEEB', '\uFEEC'),
        'و': ('\uFEED', '\uFEEE', '\uFEED', '\uFEEE'),
        'ي': ('\uFEF1', '\uFEF2', '\uFEF3', '\uFEF4'),
        'ء': ('\uFE80', '\uFE80', '\uFE80', '\uFE80'),
        'ى': ('\uFEEF', '\uFEF0', '\uFEEF', '\uFEF0'),
        'ة': ('\uFE93', '\uFE94', '\uFE93', '\uFE94'),
    }

    def shape_word(word):
        rtl_word = word[::-1]  # reverse for RTL processing
        if word in ['\n' , ',' , '.',':','?','"','`','\\','|' , '//']:
            return word
            
        shaped = ""
        i = 0
        while i < len(rtl_word):
            c = rtl_word[i]
            if c not in forms:
                i += 1
                continue  # skip unknown characters like \x00


            # In RTL: visual prev = next in original, visual next = prev in original
            visual_prev = rtl_word[i + 1] if i + 1 < len(rtl_word) else 'None'
            visual_next = rtl_word[i - 1] if i > 0 else 'None'
         
            if c == 'ا' and visual_prev == 'ل' :
                shaped += '\uFEFC'  # final form of "لا"
                i += 2  # skip both 'ا' and 'ل'
                continue

            if visual_prev =="None":
                connects_prev = False
            else:
                connects_prev = True
            if visual_next =="None":
                connects_next = False
            else:   
                connects_next = True

            if visual_next in ['،' , '.' , "'" , ':','?',';','`' ] and visual_prev != 'None':
                shaped += forms[c][1]  # force initial form
            elif c == 'ل' and visual_next  == 'ا' and  visual_prev != 'None' and i == len(rtl_word)-1:
                shaped += forms[c][4]  # force initial form
            elif c == 'ل' and visual_next  == 'ا' and  visual_prev == 'ا' :
                shaped += forms[c][4]  # force initial form
            elif visual_prev  == 'ا'and  visual_next != 'None':
                shaped += forms[c][2]  # force initial form
            elif  visual_prev  == 'ا' and  visual_next == 'None':
                shaped += forms[c][0]  # force initial form
            elif  visual_prev in ['ز','ر','ذ','د' , 'و' , 'إ' ,'ا' , 'أ'] and  visual_next != 'None':
                shaped += forms[c][2]  # force initial form
            elif  visual_prev in ['ز','ر','ذ','د' , 'و' , 'إ' , 'أ']  and  visual_next == 'None' and c == 'ا' :
                shaped += forms[c][0]  # force initial form
            elif  visual_prev in ['ا' , 'إ' , 'أ']  and  visual_next == 'None' and c in['ا' ,'و' , 'ب' , 'ن' , 'م' , 'ي' ]  :
                shaped += forms[c][0]  # force initial form
            elif  c in ['ا' , 'إ' , 'أ']  and  visual_prev == 'None'   :
                shaped += forms[c][0]  # force initial form
            else:
                if c in forms:
                    if connects_prev and connects_next:
                        shaped += forms[c][3]  # medial
                    elif connects_prev:
                        shaped += forms[c][1]  # final
                    elif connects_next:
                        shaped += forms[c][2]  # initial
                    else:
                        shaped += forms[c][0]  # isolated
                else:
                    shaped += c
            i += 1
        return shaped

    # Split by space, shape each word (RTL-aware), then reverse word order for full RTL
    lines = text.split('\n')
    corrected = '\n'.join(reversed(lines))
    
    words = []
    for line in corrected.split('\n'):
        words.extend(line.split(' '))
        words.extend('\n')

    shaped_words = [shape_word(word) for word in words[::-1]]
    return ' '.join(shaped_words)