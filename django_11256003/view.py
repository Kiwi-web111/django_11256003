from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

def whoamI(request):
    now  = datetime.now()
    return HttpResponse(
        f'''
<html>
<body>
<h1>台北商業大學</h1>
<label>五專資管科</label>

<h4>11256003</h4>
<h5>林彥承</h5>
</body>
</html>

        '''
    )
 