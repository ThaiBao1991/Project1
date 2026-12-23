<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%@ page import="java.util.*,vnm.imart.wf.addon.edp.com.StringUtils,vnm.imart.wf.addon.edp.com.DataPacket"%>
<%@ taglib prefix="imartj2ee" uri="http://www.intra-mart.co.jp/taglib/core/framework" %>
<%@ taglib prefix="imarttag" uri="http://www.intra-mart.co.jp/taglib/foundation/imarttag" %>
<%@ taglib prefix="imart" uri="http://www.intra-mart.co.jp/taglib/core/standard" %>
<%@ taglib prefix="workflow" uri="http://www.intra-mart.co.jp/taglib/imw/workflow" %>
<%@ taglib prefix="im-master" uri="http://www.intra-mart.co.jp/taglib/im-master" %>
<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" "http://www.w3.org/TR/html4/loose.dtd">
<html>
<head>
<meta http-equiv='Content-Type' content='text/html; charset=UTF-8'/>
<title>Xem Trước Văn Bản Trình ký</title>
<link href="/imart/sprist/sep/csjs/common/jquery-ui.css" rel="stylesheet" type="text/css" />
<link href="/imart/sprist/sep/csjs/common/cmxform.css" rel="stylesheet" type="text/css" />
<link rel="stylesheet" type="text/css" href="/imart/workflow/css/skin/blue/workflow.css">
<script src="/imart/sprist/sep/csjs/common/jquery.min.js" type="text/javascript" charset="UTF-8"></script>
<script src="/imart/sprist/sep/csjs/common/jquery-ui.min.js" type="text/javascript" charset="UTF-8"></script>
<script src="/imart/sprist/sep/csjs/common/jquery.validate.min.js" type="text/javascript" charset="UTF-8"></script>
<script src="/imart/sprist/sep/csjs/common/jquery.maskedinput.min.js" type="text/javascript" charset="UTF-8"></script>
<script src="/imart/sprist/sep/csjs/common/vnmscript.js" type="text/javascript" charset="UTF-8"></script>
<script language="javascript" src="/imart/csjs/im_ajax_request.js"></script>
<script language="javascript" src="/imart/csjs/im_jssp_rpc.js"></script>
<script type="text/javascript" src="/imart/csjs/im_code_point_util.js"></script>
<script type="text/javascript" src="/imart/workflow/csjs/common.js"></script>
<script language="javascript" src="/imart/csjs/im_ajax_request.js"></script>
<script language="javascript" src="/imart/csjs/im_jssp_rpc.js"></script>
<script type="text/javascript" src="/imart/csjs/im_json.js"></script>
<script type="text/javascript" src="/imart/csjs/im_window.js"></script>
<script type="text/javascript" src="/imart/workflow/csjs/workflow_proc.js"></script>

<imarttag:imartDesignCss/>
<workflow:workflowOpenPageCsjs/>
<imdesign:imartDesignCss />
</head>
<%
	String iFileId = (String)request.getAttribute("iFileId");
%>
<body>
<div id="spFileName"></div>
<!--<embed src="/imart/vdmupload/esign/temp/HelloTest11.pdf#toolbar=1&navpanes=0&scrollbar=0" id="pdfView" type="application/pdf" width="100%" height="670" />-->
<script language="javascript">
	$(document).ready(function() {
		var iFileId = "<%=iFileId%>"
		//document.getElementById(spFileName).innerHTML = "<embed src='//localhost:81/vdmupload/test/HelloTest11.pdf#toolbar=1&navpanes=0&scrollbar=0' id='pdfView' type='application/pdf' width='100%' height='670' />";
		document.getElementById("spFileName").innerHTML = "<embed type='application/pdf' src='/imart/vdmupload/esign/review/"+iFileId+".pdf#toolbar=0&navpanes=0&scrollbar=0' width='100%' height='1070'>";
		//document.getElementById("spFileName").innerHTML = "<embed type='application/pdf' src='/imart/vdmupload/esign/securityfile/2022/"+iFileId+".pdf#toolbar=1&navpanes=0&scrollbar=0' width='100%' height='1070'>";
	});
	if (document.layers) {
            //Capture the MouseDown event.
            document.captureEvents(Event.MOUSEDOWN);

            //Disable the OnMouseDown event handler.
            document.onmousedown = function () {
                return false;
            };
        }
        else {
            //Disable the OnMouseUp event handler.
            document.onmouseup = function (e) {
                if (e != null && e.type == "mouseup") {
                    //Check the Mouse Button which is clicked.
                    if (e.which == 2 || e.which == 3) {
                        //If the Button is middle or right then disable.
                        return false;
                    }
                }
            };
        }

        //Disable the Context Menu event.
        document.oncontextmenu = function () {
            return false;
        };
</script>
</body>
</html>