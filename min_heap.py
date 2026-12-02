class Min_Heap():
  def __init__(self):
    self.pq = []

  def __len__(self):
    return len(self.pq)

  def enqueue(self, node):
    self.pq.append(node)
    self.sift_up(len(self.pq)-1)

  def sift_up(self, curr):
    parent = (curr -1) // 2
    while parent >= 0 and self.pq[parent][1] > self.pq[curr][1]:
      self.pq[parent], self.pq[curr] = self.pq[curr], self.pq[parent]
      curr = parent
      parent = (curr-1) // 2

  def dequeue(self):
    if len(self.pq) == 0:
      return None

    min_node = self.pq[0]
    self.pq[0] = self.pq[-1]
    self.pq.pop()
    self.sift_down(0)
    return min_node

  def sift_down(self, curr):

    n = len(self.pq)
    left = 2*curr + 1
    right = 2*curr + 2
    min_idx = curr

    if left < n and self.pq[left][1] < self.pq[min_idx][1]:
      min_idx = left
    if right < n and self.pq[right][1] < self.pq[min_idx][1]:
      min_idx = right

    if min_idx != curr:
        self.pq[curr], self.pq[min_idx] = self.pq[min_idx], self.pq[curr]
        self.sift_down(min_idx)