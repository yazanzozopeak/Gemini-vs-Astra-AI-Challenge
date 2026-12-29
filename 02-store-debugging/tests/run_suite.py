"""Private result collector: a failed subtest counts once against its parent test."""
import json
from pathlib import Path
import sys
import unittest

class Results(unittest.TextTestResult):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.outcomes={}

    def _record(self,test,outcome):
        key=test.id()
        severity={"ok":0,"pending":1,"skipped":2,"FAIL":3,"ERROR":4}
        prev=self.outcomes.get(key,"ok")
        if prev=="pending" or severity[outcome]>=severity[prev]:
            self.outcomes[key]=outcome

    def startTest(self,test):
        self._record(test,"pending")
        super().startTest(test)

    def addSuccess(self,test):
        if self.outcomes.get(test.id())=="pending":
            self._record(test,"ok")
        super().addSuccess(test)

    def addFailure(self,test,err):
        self._record(test,"FAIL")
        super().addFailure(test,err)

    def addError(self,test,err):
        self._record(test,"ERROR")
        super().addError(test,err)

    def addSkip(self,test,reason):
        self._record(test,"skipped")
        super().addSkip(test,reason)

    def addSubTest(self,test,subtest,err):
        if err:
            self._record(test,"FAIL" if issubclass(err[0],test.failureException) else "ERROR")
        super().addSubTest(test,subtest,err)

if __name__=="__main__":
    suite=unittest.defaultTestLoader.discover(str(Path(__file__).resolve().parent/"tests"))
    r=unittest.TextTestRunner(verbosity=2,resultclass=Results).run(suite)
    print("STORE_JUDGE_RESULT="+json.dumps(r.outcomes,sort_keys=True))
    sys.exit(0 if r.wasSuccessful() else 1)
