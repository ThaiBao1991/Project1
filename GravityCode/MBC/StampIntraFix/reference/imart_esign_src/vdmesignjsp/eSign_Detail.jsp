<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%@ page import="java.util.*,vnm.imart.wf.addon.edp.com.StringUtils,vnm.imart.wf.addon.edp.com.DataPacket,jp.co.intra_mart.im_workflow.vnm.plugin.utility.ListAccess"%>
<%@ taglib prefix="imartj2ee" uri="http://www.intra-mart.co.jp/taglib/core/framework" %>
<%@ taglib prefix="imarttag" uri="http://www.intra-mart.co.jp/taglib/foundation/imarttag" %>
<%@ taglib prefix="imart" uri="http://www.intra-mart.co.jp/taglib/core/standard" %>
<%@ taglib prefix="workflow" uri="http://www.intra-mart.co.jp/taglib/imw/workflow" %>
<%@ taglib prefix="im-master" uri="http://www.intra-mart.co.jp/taglib/im-master" %>
<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" "http://www.w3.org/TR/html4/loose.dtd">
<html>
<head>
<meta http-equiv='Content-Type' content='text/html; charset=UTF-8'/>
<title>Văn Bản Ký Điện Tử</title>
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
<%@include file="eSign_CommonList.jsp" %>
<style TYPE="text/css" media="all">
input:focus {
    background-color: #e6ccff;
}

textarea:focus {
    background-color: #e6ccff;
}

select:focus {
    background-color: #e6ccff;
}
</style>
<imarttag:imartDesignCss/>
<workflow:workflowOpenPageCsjs/>
<imdesign:imartDesignCss />
</head>
<body>
<form method="post" name="formVM" id="formVM" action="">
	<table class="table_border_bg" width="100%">
		<tbody>
			<tr>
				<td class="titlebar" colspan="4" noWrap>
					<div id="divTitle"><%=strArrLabel[74]%><div>
				</td>
			</tr>
			<tr>
				<td class="list_title_bg" width="20%"><%=strArrLabel[3]%></td>
				<td class="list_title_bg" width="30%">
					<%=DocSeqNo%>
				</td>
				<td class="list_title_bg" width="20%"><%=strArrLabel[4]%></td>
				<td class="list_title_bg" width="30%">
					<%=CreateDeptName%>
				</td>
			</tr>
			<tr>
				<td class="list_title_bg"><%=strArrLabel[5]%></td>
				<td class="list_title_bg">
					<%=CreateDate%>
				</td>
				<td class="list_title_bg"><%=strArrLabel[6]%></td>
				<td class="list_title_bg">
					<%=CreateUser%>
				</td>
			</tr>
			<tr>
				<td class="list_title_bg"><%=strArrLabel[8]%></td>
				<td class="list_title_bg">
					<%=AutonomyCode%>
				</td>
				<td class="list_title_bg"><%=strArrLabel[9]%></td>
				<td class="list_title_bg">
					<%=DesiredDate%>
				</td>
			</tr>
			<tr>
				<td class="list_title_bg"><%=strArrLabel[10]%></td>
				<td class="list_title_bg">
					<select style="width: 90%" name="cboClassify" id="cboClassify">
						<option value="1"><%=strArrLabel[32]%></option>
						<option value="2"><%=strArrLabel[33]%>i</option>
						<option value="3"><%=strArrLabel[34]%></option>
						<option value="4"><%=strArrLabel[35]%></option>
					</select>
					<%if(!Classify.equals("")){
					%>
					<script>
						document.getElementsByName("cboClassify")[0].value = "<%=Classify%>";
					</script>
					<%
					}
					%>
				</td>
				<td class="list_title_bg"><%=strArrLabel[11]%></td>
				<td class="list_title_bg">
					<input size="5" id="edtPageFrom" name="edtPageFrom" value="<%=PageFrom%>" maxlength="50" class="numericOnly"> ~ 
					<input size="5" id="edtPageTo" name="edtPageTo" value="<%=PageTo%>" maxlength="50" class="numericOnly">
				</td>
			</tr>
			<tr>
				<td class="list_title_bg"><%=strArrLabel[12]%></td>
				<td class="list_title_bg">
					<select style="width: 90%" name="cboSearchScope" id="cboSearchScope">
						<option value="1"><%=strArrLabel[36]%></option>
						<option value="2"><%=strArrLabel[37]%></option>
						<option value="3"><%=strArrLabel[38]%></option>
					</select>
					<%if(!SearchScope.equals("")){
					%>
					<script>
						document.getElementsByName("cboSearchScope")[0].value = "<%=SearchScope%>";
					</script>
					<%
					}
					%>
				</td>
				<td class="list_title_bg"><%=strArrLabel[13]%></td>
				<td class="list_title_bg">
					<select style="width: 90%" name="cboPrioprity" id="cboPrioprity">
						<option value="1"><%=strArrLabel[39]%></option>
						<option value="2"><%=strArrLabel[40]%></option>
					</select>
					<%if(!Prioprity.equals("")){
					%>
					<script>
						document.getElementsByName("cboPrioprity")[0].value = "<%=Prioprity%>";
					</script>
					<%
					}
					%>
				</td>
			</tr>
			<tr>
				<td class="list_title_bg" noWrap>
					<%=strArrLabel[18]%>
				</td>
				<td class="list_title_bg" colSpan="3">
					<a href="javascript:void(0);" onclick="doPreviewAttached(1)">
						<span id="spAttFileName1"><input type="hidden" name="hedtAttFileId1" id="hedtAttFileId1" value="<%=AttachedFilesId1%>"><%=AttachedFilesName1%></span>
					</a>
					&nbsp;&nbsp;&nbsp;
					<a href="javascript:void(0);" onclick="doPreviewAttached(2)">
						<span id="spAttFileName2"><input type="hidden" name="hedtAttFileId2" id="hedtAttFileId2" value="<%=AttachedFilesId2%>"><%=AttachedFilesName2%></span>
					</a>
					&nbsp;&nbsp;&nbsp;
					<a href="javascript:void(0);" onclick="doPreviewAttached(3)">
						<span id="spAttFileName3"><input type="hidden" name="hedtAttFileId3" id="hedtAttFileId3" value="<%=AttachedFilesId3%>"><%=AttachedFilesName3%></span>
					</a>
					&nbsp;&nbsp;&nbsp;
					<a href="javascript:void(0);" onclick="doPreviewAttached(4)">
						<span id="spAttFileName4"><input type="hidden" name="hedtAttFileId4" id="hedtAttFileId4" value="<%=AttachedFilesId4%>"><%=AttachedFilesName4%></span>
					</a>
					&nbsp;&nbsp;&nbsp;
					<a href="javascript:void(0);" onclick="doPreviewAttached(5)">
						<span id="spAttFileName5"><input type="hidden" name="hedtAttFileId5" id="hedtAttFileId5" value="<%=AttachedFilesId5%>"><%=AttachedFilesName5%></span>
					</a>
				</td>
			</tr>
			<tr>
				<tr>
				<td align="center" colspan="4" class="list_title_bg">
				<table class="button">
					<tr>
						<td class="button_bg"><input type="button" id="btnESign_ShowFlowHistory" value="<%=strArrLabel[73]%>"/></td>
					</tr>
				</table>
				</td>
			</tr>
			</tr>
			<tr>
				<td colspan="4" class="list_title_bg">
					<div id="divFileName"></div>
				</td>
			</tr>
		</tbody>
	</table>
</form>
<script language="javascript">
	$(document).ready(function() {
		if(<%=StringUtils.stringToInt(request.getParameter("isLoadForm"))%>==1){
			document.getElementById("divTitle").innerHTML="<%=strArrLabel[74]%> [<%=DocCode%>. <%=DocName%>] [<%=Title%>]";
			var iFileId = "<%=DocFileId%>";
			var sDocCode = "<%=DocSeqNo%>";
			var sEndFlag = "<%=EndFlag%>";
			//alert(sEndFlag);
			if("<%=EndFlag%>" == "0" ){
				document.getElementById("divFileName").innerHTML = "<embed type='application/pdf' src='/imart/vdmupload/esign/temp/"+sDocCode+"/"+iFileId+".pdf#toolbar=1&navpanes=0&scrollbar=0' width='100%' height='870'>";
			} else{
				document.getElementById("divFileName").innerHTML = "<embed type='application/pdf' src='/imart/vdmupload/esign/document/"+sDocCode+"/"+iFileId+".pdf#toolbar=1&navpanes=0&scrollbar=0' width='100%' height='870'>";
			}
		}
		
		$('#btnESign_ShowFlowHistory').click(function() {	
			var DocSeqNo = "<%=DocSeqNo%>";
			openVNMPopUpOnly("EDPServlet?action=14&DocSeqNo=" + DocSeqNo, "FlowHistory");
		});
		
		$(function() {
			$("#edtDesiredDate").datepicker();
			$(".date").mask("9999/99/99");
			$.datepicker.setDefaults({
				dateFormat: 'yy/mm/dd'
			});
		 });
		
		$(".numericOnly").keypress(function (e) {
			if (String.fromCharCode(e.keyCode).match(/[^0-9]/g)) return false;
		});
		
	});
	
	//Xem văn bản đính kèm
	function doPreviewAttached(iCase){
		var sAttId="", sAttName="", sDocSeq="";
		sDocSeq = "<%=DocSeqNo%>";
		if(iCase == 1){
			sAttId = "<%=AttachedFilesId1%>";
			sAttName = "<%=AttachedFilesName1%>";
		}else if(iCase == 2){
			sAttId = "<%=AttachedFilesId2%>";
			sAttName = "<%=AttachedFilesName2%>";
		}else if(iCase == 3){
			sAttId = "<%=AttachedFilesId3%>";
			sAttName = "<%=AttachedFilesName3%>";
		}else if(iCase == 4){
			sAttId = "<%=AttachedFilesId4%>";
			sAttName = "<%=AttachedFilesName4%>";
		}else if(iCase == 5){
			sAttId = "<%=AttachedFilesId5%>";
			sAttName = "<%=AttachedFilesName5%>";
		}
		if("<%=EndFlag%>" == "0" ){
			openVNMPopUpOnly("/imart/vdmupload/esign/temp/"+sDocSeq+"/attachment/"+sAttId+".pdf",sAttName);
		}else{
			openVNMPopUpOnly("/imart/vdmupload/esign/document/"+sDocSeq+"/attachment/"+sAttId+".pdf",sAttName);
		}
		
	}
</script>
</body>
</html>