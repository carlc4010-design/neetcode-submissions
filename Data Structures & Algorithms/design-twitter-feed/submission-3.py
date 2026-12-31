class Twitter:

    def __init__(self):
        self.time = 0
        self.post = defaultdict(list)
        self.following = defaultdict(set)     

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time +=1
        self.post[userId].append((-self.time,tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        followlist = self.following[userId]
        followlist.add(userId)
        res = []
        h = []
        for c in followlist:
            h.extend(self.post[c][-10:])
        heapq.heapify(h)
        while h and len(res)<10:
            _,content = heapq.heappop(h)
            res.append(content)
        return res
        # for c in followlist:t
        #     postlist = self.post[c]
        #     i = len(self.post[c]) - 1
        #     if postlist:
        #         time,content = postlist[i]
        #         h.append((-time,i,c,content))
        # heapq.heapify(h)
        # while h and len(res) < 10:
        #         _,i,c,content= heapq.heappop(h)
        #         res.append(content)
        #         postlist = self.post[c]
        #         if i>0:
        #             time,content = postlist[i-1]
        #             heapq.heappush(h,(-time,i-1,c,content))
        # return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
