#  find Longest Common Prefix


def LongestPrefix(strs):
  prefix = strs[0];
  
  for word in strs:
    while not word.startswith(prefix):
      prefix =prefix[:-1]
      
    
  return prefix


strs=["car","carwala", "care" ]
print(LongestPrefix(strs))