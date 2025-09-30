import random
class RPC():
     def play(self,ui): 
          ci = ["rock", "paper","scissor"]
          self.ci = random.choice(ci)
          self.ui = ui
          if self.ui == self.ci:
               return f"Tie Computer Choses\n{self.ci}" 
          elif self.ui == "rock" and self.ci == "scissor" or self.ui == "paper" and self.ci == "rock" or self.ui == "scissor" and self.ci == "paper":
               return f"YOU WIN Computer Choses\n{self.ci}"
          else:
               return f"COMPUTER WIN Computer Choses \n {self.ci} "
