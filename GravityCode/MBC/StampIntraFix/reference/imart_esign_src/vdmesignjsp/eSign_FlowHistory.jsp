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
<title>Ký Lục Xác Nhận Và Công Nhận</title>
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
<%
	Hashtable hashtable;
	//listFlowHistory
	ArrayList listFlowHistory = (ArrayList)request.getAttribute("listFlowHistory");
	//listFlowApproval
	ArrayList listFlowApproval = (ArrayList)request.getAttribute("listFlowApproval");
	
	String strUserCd = (String)request.getAttribute("strUserCd");
	String strLocalCd = (String)request.getAttribute("strLocalCd");
	
	//Thiet dinh da ngon ngu
    String[] strArrLabel = new String[15];
    if(strLocalCd.equals("en")){
		strArrLabel[0]="KÝ LỤC XÁC NHẬN & CÔNG NHẬN";
		strArrLabel[1]="No.";
		strArrLabel[2]="Bước";
		strArrLabel[3]="Thao tác";
		strArrLabel[4]="Ngày";
		strArrLabel[5]="Tên";
		strArrLabel[6]="Chỉ thị/Ghi chú";
	}else{
		strArrLabel[0]="確認・承認記録";
		strArrLabel[1]="No.";
		strArrLabel[2]="承認プロセス";
		strArrLabel[3]="操作";
		strArrLabel[4]="日付";
		strArrLabel[5]="名前";
		strArrLabel[6]="備考／指示";
	}
%>
<body>
<form method="post" name="formVM" id="formVM" action="">
	<table class="table_border_bg" width="100%">
		<tr>
			<td class="titlebar" colspan="6" align="center" noWrap>
				QUY TRÌNH DUYỆT KÝ ĐIỆN TỬ
			</td>
		</tr>
		<tbody>
			<tr>
				<td class="toolbar_bg" width="1%" align="center"><%=strArrLabel[1]%></td>
				<td class="toolbar_bg" width="25%" align="center">Ngày/giờ xử lý </td>
				<td class="toolbar_bg" width="15%" align="center">Bước xử lý</td>
				<td class="toolbar_bg" width="15%" align="center">Người xử lý</td>
				<td class="toolbar_bg" align="center">Phòng ban</td>
			</tr>
			<%
			int iCheckTake = 0;
			String strLastDate = "";
			for (int i=0;i<listFlowApproval.size();i++) {
				Hashtable hashtableHis=(Hashtable)listFlowApproval.get(i);
				
				if(iCheckTake == 1 ){
					strLastDate = "";
				}else{
					strLastDate = (String)hashtableHis.get("LastDate");
				}
				
			%>
			<tr>
				<td class="list_data_bg"><%=i+1%></td>
				<td class="list_data_bg_left"><%=strLastDate%></td>
				<td class="list_data_bg"><%=(String)hashtableHis.get("StepName")%></td>
				<td class="list_data_bg_left"><%=(String)hashtableHis.get("UserName")%></td>
				<td class="list_data_bg_left"><%=(String)hashtableHis.get("UserDept_Name")%></td>
			</tr>
			<%
			if(iCheckTake != 1 ){
				iCheckTake = StringUtils.stringToInt((String)hashtableHis.get("checkTake"));
			}
			}
			%>
		</tbody>
	</table>
	<br>
	<table class="table_border_bg" width="100%">
		<tr>
			<td class="titlebar" colspan="6" align="center" noWrap><%=strArrLabel[0]%></td>
		</tr>
		<tbody>
			<tr>
				<td class="toolbar_bg" width="1%" align="center"><%=strArrLabel[1]%></td>
				<td class="toolbar_bg" width="25%" align="center"><%=strArrLabel[2]%></td>
				<td class="toolbar_bg" width="15%" align="center"><%=strArrLabel[3]%></td>
				<td class="toolbar_bg" width="15%" align="center"><%=strArrLabel[4]%></td>
				<td class="toolbar_bg" width="15%" align="center"><%=strArrLabel[5]%></td>
				<td class="toolbar_bg" align="center"><%=strArrLabel[6]%></td>
			</tr>
			<%
			for (int i=0;i<listFlowHistory.size();i++) {
				Hashtable hashtableHis=(Hashtable)listFlowHistory.get(i);
			%>
			<tr>
				<td class="list_data_bg"><%=i+1%></td>
				<td class="list_data_bg_left"><%=(String)hashtableHis.get("StepName")%></td>
				<td class="list_data_bg"><%=(String)hashtableHis.get("NodeName")%></td>
				<td class="list_data_bg"><%=(String)hashtableHis.get("ApproveDate")%></td>
				<td class="list_data_bg_left"><%=(String)hashtableHis.get("UserName")%></td>
				<td class="list_data_bg_left"><%=(String)hashtableHis.get("Remark")%></td>
			</tr>
			<%
			}
			%>
		</tbody>
	</table>
	
</form>
</body>
</html>