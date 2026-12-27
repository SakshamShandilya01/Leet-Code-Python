class Solution(object):
    def reorderedPowerOf2(self, n):
        c = collections.Counter(str(n))
        return any(c == collections.Counter(str(1 << i)) for i in xrange(30))
        