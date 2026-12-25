CSS = """
*{box-sizing:border-box}
body{margin:0;background:#f2f5f7;color:#172e3b;font:16px/1.5 system-ui,sans-serif}
main{width:min(960px,92%);margin:3rem auto}
header,footer{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
header{border-bottom:2px solid #163849;padding-bottom:1rem}
strong{font-size:1.3rem;letter-spacing:-.04em}
small,footer,p{color:#506373}
h1{font-size:clamp(2rem,6vw,3.8rem);letter-spacing:-.05em;line-height:1.1;margin:2.5rem 0 1rem}
h2{font-size:1.15rem;margin:2rem 0 .65rem}
.pass,.review{padding:.35rem 1rem;border-radius:20px;font-weight:bold}
.pass{color:#065741;background:#cff5e4}.review{color:#89300d;background:#ffe4cc}
section{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:12px}
article,div{background:white;border:1px solid #d6e0e5;border-radius:14px;overflow:auto}
article{padding:1.2rem}b{display:block;font:600 2rem/1.4 system-ui}
table{width:100%;border-collapse:collapse;text-align:left;font-variant-numeric:tabular-nums}
th,td{padding:12px 16px;border-bottom:1px solid #e6ecf0}
th{background:#e5edf1;font-size:.85rem}code{color:#075a65}
footer{margin-top:2rem;font-size:.85rem}
@media print{
 body{background:white;font-size:10pt}main{width:100%;margin:0}
 div{overflow:visible}tr,article{break-inside:avoid}h2{break-after:avoid}
 thead{display:table-header-group}
}
"""
