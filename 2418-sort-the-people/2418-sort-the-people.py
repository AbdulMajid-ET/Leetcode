class Solution(object):
    def sortPeople( self, names, heights ):
        people = []
        for i in range(len(names)):
            people.append([heights[ i ], names[ i ]])

        people.sort( reverse=True )

        result = []
        for person in people:
            result.append(person[ 1 ])

        return result

'''
These are the steps i did to complete the qeustions:
1) Pair each height with its name
2) Sort descending by height
3) Collect only the names in the sorted order
'''