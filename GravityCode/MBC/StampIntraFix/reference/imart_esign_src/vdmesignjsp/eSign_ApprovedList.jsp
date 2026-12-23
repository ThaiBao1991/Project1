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
<title>Danh Sách Văn Bản Đã Ký Điện Tử</title>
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
	Hashtable hashtable;
	//listApproved
	ArrayList listApproved = (ArrayList)request.getAttribute("listApproved");
	int iTotalPage = 1;
	int iCurrentPage = StringUtils.stringToInt(request.getParameter("edtPageNumber"),1);
	int iRowCount = 0;
	
	String strError = (String)request.getAttribute("strError");
	
	String strUserCd = (String)request.getAttribute("strUserCd");
	String strLocalCd = (String)request.getAttribute("strLocalCd");
	
	//Thiet dinh da ngon ngu
    String[] strArrLabel = new String[20];
    if(strLocalCd.equals("en")){
		strArrLabel[0]="DANH SÁCH VĂN BẢN ĐÃ KÝ ĐIỆN TỬ";
		strArrLabel[1]="Trạng thái đơn";
		strArrLabel[2]="Đang xử lý";
		strArrLabel[3]="Hoàn tất";
		strArrLabel[4]="Rút";
		strArrLabel[5]="Văn bản";
		strArrLabel[6]="Độ ưu tiên";
		strArrLabel[7]="Số quản lý";
		strArrLabel[8]="Số tự chủ";
		strArrLabel[9]="Tiêu đề";
		strArrLabel[10]="Ngày PH";
		strArrLabel[11]="Ngày tái PH";
		strArrLabel[12]="Người PH";
		strArrLabel[13]="Ngày mong muốn";
		strArrLabel[14]="Ngày duyệt cuối";
		strArrLabel[15]="Loại văn bản";
		strArrLabel[16]="Trạng thái";
	}else{
		strArrLabel[0]="承認処理完了リスト";
		strArrLabel[1]="状況処理";
		strArrLabel[2]="処理中";
		strArrLabel[3]="完了";
		strArrLabel[4]="引き戻し";
		strArrLabel[5]="文書";
		strArrLabel[6]="優先度";
		strArrLabel[7]="システム管理No.";
		strArrLabel[8]="部門管理No．";
		strArrLabel[9]="件名";
		strArrLabel[10]="発行日";
		strArrLabel[11]="再発行";
		strArrLabel[12]="発行者";
		strArrLabel[13]="承認希望日";
		strArrLabel[14]="最後承認日";
		strArrLabel[15]="文書類";
		strArrLabel[16]="完了状態";
	}
%>
<body>
<form method="post" name="formVM" id="formVM" action="">
	<table class="table_border_bg" width="100%">
		<tbody>
			<tr>
				<td class="titlebar" colspan="4" noWrap><%=strArrLabel[0]%></td>
			</tr>
			<tr>
				<td class="list_title_bg" width="20%"><%=strArrLabel[1]%></td>
				<td class="list_title_bg" width="30%">
					<select style="width: 150px" name="cboStatusDoc" id="cboStatusDoc">
						<option selected value="0"><%=strArrLabel[2]%></option>
						<option value="1"><%=strArrLabel[3]%></option>
					</select>
				</td>
				<td class="list_title_bg" width="20%"></td>
				<td class="list_title_bg" width="30%">
				</td>
			</tr>
		</tbody>
	</table>
	<br>
	<table id="list_table1" class="list_table" width="100%" cellspacing="1" align="center">
		<tr>
			<td class="list_title_bg_w" align="center" width="3%"><%=strArrLabel[4]%></td>
			<td class="list_title_bg_w" align="center" width="4%"><%=strArrLabel[5]%></td>
			<td class="list_title_bg_w" align="center" width="5%"><%=strArrLabel[6]%></td>
			<td class="list_title_bg_w" align="center" width="10%"><%=strArrLabel[7]%></td>
			<td class="list_title_bg_w" align="center" width="8%"><%=strArrLabel[8]%></td>
			<td class="list_title_bg_w" align="center" ><%=strArrLabel[9]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[10]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[11]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[12]%></td>
			<td class="list_title_bg_w" align="center" width="13%"><%=strArrLabel[15]%></td>
			<td name="tdStatus" class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[13]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[14]%></td>
		</tr>
		<%
			iRowCount = 0;
			for (int i=0;i<listApproved.size();i++) {
				hashtable = (Hashtable)listApproved.get(i);
				iTotalPage = StringUtils.stringToInt((String)hashtable.get("PAGE_COUNT"),1);
				iRowCount = StringUtils.stringToInt((String)hashtable.get("ROW_COUNT"),0);
		%>
		<tr>
			<td align="center">
				<%if(((String)hashtable.get("WDR")).equals("1")){
				%>
					<a href="javascript:void(0);" onClick="goApproved('<%=(String)hashtable.get("DocSeqNo")%>')">
						<img border="0" src="images/icons/16x16/fugue-icons/shadow/clipboard-sign.png" align="absmiddle" title="<%=strArrLabel[4]%>">
					</a>
				<%
				}
				%>
			</td>
			<td style="" align="center">
				<a href="javascript:void(0);" onClick="openDetailWindow('<%=(String)hashtable.get("DocSeqNo")%>');">
					<img border="0" src="images/icons/16x16/fugue-icons/shadow/clipboard-text.png" align="absmiddle" title="<%=strArrLabel[5]%>" />
				</a>
			</td>
			<td align="center">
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
			<td align="center">
				<%=(String)hashtable.get("DocSeqNo")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("AutonomyCode")%>
			</td>
			<td>
				<%=(String)hashtable.get("Title")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("ApplyDate")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("ReApplyDate")%>
			</td>
			<td>
				<%=(String)hashtable.get("CreateUser")%>
			</td>
			<td>
				<%=(String)hashtable.get("DocName")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("DesiredDate")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("LastDate")%>
			</td>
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
				<a href="#" id="btnLast"><img src="/imart/sprist/sep/common/gif/arrow_right.gif" border=0></a> (<%=iRowCount%> <%=strArrLabel[5]%>)
			</td>
		</tr>
	</table>
	<table id="list_table2" class="list_table" width="100%" cellspacing="1" align="center">
		<tr>
			<td class="list_title_bg_w" align="center" width="4%"><%=strArrLabel[5]%></td>
			<td class="list_title_bg_w" align="center" width="5%"><%=strArrLabel[6]%></td>
			<td class="list_title_bg_w" align="center" width="10%"><%=strArrLabel[7]%></td>
			<td class="list_title_bg_w" align="center" width="8%"><%=strArrLabel[8]%></td>
			<td class="list_title_bg_w" align="center" ><%=strArrLabel[9]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[10]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[11]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[12]%></td>
			<td class="list_title_bg_w" align="center" width="13%"><%=strArrLabel[15]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[16]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[14]%></td>
		</tr>
		<%
			iRowCount = 0;
			for (int i=0;i<listApproved.size();i++) {
				hashtable = (Hashtable)listApproved.get(i);
				iTotalPage = StringUtils.stringToInt((String)hashtable.get("PAGE_COUNT"),1);
				iRowCount = StringUtils.stringToInt((String)hashtable.get("ROW_COUNT"),0);
		%>
		<tr>
			<td align="center">
				<a href="javascript:void(0);" onClick="openDetailWindow('<%=(String)hashtable.get("DocSeqNo")%>');">
					<img border="0" src="images/icons/16x16/fugue-icons/shadow/clipboard-text.png" align="absmiddle" title="<%=strArrLabel[5]%>" />
				</a>
			</td>
			<td align="center">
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
			<td align="center">
				<%=(String)hashtable.get("DocSeqNo")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("AutonomyCode")%>
			</td>
			<td>
				<%=(String)hashtable.get("Title")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("ApplyDate")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("ReApplyDate")%>
			</td>
			<td>
				<%=(String)hashtable.get("CreateUser")%>
			</td>
			<td>
				<%=(String)hashtable.get("DocName")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("Statur_DeleteFlag")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("LastDate")%>
			</td>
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
				<a href="#" id="btnLast"><img src="/imart/sprist/sep/common/gif/arrow_right.gif" border=0></a> (<%=iRowCount%> <%=strArrLabel[5]%>)
			</td>
		</tr>
	</table>
</form>
<script language="javascript">
	$(document).ready(function() {
		if(<%=StringUtils.stringToInt(request.getParameter("isLoadForm"))%>==1){
			document.formVM.cboStatusDoc.value = "<%=request.getParameter("cboStatusDoc")%>";
		}
		
		if(document.formVM.cboStatusDoc.value == 0){
			document.getElementById('list_table1').style.display = "";
			document.getElementById('list_table2').style.display = "none";
		}else{
			document.getElementById('list_table1').style.display = "none";
			document.getElementById('list_table2').style.display = "";
		}
		
		$("#cboStatusDoc").change(function() {
			document.formVM.edtPageNumber.value = 1;
			document.formVM.action='EDPServlet?action=6200&isLoadForm=1';
			document.formVM.submit();
		});
		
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
			document.formVM.edtPageNumber.value = 1;
			goAction();
		}); 
		
		$("#btnLast").click(function() { 
			document.formVM.edtPageNumber.value = <%=iTotalPage%>;
			goAction();
		});
	});
	
	//Rút đơn
	function goApproved(DocSeqNo){
		var text = "Cài đặt để rút đơn. Tiếp tục?";
		if (confirm(text) == true) {
			document.formVM.action='EDPServlet?action=6201&hedtDocSeqNo=' + DocSeqNo;
			document.formVM.submit();
		}
	}
	
	function goAction(){
		document.formVM.action='EDPServlet?action=6200&isLoadForm=1';
		document.formVM.submit();
	}
	
	function openDetailWindow(DocSeqNo){
		openVNMPopUpOnly("EDPServlet?action=12&DocSeqNo=" + DocSeqNo + "&isLoadForm=1", "PreviewDocument");
	}
	
</script>
</body>
</html>