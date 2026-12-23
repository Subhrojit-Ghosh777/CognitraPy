\# CognitraPy



\*\*A knowledge consistency checking library for Python.\*\*



Created by \*\*Subhrojit Ghosh\*\*.



CognitraPy is an open-source Python library designed to help users store information and detect conflicting facts.



\## Features



\- Store information by topic.

\- Detect conflicting values.

\- Keep track of previously stored information.

\- Simple Python interface.



\## Installation



Coming soon!



\## Quick Example



```python

from cognitrapy import CognitraChecker



checker = CognitraChecker()



print(checker.add("Population", "100 million"))

print(checker.add("Population", "200 million"))



print(checker.show())

```



\## Project Status



CognitraPy is currently under development.



\## Author



\*\*Subhrojit Ghosh\*\*



\## License



MIT License

