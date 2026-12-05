i mainly put code here and import it with a python command using the raw code link

altough ill probably just use it as a codebase

command:
```python
exec(__import__('requests').get('LINK-HERE').text)
```
or if you import `requests` beforehand:
```python
exec(requests.get('LINK-HERE').text)
```

also the name means "single line to multi line imports"
