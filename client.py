## imports
import httpx


## very very bland error handler (temporary)
class ClientError(Exception):
    pass


## response handler
class Response:
    ## this takes the response and stores it in the class
    def __init__(self, res):
        self._res=res
        self.status=res.status_code
        self.text=res.text
        self.headers=res.headers

    ## this is a helper function to get the json response
    def json(self):
        try:
            return self._res.json()
        except httpx.DecodingError:
            raise ClientError("err! no json returned")


## client class, which will be used to send requests to the server :D still very basic
class N3Client:
    ## constructor, which has the headers and the methods that the client uses
    def __init__(self):
        self.headers={"authorization":"httpx/n3orage(0.1.0)"}
        self.methods={"GET":httpx.get,"POST":httpx.post,"PUT":httpx.put,"DELETE":httpx.delete,"PATCH":httpx.patch}
        self.timeout=10
        
    ## this is the main thing, it takes the method and the url, and BOOM! request :D
    def send(self,method,url,headers=None,json=None,data=None,params=None):
        if method in self.methods:
            updated_headers=self.headers.copy()
            if headers:updated_headers.update(headers)
            func=self.methods[method]
            kwargs={"headers":updated_headers,"params":params}
            if method in ["POST","PUT","PATCH"]:
                if json is not None:kwargs["json"]=json
                if data is not None:kwargs["data"]=data
            res=func(url,**kwargs,timeout=self.timeout)
            return Response(res)
        else:
            raise ClientError("err! invalid method => "+method)
