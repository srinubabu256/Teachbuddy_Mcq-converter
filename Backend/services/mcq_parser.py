import re

class MCQParser:
    @staticmethod
    def parse(lines):
        questions = []
        current_q = {"question_text": ""}
        
        opt_pattern = re.compile(r"(?:^|\s+)([A-Da-d])[\.\)]\s*(.*?)(?=(?:\s+[A-Da-d][\.\)]\s*)|$)", re.IGNORECASE)
        ans_pattern = re.compile(r"^(?:Answer|Ans|Correct Option|Ans\.|Answer:)[:\-]?\s*([a-dA-D])", re.IGNORECASE)
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            ans_match = ans_pattern.match(line)
            if ans_match:
                current_q["correct_option"] = ans_match.group(1).upper()
                continue
                
            opts = list(opt_pattern.finditer(line))
            if opts and opts[0].start() == 0:
                for match in opts:
                    opt_letter = match.group(1).lower()
                    opt_text = match.group(2).strip()
                    if opt_letter == 'a': current_q["option_a"] = opt_text
                    if opt_letter == 'b': current_q["option_b"] = opt_text
                    if opt_letter == 'c': current_q["option_c"] = opt_text
                    if opt_letter == 'd': current_q["option_d"] = opt_text
            else:
                if "option_a" in current_q or "option_b" in current_q:
                    current_q["question_text"] = current_q["question_text"].strip()
                    questions.append(current_q)
                    current_q = {"question_text": line}
                else:
                    if current_q["question_text"]:
                        current_q["question_text"] += "\n" + line
                    else:
                        current_q["question_text"] = line
                        
        if "option_a" in current_q or current_q["question_text"].strip():
            current_q["question_text"] = current_q["question_text"].strip()
            questions.append(current_q)
            
        for q in questions:
            for key in ["option_a", "option_b", "option_c", "option_d", "correct_option"]:
                if key not in q:
                    q[key] = ""
                    
        return questions