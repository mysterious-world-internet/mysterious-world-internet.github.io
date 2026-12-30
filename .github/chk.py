import io, hashlib
src = io.open('/tmp/u.py', encoding='utf-8').read()
head = src.split('\ndef main():')[0]
ns = {}
exec(compile(head, 'u', 'exec'), ns)
g = io.open('gen.py', encoding='utf-8').read()
out = []
out.append('newpages md5 ' + ns['md5'](ns['NEWPAGES']))
for i, (old, new) in enumerate(ns['GEN_OPS']):
    c = g.count(old)
    out.append('op %d oldcount %d newlen %d' % (i, c, len(new)))
    if c != 1:
        break
    g = g.replace(old, new, 1)
    out.append('after %d sha1 %s len %d' % (i, hashlib.sha1(g.encode()).hexdigest(), len(g.encode())))
io.open('.github/diag.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
io.open('.github/gen_new.txt', 'w', encoding='utf-8').write(g)
