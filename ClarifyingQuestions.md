![image.png](attachment:21e372e3-cb58-4241-a863-095083a749ce:image.png)

**repeat the question**

**ask clarifying questions**

**use examples**

**brainstorm solution ideas**

**implement your solution**

**Debug your solution**

0)Can I assume the input fits in memory?/Does the input fit in memory?

1)Are the input values already sorted? 

sort - sorted

## `list.sort()`

### ✅ What it does

- Sorts **the original list**
- **Returns `None`**

```python
nums = [3,1,2]
nums.sort()
print(nums)# [1, 2, 3]

```

```python
result = nums.sort()
print(result)# None

```

2)Can the values contain duplicates?

## `sorted()`

### ✅ What it does

- Works on **any iterable**
- **Returns a new list**
- Does **not** change the original object

```python
nums = [3,1,2]
new_nums =sorted(nums)

print(nums)# [3, 1, 2]
print(new_nums)# [1, 2, 3]

```

```python
sorted("cba")# ['a', 'b', 'c']
sorted((3,1,2))# [1, 2, 3]

```

### 🔹 Key points

- Works on lists, tuples, strings, sets, etc.
- Uses extra memory
- Safer when you want to preserve original data

---

---

3)Could there be negative numbers?

4)Can I assume that the type of the output will be an integer?

5)Is there a size limit to the size of the array?

Can I reuse a value twice?

![image.png](attachment:3cd98679-b9c5-4c61-a51b-2feb6b6f1c4d:image.png)

![image.png](attachment:7e8a0574-661b-4c2d-83a2-40421b1b639a:image.png)

![image.png](attachment:39e29931-852d-4d92-bab7-9ba89fd46ce2:image.png)

![image.png](attachment:906c0413-1556-4462-abb5-f54e714f2fbe:image.png)

![image.png](attachment:e0fcb0c1-ae3e-4d23-ad0f-a619d4ec78a5:image.png)

![image.png](attachment:9477f1ab-320a-4fd4-a5cf-0b3acf2abc17:image.png)

![image.png](attachment:b9cf1bc1-27e9-4b41-bfcc-6ba27a729a95:image.png)

![image.png](attachment:50d11dab-11ab-4dd8-8eb8-3dcef533c28d:image.png)

![image.png](attachment:4c1f8c10-c2fe-4083-84d5-d4b301725285:image.png)

summary report

![image.png](attachment:eebefc69-33c2-4981-9e51-ad9f0ef505ab:image.png)

![image.png](attachment:c0d093b4-3d5d-4d20-8475-8272b324e56d:image.png)

mp = {}
for i, num in enumerate(nums):
if target - num in mp:
return [i, mp[target - num]]
mp[num] = i

I need to work really hard, then it’s not only about money. You need more money to buy.