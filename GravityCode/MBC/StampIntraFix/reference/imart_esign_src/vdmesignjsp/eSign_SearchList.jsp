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
<title>Tra Cứu Văn Bản Ký Số</title>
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
<imarttag:imartDesignCss/>
<workflow:workflowOpenPageCsjs/>
<imdesign:imartDesignCss />
</head>
<%
	ArrayList listSearch = (ArrayList)request.getAttribute("listSearch");
	int iTotalPage = 1;
	int iCurrentPage = StringUtils.stringToInt(request.getParameter("edtPageNumber"),1);
%>
<body>
<form method="post" name="formVM" id="formVM" action="">
	<table class="table_border_bg" width="100%">
		<tbody>
			<tr>
				<td class="titlebar" colspan="4" noWrap><%=strArrLabel[47]%></td>
			</tr>
			<tr>
				<td class="list_title_bg" width="20%"><%=strArrLabel[1]%></td>
				<td class="list_title_bg" width="30%">
					<select style="width: 300px" name="cboDeptList" id="cboDeptList" onchange="loadChild(this)">
						<option value=""><%=strArrLabel[29]%></option>
						<%
						for (int i=0;i<listDept.size();i++) {
							hashtable = (Hashtable)listDept.get(i);
						%>
							<option value="<%=(String)hashtable.get("Dept_Code")%>"><%=(String)hashtable.get("Dept_Code")%> - <%=(String)hashtable.get("Dept_Name")%></option>
						<%
						}
						%>
					</select>
				</td>
				<td class="list_title_bg" width="20%"><%=strArrLabel[2]%></td>
				<td class="list_title_bg" width="30%">
					<select style="width: 300px" name="cboDocList" id="cboDocList">
						<option></option>
					</select>
				</td>
			</tr>
			<tr>
				<td class="list_title_bg"><%=strArrLabel[3]%></td>
				<td class="list_title_bg">
					<input id="edtDocSeq" name="edtDocSeq" value="" maxlength="50">
				</td>
				<td class="list_title_bg"><%=strArrLabel[8]%></td>
				<td class="list_title_bg">
					<input id="edtAutonomyCode" name="edtAutonomyCode" value="" maxlength="50">
				</td>
			</tr>
			<tr>
				<td class="list_title_bg"><%=strArrLabel[6]%></td>
				<td class="list_title_bg">
					<input id="edtApplyUserName" name="edtApplyUserName" value="" maxlength="50">
				</td>
				<td class="list_title_bg"><%=strArrLabel[5]%></td>
				<td class="list_title_bg">
					<input name="edtApplyFromDate" size="15" class="date" id="edtApplyFromDate" readonly> ~
					<input name="edtApplyToDate" size="15" class="date" id="edtApplyToDate" readonly>
				</td>
			</tr>
			<tr>
				<td class="list_title_bg"><%=strArrLabel[48]%></td>
				<td class="list_title_bg">
					<select style="width: 150px" name="cboStatus" id="cboStatus">
						<option value="1"><%=strArrLabel[29]%></option>
						<option selected value="2"><%=strArrLabel[60]%></option>
						<option value="3"><%=strArrLabel[61]%></option>
						<option value="4"><%=strArrLabel[62]%></option>
					</select>
				</td>
				<td class="list_title_bg"><%=strArrLabel[49]%></td>
				<td class="list_title_bg">
					<input id="edtPersonInCharge" name="edtPersonInCharge" value="" maxlength="50">
				</td>
			</tr>
			<tr>
				<td align="center" colspan="4" class="list_title_bg">
				<table class="button">
					<tr>
						<td class="button_bg"><input type="button" id="btnSearch" onclick="goSearch()" value="<%=strArrLabel[63]%>"/></td>
						<td>&nbsp;</td>
						<!--<td class="button_bg"><input type="button" id="btnExcel" onclick="goExcel()" value="<%=strArrLabel[64]%>"/></td>
						<td>&nbsp;</td>-->
					</tr>
				</table>
				</td>
			</tr>
		</tbody>
	</table>
	<br>
	<table id="list_table" class="list_table" width="100%" cellspacing="1" align="center">
		<tr>
			<td class="list_title_bg_w" align="center">No.</td>
			<td class="list_title_bg_w" align="center"><%=strArrLabel[50]%></td>
			<td class="list_title_bg_w" align="center"><%=strArrLabel[51]%></td>
			<td class="list_title_bg_w" align="center"><%=strArrLabel[52]%></td>
			<td class="list_title_bg_w" align="center"><%=strArrLabel[53]%></td>
			<td class="list_title_bg_w" align="center" width="10%"><%=strArrLabel[7]%></td>
			<td class="list_title_bg_w" align="center"><%=strArrLabel[54]%></td>
			<td class="list_title_bg_w" align="center"><%=strArrLabel[55]%></td>
			<td class="list_title_bg_w" align="center"><%=strArrLabel[56]%></td>
			<td class="list_title_bg_w" align="center"><%=strArrLabel[57]%></td>
			<td class="list_title_bg_w" align="center"><%=strArrLabel[58]%></td>
			<td class="list_title_bg_w" align="center"><%=strArrLabel[59]%></td>
			<td class="list_title_bg_w" align="center"><%=strArrLabel[9]%></td>
		</tr>
		<%
		int iRowCount = 0;
		for (int i=0;i<listSearch.size();i++) {
			hashtable = (Hashtable)listSearch.get(i);
			iTotalPage = StringUtils.stringToInt((String)hashtable.get("PAGE_COUNT"),1);
			iRowCount = StringUtils.stringToInt((String)hashtable.get("ROW_COUNT"),0);
		%>
		<tr>
			<td style="" align="center"><%=(String)hashtable.get("resultNum")%></td>
			<td style="" align="center">
				<a href="javascript:void(0);" onClick="openDetailWindow('<%=(String)hashtable.get("DocSeqNo")%>');">
					<img border="0" src="images/icons/16x16/fugue-icons/shadow/clipboard-text.png" align="absmiddle" title="<%=strArrLabel[9]%>" />
				</a>
			</td>
			<td style="" align="center">
				<%if(((String)hashtable.get("Prioprity")).equals("1")){
				%>
					<img border="0" src="images/icons/16x16/fugue-icons/shadow/star-empty.png" align="absmiddle" title="Bình thường">
				<%
				} else {
				%>
					<img border="0" src="images/icons/16x16/fugue-icons/shadow/star.png" align="absmiddle" title="Khẩn cấp">
				<%
				}
				%>
			</td>
			<td style="" nowrap align="center"><%=(String)hashtable.get("DocSeqNo")%></td>
			<td style="" nowrap><%=(String)hashtable.get("AutonomyCode")%></td>
			<td style="" nowrap><%=(String)hashtable.get("Title")%></td>
			<td style="" nowrap align="center"><%=(String)hashtable.get("CreateDeptCode")%></td>
			<td style="" nowrap><%=(String)hashtable.get("CreateUser")%></td>
			<td style="" nowrap align="center"><%=(String)hashtable.get("CreateDate")%></td>
			<td style="" nowrap><%=(String)hashtable.get("NodeUserName")%></td>
			<td style="" nowrap><%=(String)hashtable.get("NodeName")%></td>
			<td style="" nowrap align="center"><%=(String)hashtable.get("NodeGetDate")%></td>
			<td style="" nowrap align="center"><%=(String)hashtable.get("DesiredDate")%></td>
		</tr>
		<%
		}
		%>
		<tr>
			<td colspan="23" align="left" class="list_title_bg_w">
				<a href="#" id="btnFirst"><img src="/imart/sprist/sep/common/gif/arrow_left.gif" border=0></a> 
				<a href="#" id="btnPrev"><img src="/imart/sprist/sep/common/gif/previous.gif" border=0></a> 
				<input size=1 style="text-align: right" name="edtPageNumber" id="edtPageNumber" class="numericOnly" maxlength=3 value="<%=iCurrentPage%>">/
				<span id="spanTotalPage"><%=iTotalPage%></span>
				<a href="#" id="btnNext"><img src="/imart/sprist/sep/common/gif/next.gif" border=0></a> 
				<a href="#" id="btnLast"><img src="/imart/sprist/sep/common/gif/arrow_right.gif" border=0></a> (<%=iRowCount%> <%=strArrLabel[50]%>)
			</td>
		</tr>
	</table>
</form>
<script language="javascript">
	$(document).ready(function() {
		$(function () {
			$.datepicker.setDefaults({
				dateFormat: 'yy/mm/dd'
			});
		});
		
		$(function() {
			$("#edtApplyFromDate").datepicker();
			$("#edtApplyToDate").datepicker();
			$(".date").mask("9999/99/99");
		 });
		
		if(<%=StringUtils.stringToInt(request.getParameter("isSearch"))%> != -1){
			document.formVM.cboDeptList.value = "<%=request.getParameter("cboDeptList")%>";		
			document.formVM.cboDeptList.onchange();
			document.formVM.edtDocSeq.value = "<%=request.getParameter("edtDocSeq")%>";
			document.formVM.edtAutonomyCode.value = "<%=request.getParameter("edtAutonomyCode")%>";
			document.formVM.edtAutonomyCode.value = "<%=request.getParameter("edtAutonomyCode")%>"; 
			document.formVM.cboStatus.value = "<%=request.getParameter("cboStatus")%>";
			document.formVM.edtApplyFromDate.value = "<%=request.getParameter("edtApplyFromDate")%>";
			document.formVM.edtApplyToDate.value = "<%=request.getParameter("edtApplyToDate")%>";
			document.formVM.edtPersonInCharge.value = "<%=request.getParameter("edtPersonInCharge")%>";
			//document.formVM.cboDocList.value = "<%=request.getParameter("cboDocList")%>";
		}
		
		$(".numericOnly").keypress(function (e) {
			if (String.fromCharCode(e.keyCode).match(/[^0-9]/g)) return false;
		});
		
		$('#edtPageNumber').keyup(function(e){
			if(e.keyCode == 13)
			{
				if(document.formVM.edtPageNumber.value-0 >= 1 && 
						document.formVM.edtPageNumber.value-0 <= document.getElementById("spanTotalPage").innerText-0){
					goAction();
				}
			}
		});
		
		$("#btnPrev").click(function() { 
			if(document.formVM.edtPageNumber.value-0 > 1){
				document.formVM.edtPageNumber.value = document.formVM.edtPageNumber.value-0-1;
				goAction();
			}
		}); 
		
		$("#btnNext").click(function() { 
			if(document.formVM.edtPageNumber.value-0 < document.getElementById("spanTotalPage").innerText-0){
				document.formVM.edtPageNumber.value = document.formVM.edtPageNumber.value-0+1;
				goAction();
			}
		}); 
		
		$("#btnFirst").click(function() { 
			$("#btnSearch").click();
		}); 
		
		$("#btnLast").click(function() { 
			document.formVM.edtPageNumber.value = <%=iTotalPage%>;
			goAction();
		});
	});
	
	function loadChild(objParent){
		var depCode = objParent.value;	
		dataString = $("#formVM").serialize();
	
		dataString = "depCode=" + depCode;
		var objChild = document.getElementsByName("cboDocList")[0];		
		// Xoa het cac phan tu trong comboBox
		objChild.options.length = 0;
		
		$("#cboDocList").find('option').each(function() {
			if ( $(this).val() != '' ) {
				$(this).remove();
			}
		});
		
		$.ajax({
			type: "GET",
			url: "EDPServlet?action=10",
			data: dataString,
			dataType: "json",
			success: function( data, textStatus, jqXHR) {
				var items = data;
				
				for(var i=0; i<items.length;i ++) {
					var strdocCode = items[i].split("@");
					$('#cboDocList').append('<option value='+ strdocCode[0] +'>'+ strdocCode[0] + '. ' + strdocCode[1] + '</option>');	
				}
				if("<%=request.getParameter("cboDocList")%>" != ""){
					document.formVM.cboDocList.value = "<%=request.getParameter("cboDocList")%>";
				}
			},
			error: function(jqXHR, textStatus, errorThrown){
				 console.log("Something really bad happened " + textStatus);
				  //$("#ajaxResponse").html(jqXHR.responseText);
				  alert(textStatus);
			}
		});	
	}
	
	function openDetailWindow(DocSeqNo){
		//document.formVM.action='EDPServlet?action=6000&DocSeqNo=' + DocSeqNo + '&isLoadForm=1';
		//document.formVM.submit();
		//openVNMPopUpOnly("EDPServlet?action=9&iDocCode="+iDocCode+"&iFileId="+iFileId+
		//	"&iClassify="+iClassify+"&iPageFrom="+iPageFrom+"&iPageTo="+iPageTo, "PreviewDocument");
			
		openVNMPopUpOnly("EDPServlet?action=12&DocSeqNo=" + DocSeqNo + "&isLoadForm=1", "PreviewDocument");
	}
	
	function goSearch(){
		if(document.formVM.cboDocList.value == ""){
			alert("Vui lòng nhập đầy đủ bộ môn chủ quản & loại đơn! / Please input the section in charge and the form type!");
			return false;
		}
		document.getElementById("btnSearch").disabled=true;
		document.formVM.edtPageNumber.value = 1;
		goAction();
	}
	
	function goAction(){
		document.formVM.action='EDPServlet?action=6300&isSearch=1';
		document.formVM.submit();
	}
</script>
</body>
</html>