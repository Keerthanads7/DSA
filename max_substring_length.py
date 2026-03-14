class MaxSubstringLength:
    def max_substring_length(self,s):
        max_length = 0
        string = ""
        string_list = []
        for i in s:
            if i not in string:
                string += i
                max_length = max(max_length,len(string))
                string_list.append(string)
            else:
                string = string.split(i)[1] + i
        return max_length,max(string_list,key=len)

if __name__ == "__main__":
    s = "abcabcbbacdef"
    obj = MaxSubstringLength()
    print(obj.max_substring_length(s)) #ouput (6, 'acdef')