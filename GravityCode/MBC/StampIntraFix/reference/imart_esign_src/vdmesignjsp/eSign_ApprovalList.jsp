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
<title>Danh Sách Văn Bản Chờ Ký Điện Tử</title>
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
	//listApproval
	ArrayList listApproval = (ArrayList)request.getAttribute("listApproval");
	int iTotalPage = 1;
	int iCurrentPage = StringUtils.stringToInt(request.getParameter("edtPageNumber"),1);
	
	String strError = (String)request.getAttribute("strError");
	
	String strUserCd = (String)request.getAttribute("strUserCd");
	String strLocalCd = (String)request.getAttribute("strLocalCd");
	
	//Thiet dinh da ngon ngu
    String[] strArrLabel = new String[15];
    if(strLocalCd.equals("en")){
		strArrLabel[0]="DANH SÁCH VĂN BẢN CHỜ KÝ ĐIỆN TỬ";
		strArrLabel[1]="Xử lý";
		strArrLabel[2]="Độ ưu tiên";
		strArrLabel[3]="Số quản lý";
		strArrLabel[4]="Số tự chủ";
		strArrLabel[5]="Tiêu đề";
		strArrLabel[6]="Người PH";
		strArrLabel[7]="Ngày PH";
		strArrLabel[8]="Người gửi";
		strArrLabel[9]="Ngày nhận";
		strArrLabel[10]="Bước xử lý";
		strArrLabel[11]="Văn bản";
		strArrLabel[12]="Ngày mong muốn";
	}else{
		strArrLabel[0]="承認未処理リスト";
		strArrLabel[1]="処理";
		strArrLabel[2]="優先度";
		strArrLabel[3]="システム管理No.";
		strArrLabel[4]="部門管理No．";
		strArrLabel[5]="件名";
		strArrLabel[6]="発行者";
		strArrLabel[7]="発行日";
		strArrLabel[8]="送信者";
		strArrLabel[9]="受領日";
		strArrLabel[10]="処理ステップ";
		strArrLabel[11]="文書";
		strArrLabel[12]="承認希望日";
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
				<td colspan="4">
					
				</td>
			</tr>
		</tbody>
	</table>
	<table id="list_table" class="list_table" width="100%" cellspacing="1" align="center">
		<tr>
			<td class="list_title_bg_w" align="center" width="4%"><%=strArrLabel[1]%></td>
			<td class="list_title_bg_w" align="center" width="5%"><%=strArrLabel[2]%></td>
			<td class="list_title_bg_w" align="center" width="10%"><%=strArrLabel[3]%></td>
			<td class="list_title_bg_w" align="center" width="8%"><%=strArrLabel[4]%></td>
			<td class="list_title_bg_w" align="center" ><%=strArrLabel[5]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[6]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[7]%></td>
			<td class="list_title_bg_w" align="center" width="10%"><%=strArrLabel[8]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[9]%></td>
			<td class="list_title_bg_w" align="center" width="7%"><%=strArrLabel[12]%></td>
			<td class="list_title_bg_w" align="center" width="10%"><%=strArrLabel[10]%></td>
		</tr>
		<%
			int iRowCount = 0;
			for (int i=0;i<listApproval.size();i++) {
				hashtable = (Hashtable)listApproval.get(i);
				iTotalPage = StringUtils.stringToInt((String)hashtable.get("PAGE_COUNT"),1);
				iRowCount = StringUtils.stringToInt((String)hashtable.get("ROW_COUNT"),0);
		%>
		<tr>
			<td align="center">
				<a href="javascript:void(0);" onClick="goApproval('<%=(String)hashtable.get("DocSeqNo")%>')">
					<img border="0" src="images/icons/16x16/fugue-icons/shadow/clipboard-sign.png" align="absmiddle" title="<%=strArrLabel[1]%>">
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
				[<%=(String)hashtable.get("DocName")%>] <%=(String)hashtable.get("Title")%>
			</td>
			<td>
				<%=(String)hashtable.get("CreateUser")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("CreateDate")%>
			</td>
			<td>
				<%=(String)hashtable.get("ActionName")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("NodeGetDate")%>
			</td>
			<td align="center">
				<%=(String)hashtable.get("DesiredDate")%>
			</td>
			<td>
				<%=(String)hashtable.get("NodeName")%>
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
				<a href="#" id="btnLast"><img src="/imart/sprist/sep/common/gif/arrow_right.gif" border=0></a> (<%=iRowCount%> <%=strArrLabel[11]%>)
			</td>
		</tr>
	</table>
</form>
<script language="javascript">
	$(document).ready(function() {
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

	//Xử lý đơn
	function goApproval(DocSeqNo){
		document.formVM.action='EDPServlet?action=6000&DocSeqNo=' + DocSeqNo + '&isLoadForm=1';
		document.formVM.submit();
	}

	function goAction(){
		document.formVM.action='EDPServlet?action=6100';
		document.formVM.submit();
	}
</script>
</body>
</html>