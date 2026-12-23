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
<title>Phát Hành Văn Bản Ký Điện Tử</title>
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
					<div id="divTitle"><%=strArrLabel[0]%><div>
				</td>
			</tr>
			<%if(DocSeqNo.equals("")){
			%>
			<tr>
				<td class="list_title_bg" width="20%"><%=strArrLabel[1]%></td>
				<td class="list_data_bg_left" width="30%">
					<select style="width: 300px" name="cboDeptList" id="cboDeptList">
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
				<td class="list_title_bg" width="20%"><%=strArrLabel[2]%>
					<span name="sp_edp_eSign_app0" id="sp_edp_eSign_app0" style="color:red;display:none">[*]</span>
				</td>
				<td class="list_data_bg_left" width="30%">
					<select style="width: 250px" name="cboDocList" id="cboDocList">
						<option value=""><%=strArrLabel[30]%></option>
						<%
						for (int i=0;i<listDoc.size();i++) {
							hashtable = (Hashtable)listDoc.get(i);
						%>
							<option value="<%=(String)hashtable.get("DocCode")%>"><%=(String)hashtable.get("DocCode")%>. <%=(String)hashtable.get("DocName")%></option>
						<%
						}
						%>
					</select>
					<a href="javascript:void(0);" onclick="docDownload()" >
						<span id="spDocDownload"><%=strArrLabel[31]%><input type="hidden" name="hedtDocCode" id="hedtDocCode" value=""></span>
					</a>
				</td>
			</tr>
			<%
			}
			%>
			<tr>
				<td class="list_title_bg" width="20%"><%=strArrLabel[3]%></td>
				<td class="list_data_bg_left" width="30%">
					<%=DocSeqNo%>
				</td>
				<td class="list_title_bg" width="20%"><%=strArrLabel[4]%></td>
				<td class="list_data_bg_left" width="30%">
					<%=CreateDeptName%>
				</td>
			</tr>
			<tr>
				<td class="list_title_bg"><%=strArrLabel[5]%></td>
				<td class="list_data_bg_left">
					<%=CreateDate%>
				</td>
				<td class="list_title_bg"><%=strArrLabel[6]%></td>
				<td class="list_data_bg_left">
					<%=CreateUser%>
				</td>
			</tr>
			<%if(DocSeqNo.equals("") || NodeId.equals("edp_eSign_app0")){
			%>
			<tr>
				<td class="list_title_bg">
					<%=strArrLabel[7]%>
					<span name="sp_edp_eSign_app0" id="sp_edp_eSign_app0" style="color:red;display:none">[*]</span>
				</td>
				<td class="list_data_bg_left" colSpan="3">
					<input style="width:90%" id="edtTitle" name="edtTitle" value="<%=Title%>" maxlength="200">
				</td>
			</tr>
			<%
			}
			%>
			<tr>
				<td class="list_title_bg"><%=strArrLabel[8]%></td>
				<td class="list_data_bg_left">
					<%if(DocSeqNo.equals("") || NodeId.equals("edp_eSign_app0")){
					%>
					<input style="width:90%" id="edtAutonomyCode" name="edtAutonomyCode" value="<%=AutonomyCode%>" maxlength="50">
					<%
					} else{
					%>
						<%=AutonomyCode%>
					<%
					}
					%>
				</td>
				<td class="list_title_bg"><%=strArrLabel[9]%>
					<span name="sp_edp_eSign_app0" id="sp_edp_eSign_app0" style="color:red;display:none">[*]</span>
				</td>
				<td class="list_data_bg_left">
					<%if(DocSeqNo.equals("") || NodeId.equals("edp_eSign_app0")){
					%>
					<input size="15" name="edtDesiredDate" id="edtDesiredDate" class="date" value="<%=DesiredDate%>" maxlength="10">
					<%
					} else{
					%>
						<%=DesiredDate%>
					<%
					}
					%>
				</td>
			</tr>
			<%if(DocSeqNo.equals("") || NodeId.equals("edp_eSign_app0")){
			%>
			<tr>
				<td class="list_title_bg"><%=strArrLabel[10]%></td>
				<td class="list_data_bg_left">
					<select style="width: 90%" name="cboClassify" id="cboClassify" onchange="getPage()">
						<option selected value="1"><%=strArrLabel[32]%></option>
						<option value="2"><%=strArrLabel[33]%></option>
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
				<td class="list_data_bg_left">
					<div id="edtPage" style="display:none">
						<input size="5" id="edtPageFrom" name="edtPageFrom" value="<%=PageFrom%>" maxlength="50" class="numericOnly"> ~ 
						<input size="5" id="edtPageTo" name="edtPageTo" value="<%=PageTo%>" maxlength="50" class="numericOnly">
					</div>
				</td>
			</tr>
			<tr>
				<td class="list_title_bg"><%=strArrLabel[12]%></td>
				<td class="list_data_bg_left">
					<select style="width: 90%" name="cboSearchScope" id="cboSearchScope">
						<option value="1"><%=strArrLabel[36]%></option>
						<option value="2" selected><%=strArrLabel[37]%></option>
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
				<td class="list_data_bg_left">
					<select style="width: 90%" name="cboPrioprity" id="cboPrioprity">
						<option selected value="1"><%=strArrLabel[39]%></option>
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
			<%
			}
			%>
			<%if(!NodeId.equals("edp_eSign_close")){
			%>
			<tr>
				<td class="list_title_bg"><%=strArrLabel[14]%></td>
				<td class="list_data_bg_left">
					<select style="width: 90%" name="cboSealList" id="cboSealList">
						<option value="1"><%=strArrLabel[41]%></option>
						<option value="2"><%=strArrLabel[42]%></option>
						<option value="3"><%=strArrLabel[43]%></option>
					</select>
					<div id="divESign">
						<canvas id="myCanvas" width="200" height="100">
					</div>
				</td>
				<td class="list_title_bg"><%=strArrLabel[15]%></td>
				<td class="list_data_bg_left">
					<textarea name="txtRemark" rows="7" style="width:95%" maxlength="30000"></textarea>
				</td>
			</tr>
			<%
			}
			%>
			<%if(DocSeqNo.equals("") || NodeId.equals("edp_eSign_app0")){
			%>
			<tr>
				<td class="list_title_bg" noWrap>
					<%=strArrLabel[16]%>
					<span name="sp_edp_eSign_app0" id="sp_edp_eSign_app0" style="color:red;display:none">[*]</span>
					<br>
					<%=strArrLabel[17]%>
				</td>
				<td class="list_data_bg_left" colSpan="3">
					<input type="file" size="60" name="edtDocFileId" id="edtDocFileId" onchange="checkFile(0)">&nbsp;
					<input type="button" value="Upload" onclick="performAjaxSubmit(0)" id="btnDocUpload" disabled>&nbsp;
					<input type="button" value="Delete" onclick="deleteFile(0)">&nbsp;
					<a href="javascript:void(0);" onclick="doPreview()">
						<span id="spDocFileName"><%=DocFileName%><input type="hidden" name="hedtDocFileId" id="hedtDocFileId" value="<%=DocFileId%>"></span>
					</a>
				</td>
			</tr>
			<tr>
				<td class="list_title_bg" noWrap>
					<%=strArrLabel[18]%>
					<br>
					<%=strArrLabel[19]%>
				</td>
				<td class="list_data_bg_left" colSpan="3">
					<input type="file" size="60" name="edtAttachedFilesId1" id="edtAttachedFilesId1" onchange="checkFile(1)">&nbsp;
					<input type="button" value="Upload" onclick="performAjaxSubmit(1)" id="btnAttUpload1" disabled>&nbsp;
					<input type="button" value="Delete" onclick="deleteFile(1)">&nbsp;
					<a href="javascript:void(0);" onclick="doPreviewAttached(1)">
						<span id="spAttFileName1"><%=AttachedFilesName1%><input type="hidden" name="hedtAttFileId1" id="hedtAttFileId1" value="<%=AttachedFilesId1%>"></span>
					</a>
					<br><br>
					<input type="file" size="60" name="edtAttachedFilesId2" id="edtAttachedFilesId2" onchange="checkFile(2)">&nbsp;
					<input type="button" value="Upload" onclick="performAjaxSubmit(2)" id="btnAttUpload2" disabled>&nbsp;
					<input type="button" value="Delete" onclick="deleteFile(2)">&nbsp;
					<a href="javascript:void(0);" onclick="doPreviewAttached(2)">
						<span id="spAttFileName2"><%=AttachedFilesName2%><input type="hidden" name="hedtAttFileId2" id="hedtAttFileId2" value="<%=AttachedFilesId2%>"></span>
					</a>
					<br><br>
					<input type="file" size="60" name="edtAttachedFilesId3" id="edtAttachedFilesId3" onchange="checkFile(3)">&nbsp;
					<input type="button" value="Upload" onclick="performAjaxSubmit(3)" id="btnAttUpload3" disabled>&nbsp;
					<input type="button" value="Delete" onclick="deleteFile(3)">&nbsp;
					<a href="javascript:void(0);" onclick="doPreviewAttached(3)">
						<span id="spAttFileName3"><%=AttachedFilesName3%><input type="hidden" name="hedtAttFileId3" id="hedtAttFileId3" value="<%=AttachedFilesId3%>"></span>
					</a>
					<br><br>
					<input type="file" size="60" name="edtAttachedFilesId4" id="edtAttachedFilesId4" onchange="checkFile(4)">&nbsp;
					<input type="button" value="Upload" onclick="performAjaxSubmit(4)" id="btnAttUpload4" disabled>&nbsp;
					<input type="button" value="Delete" onclick="deleteFile(4)">&nbsp;
					<a href="javascript:void(0);" onclick="doPreviewAttached(4)">
						<span id="spAttFileName4"><%=AttachedFilesName4%><input type="hidden" name="hedtAttFileId4" id="hedtAttFileId4" value="<%=AttachedFilesId4%>"></span>
					</a>
					<br><br>
					<input type="file" size="60" name="edtAttachedFilesId5" id="edtAttachedFilesId5" onchange="checkFile(5)">&nbsp;
					<input type="button" value="Upload" onclick="performAjaxSubmit(5)" id="btnAttUpload5" disabled>&nbsp;
					<input type="button" value="Delete" onclick="deleteFile(5)">&nbsp;
					<a href="javascript:void(0);" onclick="doPreviewAttached(5)">
						<span id="spAttFileName5"><%=AttachedFilesName5%><input type="hidden" name="hedtAttFileId5" id="hedtAttFileId5" value="<%=AttachedFilesId5%>"></span>
					</a>
				</td>
			</tr>
			<%
			} else{
			%>
				<tr>
					<td class="list_title_bg" noWrap>
						<%=strArrLabel[18]%>
					</td>
					<td class="list_data_bg_left" colSpan="3">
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
			<%
			}
			%>
			<%if(DocSeqNo.equals("") || NodeId.equals("edp_eSign_app0")){
			%>
			<tr>
				<td class="list_title_bg">
					<%=strArrLabel[20]%>
					<br>
					<%=strArrLabel[44]%> <br>&nbsp;&nbsp;&nbsp;<%=strArrLabel[45]%>
				</td>
				<!--<td class="list_data_bg_left" colSpan="3">
					<table class="list_border_bg" width="100%">
						<tbody>
							<tr>
								<td class="list_data_bg" width="3%">No.</td>
								<td class="list_data_bg" width="16%"><%=strArrLabel[21]%></td>
								<td class="list_data_bg" width="16%"><%=strArrLabel[22]%></td>
								<td class="list_data_bg" width="10%"><%=strArrLabel[23]%></td>
								<td class="list_data_bg" width="3%">No.</td>
								<td class="list_data_bg" width="16%"><%=strArrLabel[21]%></td>
								<td class="list_data_bg" width="16%"><%=strArrLabel[22]%></td>
								<td class="list_data_bg" width="10%"><%=strArrLabel[23]%></td>
							</tr>
							<tr>
								<td class="list_data_bg">1</td>
								<td class="list_data_bg_left"><%=strArrLabel[24]%></td>
								<td class="list_data_bg">
									<select style="width:100%" name="cboAssUserName1" id="cboAssUserName1">
										<option selected value="">---</option>
										<option value="0">Gạch chéo</option>
										<%
										for (int i=0;i<generateGLComboList.size();i++) {
											hashtable = (Hashtable)generateGLComboList.get(i);
										%>
											<option value="<%=(String)hashtable.get("user_cd")%>"><%=(String)hashtable.get("user_name")%></option>
										<%
										}
										%>
									</select>
									<script>
										document.getElementsByName("cboAssUserName1")[0].value = "<%=strArrUserCode[1]%>";
									</script>
								</td>
								<td class="list_data_bg"></td>
								<td class="list_data_bg">7</td>
								<td class="list_data_bg_left"><%=strArrLabel[26]%></td>
								<td class="list_data_bg">
									<select style="width:100%" name="cboAssUserName7" id="cboAssUserName7">
										<option selected value="">---</option>
										<option value="0">Gạch chéo</option>
										<%
										for (int i=0;i<generateDEPComboList.size();i++) {
											hashtable = (Hashtable)generateDEPComboList.get(i);
										%>
											<option value="<%=(String)hashtable.get("user_cd")%>"><%=(String)hashtable.get("user_name")%></option>
										<%
										}
										%>
									</select>
									<script>
										document.getElementsByName("cboAssUserName7")[0].value = "<%=strArrUserCode[7]%>";
									</script>
								</td>
								<td class="list_data_bg"></td>
							</tr>
							<tr>
								<td class="list_data_bg">2</td>
								<td class="list_data_bg_left"><%=strArrLabel[24]%></td>
								<td class="list_data_bg">
									<select style="width:100%" name="cboAssUserName2" id="cboAssUserName2">
										<option selected value="">---</option>
										<option value="0">Gạch chéo</option>
										<%
										for (int i=0;i<generateGLComboList.size();i++) {
											hashtable = (Hashtable)generateGLComboList.get(i);
										%>
											<option value="<%=(String)hashtable.get("user_cd")%>"><%=(String)hashtable.get("user_name")%></option>
										<%
										}
										%>
									</select>
									<script>
										document.getElementsByName("cboAssUserName2")[0].value = "<%=strArrUserCode[2]%>";
									</script>
								</td>
								<td class="list_data_bg"></td>
								<td class="list_data_bg">8</td>
								<td class="list_data_bg_left"><%=strArrLabel[26]%></td>
								<td class="list_data_bg">
									<select style="width:100%" name="cboAssUserName8" id="cboAssUserName8">
										<option selected value="">---</option>
										<option value="0">Gạch chéo</option>
										<%
										for (int i=0;i<generateDEPComboList.size();i++) {
											hashtable = (Hashtable)generateDEPComboList.get(i);
										%>
											<option value="<%=(String)hashtable.get("user_cd")%>"><%=(String)hashtable.get("user_name")%></option>
										<%
										}
										%>
									</select>
									<script>
										document.getElementsByName("cboAssUserName8")[0].value = "<%=strArrUserCode[8]%>";
									</script>
								</td>
								<td class="list_data_bg"></td>
							</tr>
							<tr>
								<td class="list_data_bg">3</td>
								<td class="list_data_bg_left"><%=strArrLabel[25]%></td>
								<td class="list_data_bg">
									<select style="width:100%" name="cboAssUserName3" id="cboAssUserName3">
										<option selected value="">---</option>
										<option value="0">Gạch chéo</option>
										<%
										for (int i=0;i<generateGRComboList.size();i++) {
											hashtable = (Hashtable)generateGRComboList.get(i);
										%>
											<option value="<%=(String)hashtable.get("user_cd")%>"><%=(String)hashtable.get("user_name")%></option>
										<%
										}
										%>
									</select>
									<script>
										document.getElementsByName("cboAssUserName3")[0].value = "<%=strArrUserCode[3]%>";
									</script>
								</td>
								<td class="list_data_bg"></td>
								<td class="list_data_bg">9</td>
								<td class="list_data_bg_left"><%=strArrLabel[27]%></td>
								<td class="list_data_bg">
									<select style="width:100%" name="cboAssUserName9" id="cboAssUserName9">
										<option selected value="">---</option>
										<option value="0">Gạch chéo</option>
										<%
										for (int i=0;i<generateHEAComboList.size();i++) {
											hashtable = (Hashtable)generateHEAComboList.get(i);
										%>
											<option value="<%=(String)hashtable.get("user_cd")%>"><%=(String)hashtable.get("user_name")%></option>
										<%
										}
										%>
									</select>
									<script>
										document.getElementsByName("cboAssUserName9")[0].value = "<%=strArrUserCode[9]%>";
									</script>
								</td>
								<td class="list_data_bg"></td>
							</tr>
							<tr>
								<td class="list_data_bg">4</td>
								<td class="list_data_bg_left"><%=strArrLabel[25]%></td>
								<td class="list_data_bg">
									<select style="width:100%" name="cboAssUserName4" id="cboAssUserName4">
										<option selected value="">---</option>
										<option value="0">Gạch chéo</option>
										<%
										for (int i=0;i<generateGRComboList.size();i++) {
											hashtable = (Hashtable)generateGRComboList.get(i);
										%>
											<option value="<%=(String)hashtable.get("user_cd")%>"><%=(String)hashtable.get("user_name")%></option>
										<%
										}
										%>
									</select>
									<script>
										document.getElementsByName("cboAssUserName4")[0].value = "<%=strArrUserCode[4]%>";
									</script>
								</td>
								<td class="list_data_bg"></td>
								<td class="list_data_bg">10</td>
								<td class="list_data_bg_left"><%=strArrLabel[27]%></td>
								<td class="list_data_bg">
									<select style="width:100%" name="cboAssUserName10" id="cboAssUserName10">
										<option selected value="">---</option>
										<option value="0">Gạch chéo</option>
										<%
										for (int i=0;i<generateHEAComboList.size();i++) {
											hashtable = (Hashtable)generateHEAComboList.get(i);
										%>
											<option value="<%=(String)hashtable.get("user_cd")%>"><%=(String)hashtable.get("user_name")%></option>
										<%
										}
										%>
									</select>
									<script>
										document.getElementsByName("cboAssUserName10")[0].value = "<%=strArrUserCode[10]%>";
									</script>
								</td>
								<td class="list_data_bg"></td>
							</tr>
							<tr>
								<td class="list_data_bg">5</td>
								<td class="list_data_bg_left"><%=strArrLabel[25]%></td>
								<td class="list_data_bg">
									<select style="width:100%" name="cboAssUserName5" id="cboAssUserName5">
										<option selected value="">---</option>
										<option value="0">Gạch chéo</option>
										<%
										for (int i=0;i<generateGRComboList.size();i++) {
											hashtable = (Hashtable)generateGRComboList.get(i);
										%>
											<option value="<%=(String)hashtable.get("user_cd")%>"><%=(String)hashtable.get("user_name")%></option>
										<%
										}
										%>
									</select>
									<script>
										document.getElementsByName("cboAssUserName5")[0].value = "<%=strArrUserCode[5]%>";
									</script>
								</td>
								<td class="list_data_bg"></td>
								<td class="list_data_bg">11</td>
								<td class="list_data_bg_left"><%=strArrLabel[28]%></td>
								<td class="list_data_bg">
									<select style="width:100%" name="cboAssUserName11" id="cboAssUserName11">
										<option selected value="">---</option>
										<option value="0">Gạch chéo</option>
										<%
										for (int i=0;i<generateCOMComboList.size();i++) {
											hashtable = (Hashtable)generateCOMComboList.get(i);
										%>
											<option value="<%=(String)hashtable.get("user_cd")%>"><%=(String)hashtable.get("user_name")%></option>
										<%
										}
										%>
									</select>
									<script>
										document.getElementsByName("cboAssUserName11")[0].value = "<%=strArrUserCode[11]%>";
									</script>
								</td>
								<td class="list_data_bg"></td>
							</tr>
							<tr>
								<td class="list_data_bg">6</td>
								<td class="list_data_bg_left"><%=strArrLabel[25]%></td>
								<td class="list_data_bg">
									<select style="width:100%" name="cboAssUserName6" id="cboAssUserName6">
										<option selected value="">---</option>
										<option value="0">Gạch chéo</option>
										<%
										for (int i=0;i<generateGRComboList.size();i++) {
											hashtable = (Hashtable)generateGRComboList.get(i);
										%>
											<option value="<%=(String)hashtable.get("user_cd")%>"><%=(String)hashtable.get("user_name")%></option>
										<%
										}
										%>
									</select>
									<script>
										document.getElementsByName("cboAssUserName6")[0].value = "<%=strArrUserCode[6]%>";
									</script>
								</td>
								<td class="list_data_bg"></td>
								<td class="list_data_bg">12</td>
								<td class="list_data_bg_left"><%=strArrLabel[28]%></td>
								<td class="list_data_bg">
									<select style="width:100%" name="cboAssUserName12" id="cboAssUserName12">
										<option selected value="">---</option>
										<option value="0">Gạch chéo</option>
										<%
										for (int i=0;i<generateCOMComboList.size();i++) {
											hashtable = (Hashtable)generateCOMComboList.get(i);
										%>
											<option value="<%=(String)hashtable.get("user_cd")%>"><%=(String)hashtable.get("user_name")%></option>
										<%
										}
										%>
									</select>
									<script>
										document.getElementsByName("cboAssUserName12")[0].value = "<%=strArrUserCode[12]%>";
									</script>
								</td>
								<td class="list_data_bg"></td>
							</tr>
						</tbody>
					</table>
				</td>-->
				<td class="list_data_bg_left" colSpan="3">
					Phòng ban
					<select style="width: 30%" name="cboDeptList_Approval" id="cboDeptList_Approval">
						<option value="">---Chọn---</option>
						<option value="vdm">VDM</option>
						<%
						for (int i=0;i<listDept.size();i++) {
							hashtable = (Hashtable)listDept.get(i);
						%>
							<option value="<%=(String)hashtable.get("Dept_Code")%>"><%=(String)hashtable.get("Dept_Code")%> - <%=(String)hashtable.get("Dept_Name")%></option>
						<%
						}
						%>
					</select>
					Người duyệt
					<select style="width: 30%" name="cboUserNameList" id="cboUserNameList">
						<option value="">---Chọn---</option>
						<option value="0">---Gạch chéo---</option>
					</select>
					<table width="100%" id="tblUserNameList" class="table_border_bg" align="center">
							<tr>
								<td class="list_data_bg">Bước duyệt</td>
								<td class="list_data_bg">Phòng ban</td>
								<td class="list_data_bg">Người duyệt</td>
								<td class="list_data_bg" width="5%">Xóa</td>
							</tr>
							<tr id="trUserNameRow" name="trUserNameRow" style="display:none">
								<td class="list_data_bg"></td>
								<td class="list_data_bg_left"></td>
								<td class="list_data_bg_left"></td>
								<td class="list_data_bg">
									<input type="hidden" name="hedtUserNameCode">
									<a href="javascript:void(0)" onclick="deleteUserNameRow(this)">
									<img border="0" src="/imart/sprist/sep/common/gif/delete.gif" align="absmiddle" title="Xóa"/>
									</a>
								</td>
							</tr>
					</table>
				</td>
			</tr>
			<%
			}
			%>
			<tr>
				<td align="center" colspan="4" class="list_title_bg">
				<table class="button">
					<tr>
						<%if(DocSeqNo.equals("")){%>
						<td class="button_bg"><input type="button" id="btnESign_Apply" value="<%=strArrLabel[66]%>"/></td>
						<td>&nbsp;</td>
						<%
						}
						%>
						<%if(NodeId.equals("edp_eSign_app0")){%>
						<td class="button_bg"><input type="button" id="btnESign_ReApply" value="<%=strArrLabel[67]%>"/></td>
						<td>&nbsp;</td>
						<%
						}
						%>
						<%if(NodeId.equals("edp_eSign_close")){%>
						<td class="button_bg"><input type="button" id="btnESign_Close" value="<%=strArrLabel[68]%>"/></td>
						<td>&nbsp;</td>
						<%
						}
						%>
						<%if(!DocSeqNo.equals("") && (!NodeId.equals("edp_eSign_app0") && !NodeId.equals("edp_eSign_close"))){%>
						<td class="button_bg"><input type="button" id="btnESign_Approval" value="<%=strArrLabel[69]%>"/></td>
						<td>&nbsp;</td>
						<%
						}
						%>
						<%if(NodeId.equals("edp_eSign_app0")){%>
						<td class="button_bg"><input type="submit" id="btnESign_Cancel" value="<%=strArrLabel[70]%>"/></td>
						<td>&nbsp;</td>
						<%
						}
						%>
						<%if(!DocSeqNo.equals("") && !NodeId.equals("edp_eSign_app0") && !NodeId.equals("edp_eSign_close")){%>
						<td class="button_bg"><input type="submit" id="btnESign_ReturnApply" value="<%=strArrLabel[71]%>"/></td>
						<td>&nbsp;</td>
						<td class="button_bg"><input type="button" id="btnESign_Return" value="<%=strArrLabel[72]%>"/></td>
						<td>&nbsp;</td>
						<%
						}
						%>
						<!--<td class="button_bg"><input type="button" id="btnESign_ShowFlow" value="Xem lưu trình"/></td>
						<td>&nbsp;</td>-->
						<td class="button_bg"><input type="button" id="btnESign_ShowFlowHistory" value="<%=strArrLabel[73]%>"/></td>
						<td>&nbsp;</td>
						<!--<td class="button_bg"><input type="button" id="btnSaveSetting" value="Test"/></td>
						<td>&nbsp;</td>-->
					</tr>
				</table>
				</td>
			</tr>
			<tr>
				<td colspan="4" class="list_title_bg">
					<div id="divFileName"></div>
				</td>
			</tr>
		</tbody>
	</table>
	<input name="hedtAssUserCodeList" type="hidden" value="">
	<input name="hedtNumberSeal" type="hidden" value="<%=NumberSeal%>">
	<input name="hedtFileType" type="hidden" value="">
	<input name="hedtDocSeqNo" type="hidden" value="<%=DocSeqNo%>">
	<input name="hedtUserName" type="hidden" value="<%=user_name%>">
	<input name="hedtDeptShort" type="hidden" value="<%=department_short_name%>">
</form>
<script language="javascript">
	$(document).ready(function() {
		getEsign();
		if(<%=StringUtils.stringToInt(request.getParameter("isLoadForm"))%>==1){
			document.getElementById("divTitle").innerHTML="<%=strArrLabel[65]%> [<%=DocCode%>. <%=DocName%>] [<%=Title%>]";
			var iFileId = "<%=DocFileId%>";
			var sDocCode = "<%=DocSeqNo%>";
			document.getElementById("divFileName").innerHTML = "<embed type='application/pdf' src='/imart/vdmupload/esign/temp/"+sDocCode+"/"+iFileId+".pdf#toolbar=1&navpanes=0&scrollbar=0' width='100%' height='870'>";
		}
		
		$(function() {
			$("#edtDesiredDate").datepicker();
			$(".date").mask("9999/99/99");
			$.datepicker.setDefaults({
				dateFormat: 'yy/mm/dd'
			});
		});
	
		$("#cboSealList").change(function() {
			getEsign();
		});
		
	
		$("#cboDeptList").change(function(e){
			//get the form data and then serialize that
			dataString = $("#formVM").serialize();
		 
			//get the form data using another method 
			var depCode = this.value; 
		   
			dataString = "depCode=" + depCode;
			
			$("#cboDocList").find('option').each(function() {
				if ( $(this).val() != '' ) {
					$(this).remove();
				}
			});
			
			//make the AJAX request, dataType is set to json
			//meaning we are expecting JSON data in response from the server
			$.ajax({
				type: "GET",
				url: "EDPServlet?action=10",
				data: dataString,
				dataType: "json",
			   
				//if received a response from the server
				success: function( data, textStatus, jqXHR) {
					//our country code was correct so we have some information to display
					
					var items = data;
					//response(items);
					
					for(var i=0; i<items.length;i ++) {
						var strdocCode = items[i].split("@");
						$('#cboDocList').append('<option value='+ strdocCode[0] +'>'+ strdocCode[0] + '. ' + strdocCode[1] + '</option>');	
					}
				},
			   
				//If there was no resonse from the server
				error: function(jqXHR, textStatus, errorThrown){
					 console.log("Something really bad happened " + textStatus);
					  //$("#ajaxResponse").html(jqXHR.responseText);
					  //alert("error");
				},
			   
				//capture the request before it was sent to server
				beforeSend: function(jqXHR, settings){
					//adding some Dummy data to the request
					settings.data += "&dummyData=whatever";
					//disable the button until we get the response
					//$('#myButton').attr("disabled", true);
					//alert("beforeSend");
				},
			   
				//this is called after the response or error functions are finished
				//so that we can take some action
				complete: function(jqXHR, textStatus){
					//enable the button 
					//$('#myButton').attr("disabled", false);
					//alert("complete");
				}
	 
			});      
		});
		
		$("#cboDocList").change(function(e){
			//get the form data and then serialize that
			dataString = $("#formVM").serialize();
		 
			//get the form data using another method 
			var docCode = this.value; 
		   
			dataString = "docCode=" + docCode;
			
			//make the AJAX request, dataType is set to json
			//meaning we are expecting JSON data in response from the server
			$.ajax({
				type: "GET",
				url: "EDPServlet?action=11",
				data: dataString,
				dataType: "json",
			   
				//if received a response from the server
				success: function( data, textStatus, jqXHR) {
					//our country code was correct so we have some information to display
					var items = data;
					document.formVM.hedtNumberSeal.value = items[0];
					document.formVM.hedtFileType.value = items[1];
					document.formVM.cboSealList.value = "1";
					/* if(items[0] != ""){
						
						document.formVM.cboClassify.value = items[2];
						document.formVM.edtPageFrom.value = items[3];
						document.formVM.edtPageTo.value = items[4];
						document.formVM.cboSearchScope.value = items[5];
						document.formVM.cboAssUserName1.value = items[6];
						document.formVM.cboAssUserName2.value = items[7];
						document.formVM.cboAssUserName3.value = items[8];
						document.formVM.cboAssUserName4.value = items[9];
						document.formVM.cboAssUserName5.value = items[10];
						document.formVM.cboAssUserName6.value = items[11];
						document.formVM.cboAssUserName7.value = items[12];
						document.formVM.cboAssUserName8.value = items[13];
						document.formVM.cboAssUserName9.value = items[14];
						document.formVM.cboAssUserName10.value = items[15];
						document.formVM.cboAssUserName11.value = items[16];
						document.formVM.cboAssUserName12.value = items[17];
						getEsign();
					} */
				},
			   
				//If there was no resonse from the server
				error: function(jqXHR, textStatus, errorThrown){
					 console.log("Something really bad happened " + textStatus);
					  //$("#ajaxResponse").html(jqXHR.responseText);
					  //alert("error");
				},
			   
				//capture the request before it was sent to server
				beforeSend: function(jqXHR, settings){
					//adding some Dummy data to the request
					settings.data += "&dummyData=whatever";
					//disable the button until we get the response
					//$('#myButton').attr("disabled", true);
					//alert("beforeSend");
				},
			   
				//this is called after the response or error functions are finished
				//so that we can take some action
				complete: function(jqXHR, textStatus){
					//enable the button 
					//$('#myButton').attr("disabled", false);
					//alert("complete");
				}
	 
			});
		});
		
		$("#cboDeptList_Approval").change(function(e){
			//get the form data and then serialize that
			dataString = $("#formVM").serialize();
		 
			//get the form data using another method 
			var deptCode = this.value; 
		   
			dataString = "hedtDeptCode=" + deptCode;
			
			//document.formVM.hedtDeptCodeList.value = deptCode;
			
			$("#cboUserNameList").find('option').each(function() {
				if ( $(this).val() != '' ) {
					$(this).remove();
				}
			});
			
			//make the AJAX request, dataType is set to json
			//meaning we are expecting JSON data in response from the server
			$.ajax({
				type: "GET",
				url: "EDPServlet?action=16",
				data: dataString,
				dataType: "json",
			   
				//if received a response from the server
				success: function( data, textStatus, jqXHR) {
					//our country code was correct so we have some information to display

					var items = data;
					var strEmptyVal = "0";
					var strEmptyName = "Gạch chéo";
					//alert(items);
					for(var i=0; i<items.length;i ++) {
						var strSerial = items[i].split("@");
						$('#cboUserNameList').append('<option value='+ strSerial[0] +'>'+ strSerial[1] +'</option>');
					}
					$('#cboUserNameList').append('<option value='+ strEmptyVal +'>' + strEmptyName + '</option>');
				},
			   
				//If there was no resonse from the server
				error: function(jqXHR, textStatus, errorThrown){
					 console.log("Something really bad happened " + textStatus);
					  //$("#ajaxResponse").html(jqXHR.responseText);
					  //alert("error");
				},
			   
				//capture the request before it was sent to server
				beforeSend: function(jqXHR, settings){
					//adding some Dummy data to the request
					settings.data += "&dummyData=whatever";
					//disable the button until we get the response
					//$('#myButton').attr("disabled", true);
					//alert("beforeSend");
				},
			   
				//this is called after the response or error functions are finished
				//so that we can take some action
				complete: function(jqXHR, textStatus){
					//enable the button 
					//$('#myButton').attr("disabled", false);
					//alert("complete");
				}
	 
			});
		});
		
		$("#cboUserNameList").change(function(e){
			//get the form data and then serialize that
            dataString = $("#formVM").serialize();
          	var iRowIndex = $(this).closest('td').parent()[0].sectionRowIndex - 1;
			
            //get the form data using another method 
            var empCode = this.value.trim(); 
            
            if(empCode == ""){
            	return false;
            }
             
            dataString = "sEmpCode=" + empCode;
                                    
            //make the AJAX request, dataType is set to json
            //meaning we are expecting JSON data in response from the server
            $.ajax({
                type: "GET",
                url: "EDPServlet?action=17",
                data: dataString,
                dataType: "json",
               
                //if received a response from the server
                success: function( data, textStatus, jqXHR) {
                    //our country code was correct so we have some information to display
                     if(data.success){
                     	if(data.empInfo.FMTEMP != ""){
							//Copy dong template ra thanh dong cuoi cung
							$("#tblUserNameList").append($("#tblUserNameList tr:nth-child(2)").clone());
		
							//Lay object dong cuoi cung
							objLastRow = $("#tblUserNameList tr:last");

							//Dem xem dong cuoi cung la dong thu bao nhieu
							iRowCount = $("table#tblUserNameList tr:last").index()-1;
							
							//Hien thi dong moi them ra
							document.getElementsByName('trUserNameRow')[iRowCount].style.display = "";
												
							//Set lai so thu tu dong
							objLastRow.find('td:eq(0)').html(iRowCount);
							objLastRow.find('td:eq(1)').html(data.empInfo.Dept_Name_VN);
							objLastRow.find('td:eq(2)').html(data.empInfo.user_name);
							document.getElementsByName("hedtUserNameCode")[iRowCount].value = data.empInfo.user_cd;
	                    }
                     } 
                     //display error message
                     else {
                     	//Copy dong template ra thanh dong cuoi cung
						$("#tblUserNameList").append($("#tblUserNameList tr:nth-child(2)").clone());
	
						//Lay object dong cuoi cung
						objLastRow = $("#tblUserNameList tr:last");

						//Dem xem dong cuoi cung la dong thu bao nhieu
						iRowCount = $("table#tblUserNameList tr:last").index()-1;
					
						//Hien thi dong moi them ra
						document.getElementsByName('trUserNameRow')[iRowCount].style.display = "";
											
						//Set lai so thu tu dong
						objLastRow.find('td:eq(0)').html(iRowCount);
						objLastRow.find('td:eq(1)').html('');
						objLastRow.find('td:eq(2)').html('Gạch chéo');
						document.getElementsByName("hedtUserNameCode")[iRowCount].value = '0';
                     }
                },
               
                //If there was no resonse from the server
                error: function(jqXHR, textStatus, errorThrown){
                     console.log("Something really bad happened " + textStatus);
                      //$("#ajaxResponse").html(jqXHR.responseText);
                },
               
                //capture the request before it was sent to server
                beforeSend: function(jqXHR, settings){
                    //adding some Dummy data to the request
                    settings.data += "&dummyData=whatever";
                    //disable the button until we get the response
                    //$('#myButton').attr("disabled", true);
                },
               
                //this is called after the response or error functions are finsihed
                //so that we can take some action
                complete: function(jqXHR, textStatus){
                    //enable the button 
                    //$('#myButton').attr("disabled", false);
                }
     
            });
			
		});
		
		$('#btnSaveSetting').click(function() {
			//Danh sach confirm & approve
			var strUserCodeList = "", checkNub=0;
			for(var i=1; i<document.getElementsByName("hedtUserNameCode").length; i++){
				checkNub = checkNub + 1;
				strUserCodeList = strUserCodeList + document.getElementsByName("hedtUserNameCode")[i].value + "@";
			}
			if(checkNub == 0){
				alert("Vui lòng thiết định các bước phê duyệt!");
				return false;
			}
			if(checkNub >= document.formVM.hedtNumberSeal.value){
				alert("Quá số người duyệt đã quy định!");
				return false;
			}
			document.formVM.hedtAssUserCodeList.value = strUserCodeList.substring(0, strUserCodeList.length-1);
			
			alert(document.formVM.hedtAssUserCodeList.value);
		});
		
		$('#btnESign_Apply').click(function() {
			if(document.formVM.hedtDocSeqNo.value==""){
				if(document.formVM.cboDocList.value==""){
					document.formVM.cboDocList.focus();
					alert("Vui lòng chọn loại văn bản!");
					return false;
				}
				if(document.formVM.edtTitle.value==""){
					document.formVM.edtTitle.focus();
					alert("Vui lòng nhập tiêu đề!");
					return false;
				}
				if(document.formVM.edtDesiredDate.value==""){
					document.formVM.edtDesiredDate.focus();
					alert("Vui lòng nhập ngày mong muốn!");
					return false;
				}
				if(document.formVM.edtDesiredDate.value < getTomorrowJP().toString()){
					document.formVM.edtDesiredDate.focus();
					alert("Ngày mong muốn phải lớn hơn ngày phát hành ít nhất một ngày!");
					return false;
				}
				if(document.formVM.hedtDocFileId.value=="0"){
					document.formVM.edtDocFileId.focus();
					alert("Vui lòng upload file văn bản!");
					return false;
				}
				
				//Danh sach confirm & approve
				var strUserCodeList = "", checkNub=0;
				for(var i=1; i<document.getElementsByName("hedtUserNameCode").length; i++){
					if(document.getElementsByName("hedtUserNameCode")[i].value != "0" && document.formVM.cboDocList.value != "E414-001" &&
						("@" + strUserCodeList).indexOf("@" + document.getElementsByName("hedtUserNameCode")[i].value + "@") != -1){
						alert("Người duyệt trùng lập!");
						document.getElementsByName("hedtUserNameCode")[i].focus();
						return false;
					}
					if(document.getElementsByName("hedtUserNameCode")[i].value == "<%=strUserCd%>" && document.formVM.cboDocList.value != "E414-001"){
						alert("Người duyệt không được trùng với người phát hành!");
						document.getElementsByName("hedtUserNameCode")[i].focus();
						return false;
					}
					checkNub = checkNub + 1;
					strUserCodeList = strUserCodeList + document.getElementsByName("hedtUserNameCode")[i].value + "@";
				}
				if(checkNub == 0){
					alert("Vui lòng thiết định các bước phê duyệt!");
					return false;
				}
				if(checkNub >= document.formVM.hedtNumberSeal.value){
					alert("Quá số người duyệt đã quy định!");
					return false;
				}
				document.formVM.hedtAssUserCodeList.value = strUserCodeList.substring(0, strUserCodeList.length-1);
			}
			
			var text = "<%=strArrLabel[75]%>";
			if (confirm(text) == true) {
				document.formVM.action='EDPServlet?action=6001';
				document.formVM.submit();
			}
		});
		
		$('#btnESign_ReApply').click(function() {
			if(document.formVM.edtTitle.value==""){
				document.formVM.edtTitle.focus();
				alert("Vui lòng nhập tiêu đề!");
				return false;
			}
			if(document.formVM.edtDesiredDate.value==""){
				document.formVM.edtDesiredDate.focus();
				alert("Vui lòng nhập ngày mong muốn!");
				return false;
			}
			if(document.formVM.hedtDocFileId.value=="0"){
				document.formVM.edtDocFileId.focus();
				alert("Vui lòng upload file văn bản!");
				return false;
			}
			
			//Danh sach confirm & approve
			var strUserCodeList = "", checkNub=0;
			for(var i=1; i<document.getElementsByName("hedtUserNameCode").length; i++){
				if(document.getElementsByName("hedtUserNameCode")[i].value != "0" && document.formVM.cboDocList.value != "E414-001" &&
					("@" + strUserCodeList).indexOf("@" + document.getElementsByName("hedtUserNameCode")[i].value + "@") != -1){
					alert("Người duyệt trùng lập!");
					document.getElementsByName("hedtUserNameCode")[i].focus();
					return false;
				}
				if(document.getElementsByName("hedtUserNameCode")[i].value == "<%=strUserCd%>" && document.formVM.cboDocList.value != "E414-001"){
					alert("Người duyệt không được trùng với người phát hành!");
					document.getElementsByName("hedtUserNameCode")[i].focus();
					return false;
				}
				checkNub = checkNub + 1;
				strUserCodeList = strUserCodeList + document.getElementsByName("hedtUserNameCode")[i].value + "@";
			}
			if(checkNub == 0){
				alert("Vui lòng thiết định các bước phê duyệt!");
				return false;
			}
			if(checkNub >= document.formVM.hedtNumberSeal.value){
				alert("Quá số người duyệt đã quy định!");
				return false;
			}
			document.formVM.hedtAssUserCodeList.value = strUserCodeList.substring(0, strUserCodeList.length-1);
			
			var text = "<%=strArrLabel[76]%>";
			if (confirm(text) == true) {
				document.formVM.action='EDPServlet?action=6002';
				document.formVM.submit();
			}
		});
		
		$('#btnESign_Approval').click(function() {
			var text = "<%=strArrLabel[77]%>";
			if (confirm(text) == true) {
				document.formVM.action='EDPServlet?action=6002';
				document.formVM.submit();
			}
		});
		
		$('#btnESign_ReturnApply').click(function() {
			var text = "<%=strArrLabel[78]%>";
			if (confirm(text) == true) {
				document.formVM.action='EDPServlet?action=6003';
				document.formVM.submit();
			}
		});
		
		$('#btnESign_Return').click(function() {
			var text = "<%=strArrLabel[79]%>";
			if (confirm(text) == true) {
				document.formVM.action='EDPServlet?action=6004';
				document.formVM.submit();
			}
		});
		
		$('#btnESign_Close').click(function() {
			var text = "<%=strArrLabel[80]%>";
			if (confirm(text) == true) {
				document.formVM.action='EDPServlet?action=6005';
				document.formVM.submit();
			}
		});
		
		$('#btnESign_Cancel').click(function() {
			var text = "<%=strArrLabel[81]%>";
			if (confirm(text) == true) {
				document.formVM.action='EDPServlet?action=6006';
				document.formVM.submit();
			}
		});
		
		$('#btnESign_ShowFlowHistory').click(function() {	
			var DocSeqNo = "<%=DocSeqNo%>";
			openVNMPopUpOnly("EDPServlet?action=14&DocSeqNo=" + DocSeqNo, "FlowHistory");
		});
		
		$('#btnESign_ShowFlowApproval').click(function() {	
			var DocSeqNo = "<%=DocSeqNo%>";
			openVNMPopUpOnly("EDPServlet?action=15&DocSeqNo=" + DocSeqNo, "FlowHistory");
		});
		
		if("<%=NodeId%>" == "" || "<%=NodeId%>" == "edp_eSign_app0"){
			//The hien dau *
			for(var i=0; i<document.getElementsByName('sp_edp_eSign_app0').length; i++){
				document.getElementsByName('sp_edp_eSign_app0')[i].style.display = "inline";
			}
			
			<% String strUserName = "";
				String strUserDept_Name = "";
				String strUserCode = "";
			for(int i=0; i<listArrUserCode.size(); i++){
				hashtable = (Hashtable)listArrUserCode.get(i);
				
				if(((String)hashtable.get("UserCd")).equals("0")){
					strUserName = "Gạch chéo";
					strUserDept_Name = "";
					strUserCode = "0";
				}else{
					strUserName = (String)hashtable.get("UserName");
					strUserDept_Name = (String)hashtable.get("UserDept_Name");
					strUserCode = (String)hashtable.get("UserCd");
				}
				
			%>
				//Copy dong template ra thanh dong cuoi cung
				$("#tblUserNameList").append($("#tblUserNameList tr:nth-child(2)").clone());

				//Lay object dong cuoi cung
				objLastRow = $("#tblUserNameList tr:last");

				//Dem xem dong cuoi cung la dong thu bao nhieu
				iRowCount = $("table#tblUserNameList tr:last").index()-1;
				
				//Hien thi dong moi them ra
				document.getElementsByName('trUserNameRow')[iRowCount].style.display = "";
				
				//Set lai so thu tu dong
				objLastRow.find('td:eq(0)').html(iRowCount);
				objLastRow.find('td:eq(1)').html("<%=strUserDept_Name%>");
				objLastRow.find('td:eq(2)').html("<%=strUserName%>");
				document.getElementsByName("hedtUserNameCode")[iRowCount].value = "<%=strUserCode%>";
			<%
			}
			%>
		}
		
		$(".numericOnly").keypress(function (e) {
			if (String.fromCharCode(e.keyCode).match(/[^0-9]/g)) return false;
		});
		
	});
	
	function deleteUserNameRow(obj){
		var iRowIndex = $(obj).closest('td').parent()[0].sectionRowIndex;
		document.getElementById("tblUserNameList").deleteRow(iRowIndex);
		
		//Set lai so thu tu dong
		var checkNub = 2;
		for(var i=1; i<document.getElementsByName("hedtUserNameCode").length; i++){
			checkNub = checkNub + 1;
			
			//Lay object dong tu dong thu 3
			objLastRow = $("#tblUserNameList tr:nth-child("+checkNub+")");
			objLastRow.find('td:eq(0)').html(i);
		}
		
	}
	
	function docDownload(){
		if(document.formVM.cboDocList.value == ""){
			alert("Vui lòng chọn loại văn bản cần tải");
			return false;
		}
		document.formVM.action = "EDPServlet?action=6007&sDocCode=" + document.formVM.cboDocList.value;
		document.formVM.submit();
	}
	
	//Kiem tra file
	function checkFile(iCase) {
		var sFileId="", sButtonId="", sHideFileId="";
		if (iCase == 0) {
			sFileId = 'edtDocFileId';
			sButtonId = 'btnDocUpload';
			sHideFileId = 'hedtDocFileId';
		} else {
			sFileId = 'edtAttachedFilesId'+iCase;
			sButtonId = 'btnAttUpload'+iCase;
			sHideFileId = 'hedtAttFileId'+iCase;
		}
		//Kiem tra neu da co file roi thi yeu cau xoa file truoc khi up file moi
		if(document.getElementById(sHideFileId).value != "0"){
			alert("Vui lòng xóa file hiện tại trước khi upload file mới!");
			document.getElementById(sButtonId).disabled = true;
			return false;
		}	
		
		var ext = document.getElementById(sFileId).value;

		ext = ext.substring(ext.length-3,ext.length);
		ext = ext.toLowerCase();

		//Kiem tra file la PDF moi cho up
		if(ext == 'pdf') {
			var fileSize = document.getElementById(sFileId).files[0].size;
			//Kiem tra dung luong file
			//Nho hon 5MB va file chinh nho hon 3MB
			if((fileSize > 5242880) || (iCase == 0 && fileSize > 3145728)){
				alert("Vui lòng kiểm tra dung lượng file cần upload!");
				document.getElementById(sButtonId).disabled = true;
				return false;
			} else {
				document.getElementById(sButtonId).disabled = false;
				return true;
			}
		}
		else if (ext == "") {
			document.getElementById(sButtonId).disabled = true;
			alert("Vui lòng chọn file cần upload!");
			return false;
		}
		else {
			document.getElementById(sButtonId).disabled = true;
			alert("File không hợp lệ, vui lòng chọn file khác!");
			return false; 
		}
	}
	//Upload file
	function performAjaxSubmit(iCase) {
		var sFileId="", sButtonId="", sFileTextId="";
		if (iCase == 0) {
			sFileId = 'edtDocFileId';
			sButtonId = 'btnDocUpload';
			sFileTextId = 'spDocFileName';
		} else {
			sFileId = 'edtAttachedFilesId'+iCase;
			sButtonId = 'btnAttUpload'+iCase;
			sFileTextId = 'spAttFileName'+iCase;
		}
		
		var x = document.getElementById(sFileId);
		if ('files' in x) {
			var edtLogFile = document.getElementById(sFileId).files[0];
			var formdata = new FormData();
			formdata.append(sFileId, edtLogFile);	        		

			var xhr = new XMLHttpRequest();

			xhr.open("POST","UploadServlet?action=6004&iCase=" + iCase, true);
			xhr.send(formdata);

			xhr.onload = function(e) {
				if (this.status == 200) {
					alert("Upload thành công! / Tải file hoàn tất!");
					document.getElementById(sFileTextId).innerHTML = this.responseText;
					document.getElementById(sButtonId).disabled = true;
				}
			};
		}
		else {
			alert("Phiên bản trình duyệt không tương thích, vui lòng liên hệ Admin!");
			return false;
		}
	}
	
	function doDownload(iCase){
		var sHideFileId = "";
		if(iCase == 1){
			sHideFileId = 'hedtFileIdVN';
		}
		else if(iCase == 2){
			sHideFileId = 'hedtFileIdJP';
		}
		else if(iCase == 3){
			sHideFileId = 'hedtFileIdEN';
		}
		
		var iFileId = document.getElementById(sHideFileId).value;
		
		document.formVM.action='UploadServlet?action=5026&iFileId=' + iFileId;
		document.formVM.submit();
	}
	//Xóa file
	function deleteFile(iCase){
		var sFileId="", sFileTextId="", sHideFileId="";
		if (iCase == 0) {
			sFileId = 'edtDocFileId';
			sFileTextId = 'spDocFileName';
			sHideFileId = 'hedtDocFileId';
		} else {
			sFileId = 'edtAttachedFilesId'+iCase;
			sFileTextId = 'spAttFileName'+iCase;
			sHideFileId = 'hedtAttFileId'+iCase;
		}
		
		var iFileId = document.getElementById(sHideFileId).value;
		
		if(iFileId != "0"){
			var xhr = new XMLHttpRequest();
		
			xhr.open("POST","UploadServlet?action=6005&iCase=" + iCase + "&iFileId=" + iFileId, true);
			
			xhr.onreadystatechange = function() {
				if (xhr.readyState != 4)  { return; }
				
				if(xhr.responseText == ""){
					alert('Failed, please check your data!');			
				}
				else {
					if(this.responseText != ""){
						alert('Delete finished! / Xóa file thành công!');
					}
					document.getElementById(sFileTextId).innerHTML = this.responseText;
				}
			};
			xhr.send();   
		}
	}
	
	//Xem trước khi trình ký
	function doPreview(){
		var iFileId = document.formVM.hedtDocFileId.value;
		var iClassify = document.formVM.cboClassify.value;
		var iPageFrom = document.formVM.edtPageFrom.value;
		var iPageTo = document.formVM.edtPageTo.value;
		
		var iDocCode;
		if("<%=DocSeqNo%>" == ""){
			iDocCode = document.formVM.cboDocList.value;
		}
		else{
			iDocCode = "<%=DocCode%>";
		}
		if(iDocCode == ""){
			alert("Vui lòng chọn loại văn bản trình ký!");
			return false;
		}
		if(iPageFrom < 0 || iPageFrom > iPageTo){
			document.formVM.edtPageFrom.focus();
			alert("Lỗi trang ký tự chọn!");
			return false;
		}
		openVNMPopUpOnly("EDPServlet?action=9&iDocCode="+iDocCode+"&iFileId="+iFileId+
			"&iClassify="+iClassify+"&iPageFrom="+iPageFrom+"&iPageTo="+iPageTo, "PreviewDocument");
	}
	
	//Xem văn bản đính kèm
	function doPreviewAttached(iCase){
		var sAttId="", sAttName="", sDocSeq="";
		sDocSeq = "<%=DocSeqNo%>";
		
		if(sDocSeq != ""){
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
			openVNMPopUpOnly("/imart/vdmupload/esign/temp/"+sDocSeq+"/attachment/"+sAttId+".pdf",sAttName);
		}else{
			if(iCase == 1){
				sAttId = document.formVM.hedtAttFileId1.value;
			}else if(iCase == 2){
				sAttId = document.formVM.hedtAttFileId2.value;
			}else if(iCase == 3){
				sAttId = document.formVM.hedtAttFileId3.value;
			}else if(iCase == 4){
				sAttId = document.formVM.hedtAttFileId4.value;
			}else if(iCase == 5){
				sAttId = document.formVM.hedtAttFileId5.value;
			}
			openVNMPopUpOnly("/imart/vdmupload/esign/securityfile/"+sAttId+".pdf",sAttName);
		}
		//openVNMPopUpOnly("/imart/vdmupload/esign/temp/"+sDocSeq+"/attachment/"+sAttId+".pdf",sAttName);
	}
	
	//Dấu mọc thường
	function createESign1(userName, userCode){
		document.getElementById("divESign").innerHTML="";
		document.getElementById("divESign").innerHTML="<canvas id='myCanvas' width='200' height='100'>";
		var c = document.getElementById("myCanvas");
		var ctx = c.getContext("2d");
		ctx.lineWidth = 2;
		ctx.beginPath();
		ctx.strokeStyle = 'red';
		ctx.arc(95,50,30,0,2*Math.PI);
		ctx.stroke();
		ctx.fillStyle = 'red';
		if(userName.length > 6){
			ctx.font = "11px Arial";
		}else{
			ctx.font = "13px Arial";
		}
		ctx.textAlign = 'center';
		if (typeof userCode == "undefined"){
			ctx.fillText(userName,95,55);
		}else {
			ctx.fillText(userName,95,50);
			ctx.fillText(userCode,95,66);
		}
	}
	
	//Dấu mọc có ngày tháng và phòng ban
	function createESign2(depName, userName, userCode){
		document.getElementById("divESign").innerHTML="";
		document.getElementById("divESign").innerHTML="<canvas id='myCanvas' width='200' height='100'>";
		var c = document.getElementById("myCanvas");
		var ctx = c.getContext("2d");
		ctx.lineWidth = 2;
		ctx.beginPath();
		ctx.strokeStyle = 'red';
		ctx.arc(95,50,40,0,2*Math.PI);
		ctx.stroke();
		ctx.fillStyle = 'red';
		ctx.textAlign = 'center';
		ctx.font = "13px Arial";
		if("<%=strLocalCd%>" == "en"){
			if (depName.length > 6){
				ctx.font = "10px Arial";
				ctx.fillText(depName,95,30);
			}else{
				ctx.font = "13px Arial";
				ctx.fillText(depName,95,30);
			}
		} else{
			if (depName.length > 4){
				ctx.font = "9px Arial";
				ctx.fillText(depName,95,30);
			} else{
				ctx.font = "13px Arial";
				ctx.fillText(depName,95,30);
			}
		}
		
		ctx.font = "13px Arial";
		ctx.fillText(getTodayJP().toString(),95,48);
		if (typeof userCode == "undefined"){
			if (userName.length > 8){
				ctx.font = "11px Arial";
				ctx.fillText(userName,95,70);  
			}else{
				ctx.font = "13px Arial";
				ctx.fillText(userName,95,70);  
			}
			
		}else {
			if (userName.length > 8){
			ctx.font = "11px Arial";
			ctx.fillText(userName,95,65);
			ctx.fillText(userCode,95,80);   
			}else{
				ctx.font = "13px Arial";
				ctx.fillText(userName,95,65);
				ctx.fillText(userCode,95,80);   
			}
		}
		
		ctx.moveTo(135,50);
		ctx.lineTo(55,50);
		ctx.moveTo(133,35);
		ctx.lineTo(57,35);
		ctx.stroke();
	}
	
	//Lấy mọc cần đóng
	function getEsign(){
		if("<%=NodeId%>" != "edp_eSign_close"){
			var UserName = "<%=user_name%>".split(" ");
			if(document.formVM.cboSealList.value=="1") {
				createESign1(UserName[0], UserName[1]);
			} else if(document.formVM.cboSealList.value=="2") {
				createESign2("<%=department_short_name%>", UserName[0], UserName[1]);
			} else if(document.formVM.cboSealList.value=="3") {
				createESign2("VDM", UserName[0], UserName[1]);
			} else {
				document.formVM.cboSealList.value = "1";
				createESign1(UserName[0], UserName[1]);
			}
		}
	}
	
	function getPage(){
		if(document.formVM.cboClassify.value=="4"){
			document.getElementById('edtPage').style.display = "inline";
		}else{
			document.getElementById('edtPage').style.display = "none";
		}
	}
</script>
</body>
</html>