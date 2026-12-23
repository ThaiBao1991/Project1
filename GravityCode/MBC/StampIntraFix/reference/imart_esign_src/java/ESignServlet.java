package vnm.imart.wf.addon.edp.controller;

import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.FileWriter;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStreamWriter;
import java.io.PrintWriter;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.text.DateFormat;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.Hashtable;
import java.util.Iterator;
import java.util.List;

import javax.servlet.RequestDispatcher;
import javax.servlet.ServletContext;
import javax.servlet.ServletException;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

import org.apache.commons.fileupload.FileItem;
import org.apache.commons.fileupload.FileUploadException;
import org.apache.commons.fileupload.disk.DiskFileItemFactory;
import org.apache.commons.fileupload.servlet.ServletFileUpload;
import org.apache.commons.io.FileUtils;
import org.apache.commons.io.FilenameUtils;
import org.apache.poi.hssf.usermodel.HSSFCell;
import org.apache.poi.hssf.usermodel.HSSFRichTextString;
import org.apache.poi.hssf.usermodel.HSSFRow;
import org.apache.poi.hssf.usermodel.HSSFSheet;
import org.apache.poi.hssf.usermodel.HSSFWorkbook;
//import org.apache.poi.hssf.util.CellRangeAddress;
import org.apache.poi.ss.usermodel.Cell;
import org.apache.poi.ss.usermodel.CellStyle;
import org.apache.poi.ss.usermodel.Row;
import org.apache.poi.ss.usermodel.Sheet;
import org.apache.poi.ss.usermodel.Workbook;
import org.apache.poi.ss.usermodel.WorkbookFactory;
import org.apache.poi.ss.util.CellRangeAddress;
import org.apache.poi.ss.util.CellRangeAddressBase;
import org.apache.poi.xssf.usermodel.XSSFChartSheet;
import org.apache.poi.xssf.usermodel.XSSFWorkbook;

import org.apache.poi.poifs.filesystem.POIFSFileSystem;

import jp.co.intra_mart.foundation.security.AccessSecurityManager;
import jp.co.intra_mart.foundation.security.exception.AccessSecurityException;
import jp.co.intra_mart.foundation.security.exception.NoFilterException;

import net.sf.json.JSONArray;

import vn.com.nttdata.imart.wf.addon.WFConfiguration;
import vnm.imart.wf.addon.edp.com.AESencrp;
import vnm.imart.wf.addon.edp.com.DataPacket;
import vnm.imart.wf.addon.edp.com.ESignUtils;
import vnm.imart.wf.addon.edp.com.ObjectParam;
import vnm.imart.wf.addon.edp.com.PoiUtils;
import vnm.imart.wf.addon.edp.com.PoiUtilsXS;
import vnm.imart.wf.addon.edp.com.StringUtils;
import vnm.imart.wf.addon.edp.dao.SQLStandardDBCaller;

import com.google.gson.Gson;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import java.util.Date;

import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardCopyOption;

public class ESignServlet extends VNMServlet{
	/***
	 * Tuyen: Servlet dung cho phong ky thuat
	 */
	
	private static final long serialVersionUID = 1L;
	public String sReportFullPath = sReportPath + "esign";	
	
	//Initialize global variables
	public void init() throws ServletException {}
		
	public void destroy() {}
	
	public ESignServlet() {
        try {
            jbInit();
        } catch (Exception ex) {
            ex.printStackTrace();
        }
    }
	
	private void jbInit() throws Exception {}
	
	//Process the HTTP Get request
	public void doGet(HttpServletRequest request, HttpServletResponse response) throws
	ServletException, IOException {
		super.doGet(request, response);
		executeDoGet(request, response);
	}

	//Process the HTTP Post request
	public void doPost(HttpServletRequest request, HttpServletResponse response) throws
	ServletException, IOException {
		super.doPost(request, response);
		executeDoPost(request, response);
	}

	private void executeDoGet(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException 
			{
		int iAction = StringUtils.stringToInt(request.getParameter("action"));
		switch (iAction) 
		{
		case 1:
			showEDoc_Sub_ApproverList(request, response);
			break;
		case 2:
			showEDoc_Sub_ApproverHistory(request, response);
			break;
		case 3:
			showEDoc_Sub_ApproverFlow(request, response);
			break;
		case 4:
			showEDoc_DetailFormPage(request, response);
			break;
		case 5:
			showEShare_UserList(request, response);
			break;
		case 6:
			showEShare_PrintPage(request, response);
			break;
		case 7:
			chkUserInfo(request, response);
			break;
		case 8:
			showESign_TemplatePage(request, response);
			break;
		case 9:
			showOD_File(request, response);
			break;
		case 10:
			download_ODFile(request, response);
			break;
		case 11:
			showOD_PermissionPage(request, response);
			break;
		case 12:
			showOD_RevisePage(request, response);
			break;
		case 13:
			getEsignUserListAjax(request, response);
			break;
		default:
			break;
		}
	}

	private void executeDoPost(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException 
			{
		int iAction = StringUtils.stringToInt(request.getParameter("action"));
		switch (iAction) 
		{
		case 5000:
			showEDoc_CategoryList(request, response);
			break;
		case 5001:
			showEDoc_RegisterPage(request, response);
			break;
		case 5002:
			showEDoc_Sub_ApproverList(request, response);
			break;
		case 5003:
			saveEDoc_Config(request, response);
			showEDoc_RegisterPage(request, response);
			break;
		case 5004:
			showEDoc_ToBeApproveList(request, response);
			break;
		case 5005:
			saveEDoc_Process(request, response);
			showEDoc_ToBeApproveList(request, response);
			break;
		case 5006:
			showEDoc_ApprovePage(request, response);
			break;
		case 5007:
			saveEDoc_Sign(request, response);
			//showEDoc_ToBeApproveList(request, response);
			
			if(((String)request.getAttribute("sStepCd")).equals("00")){
				showEDoc_RegisterPage(request, response);
			}
			else{
				if( StringUtils.stringToInt((String)request.getAttribute("iEDocId")) == -1){
					//Neu khong con E-Sign de duyet & dang chon duyet tuan tu thi nhay tiep qua E-Share
					/*if(StringUtils.stringToInt(request.getParameter("iIsScascade")) == 1) {
						showEShare_ToBeConfirmList(request, response);
					}
					else{
						showEDoc_ToBeApproveList(request, response);
					}*/
					
					showEDoc_ToBeApproveList(request, response);
				}
				else{
					showEDoc_ApprovePage(request, response);
				}
			}
			break;
		case 5008:
			showEDoc_TransferToNextPage(request, response);
			break;
		case 5009:
			reloadSignedForm(request, response);
			showEDoc_DetailFormPage(request, response);
			break;
		case 5010:
			saveEDoc_Sign(request, response);
			showEDoc_TransferToNextPage(request, response);
			break;
		case 5011:
			showEDoc_SearchPage(request, response);
			break;
		case 5012:
			exportEsignSearchList(request, response);
			break;
		case 5013:
			reuseEDoc_Config(request, response);
			showEDoc_RegisterPage(request, response);
			break;
		case 5014:
			saveDelegate_Process(request, response);
			showEDoc_ToBeApproveList(request, response);
			/*if( StringUtils.stringToInt((String)request.getAttribute("iEDocId")) == -1){
				showEDoc_ToBeApproveList(request, response);
			}
			else{
				showEDoc_ApprovePage(request, response);
			}*/
			break;
		case 5015:
			showEShare_ApplyPage(request, response);
			break;
		case 5016:
			showEShare_AnswerPage(request, response);
			break;
		case 5017:
			showEShare_ToBeConfirmList(request, response);
			break;
		case 5018:
			showEShare_SearchList(request, response);
			break;
		case 5019:
			shareESignToEShare(request, response);
			showEShare_ApplyPage(request, response);
			break;
		case 5020:
			saveEDoc_Sign(request, response);
			shareESignToEShare(request, response);
			showEShare_ApplyPage(request, response);
			break;
		case 5021:
			saveEShareConfig(request, response);
			showEShare_ApplyPage(request, response);
			break;
		case 5022:
			showEShare_UserList(request, response);
			break;
		case 5023:
			saveEShareUserList(request, response);
			showEShare_UserList(request, response);
			break;
		case 5024:
			deleteEShareUserList(request, response);
			showEShare_ApplyPage(request, response);
			break;
		case 5025:
			clearEShareUserList(request, response);
			showEShare_ApplyPage(request, response);
			break;
		case 5026:
			sendEShare(request, response);
			//showEShare_ToBeConfirmList(request, response);
			if( StringUtils.stringToInt((String)request.getAttribute("iEShareDocId")) == -1){
				showEShare_ToBeConfirmList(request, response);
			}
			else{
				if(StringUtils.stringToInt((String)request.getAttribute("iEShareAssignId")) == -1){
					showEShare_ApplyPage(request, response);
				}
				else{
					showEShare_AnswerPage(request, response);
				}
			}
			break;
		case 5027:
			cancelEShare(request, response);
			//showEShare_ToBeConfirmList(request, response);
			if( StringUtils.stringToInt((String)request.getAttribute("iEShareDocId")) == -1){
				showEShare_ToBeConfirmList(request, response);
			}
			else{
				if(StringUtils.stringToInt((String)request.getAttribute("iEShareAssignId")) == -1){
					showEShare_ApplyPage(request, response);
				}
				else{
					showEShare_AnswerPage(request, response);
				}
			}
			break;
		case 5028:
			replyEShare(request, response);
			//showEShare_ToBeConfirmList(request, response);
			if( StringUtils.stringToInt((String)request.getAttribute("iEShareDocId")) == -1){
				showEShare_ToBeConfirmList(request, response);
			}
			else{
				if(StringUtils.stringToInt((String)request.getAttribute("iEShareAssignId")) == -1){
					showEShare_ApplyPage(request, response);
				}
				else{
					showEShare_AnswerPage(request, response);
				}
			}
			break;
		case 5029:
			saveEShareUserList(request, response);
			showEShare_UserList(request, response);
			break;
		case 5030:
			deleteEShareUserListByChild(request, response);
			showEShare_AnswerPage(request, response);
			break;
		case 5031:
			showEShare_TransferredList(request, response);
			break;
		case 5032:
			withdrawEShareThread(request, response);
			showEShare_TransferredList(request, response);
			break;
		case 5033:
			withdrawEShareComment(request, response);
			showEShare_TransferredList(request, response);
			break;
		case 5034:
			copyEShare(request, response);
			showEShare_ApplyPage(request, response);
			break;
		case 5035:
			clearEShareUserList2(request, response);
			showEShare_AnswerPage(request, response);
			break;
		case 5036:
			showESign_ShowApplyCascade(request, response);
			break;
		case 5037:
			setEsignRegisterCascade(request, response);
			showESign_ShowApplyCascade(request, response);
			break;
		case 5038:
			export_EShareSearchList(request, response);
			break;
		//Start Dung 	
		case 5039:
			showEDoc_CategoryListAdmin(request, response);
			break;
		case 5040:
			exportEsignSearchListAdmin(request, response);
			break;	
		case 5041:
			tranEsign_Config(request, response);
			showEDoc_CategoryListAdmin(request, response);
			break;
		case 5042:
			showEsign_RegisterPage(request, response);
			break;
		case 5043:
			saveEsign_Config(request, response);
			showEsign_RegisterPage(request, response);
			break;
		case 5044:
			showESG_StampUserPage(request, response);
			break;
		case 5045:
			saveESG_StampUser(request, response);
			showESG_StampUserPage(request, response);
			break;
		//End Dung
		case 5046:
			showESign_TemplatePage(request, response);
			break;
		case 5047:
			showOD_AdminList(request, response);
			break;
		case 5048:
			showOD_InputDoc(request, response);
			break;
		case 5049:
			saveOD_OfficialDocList_Master(request, response);
			showOD_InputDoc(request, response);
			break;
		case 5050:
			saveOD_OfficialDocList_Detail(request, response);
			showOD_InputDoc(request, response);
			break;
		case 5051:
			delOD_OfficialDocList_Detail(request, response);
			showOD_InputDoc(request, response);
			break;
		case 5052:
			showOD_IR_UserList(request, response);
			break;
		case 5053:
			download_ODFile(request, response);
			break;
		case 5054:
			showESign_TemplatePageAdmin(request, response);
			break;
		case 5055:
			showEsign_TemplateAdminInput(request, response);
			break;
		case 5056:
			saveEsign_TemplateAdminInput(request, response);
			showEsign_TemplateAdminInput(request, response);
			break;
		default:
			break;
		}
	}
	
	public void showJSP(HttpServletRequest request,
			HttpServletResponse response, String servletName) throws
			ServletException, IOException {
		String url = "/" + servletName + ".jsp";
		ServletContext sc = getServletContext();
		RequestDispatcher rd = sc.getRequestDispatcher(url);
		rd.forward(request, response);
	}
	
	public void showEDoc_CategoryList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** DS phong ban ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList<Hashtable<String, String>> listDepartment = new ArrayList<Hashtable<String, String>>();
			
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("dbo.uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
			//Cal store
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listDepartment", listDepartment);
			/*****************************/
			
			/*** DS don ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listForm = new ArrayList<Hashtable<String, String>>();
			
			if( StringUtils.stringToInt(request.getParameter("isSearch")) == 1){
				iPacket = setCategoryList(request, response, "S01");
	
				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					listForm = (ArrayList) oPacket.get("RESULT_SET");
				}
			}
			request.setAttribute("listForm", listForm);
			/*****************************/
			
			//re-show page
			showJSP(request, response, "vnmesign/ESG_CategoryList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	private DataPacket setCategoryList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@sScrDeptCd", "String", request.getParameter("cboMainDept")));
			listParam.add(new ObjectParam("@sScrKeyWord", "String", request.getParameter("edtKeyWord")));
			
			listParam.add(new ObjectParam("@iEsignId", "int", request.getAttribute("iEsignId")==null?request.getParameter("hedtEsignId"):request.getAttribute("iEsignId")));
			
			iPacket.setProcedure("ESG.uspESG_ML_CategoryList_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//post: 5001
	public void showEDoc_RegisterPage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** Bo mon phat hanh begin ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@iCASE", "int", "1"));
			iPacket.setProcedure("WF72.uspVNM_EDP_CM_UserDept_Get");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			ArrayList listApplyDepartment = new ArrayList();
			if (oPacket.size() > 0) {
				listApplyDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listApplyDepartment", listApplyDepartment);
			/*****************************/
			
			/*** Hinh thuc duyet don ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0001 = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOptionList(request, response, "S01", "ESG0001");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOption0001 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0001", listOption0001);
			
			/*** Muc do uu tien ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0004 = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOptionList(request, response, "S01", "ESG0004");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOption0004 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0004", listOption0004);
			/*****************************/
			
			/*** Muc do uu tien ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0005 = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOptionList(request, response, "S01", "ESG0005");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOption0005 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0005", listOption0005);
			/*****************************/
			
			/*** Thong tin loai van ban ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEForm = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setCategoryList(request, response, "S02");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEForm = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEForm", listEForm);
			/*****************************/
			
			/*** Thong tin edoc dang ky ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEDoc = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEDocList(request, response, "S01");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEDoc = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEDoc", listEDoc);
			/*****************************/
			
			/*** Thong tin chi tiet edoc dang ky ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEDocDetail = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEDocList(request, response, "S02");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEDocDetail = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEDocDetail", listEDocDetail);
			/*****************************/
			
			/*** Thong tin file main ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listMainFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setFileList(request, response, "SEL_MN");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listMainFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listMainFile", listMainFile);
			//System.out.println("listMainFile.size(): " + listMainFile.size());
			/*****************************/
			
			/*** Thong tin file dinh kem ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listAttFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setFileList(request, response, "SEL_ATT");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listAttFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listAttFile", listAttFile);
			/*****************************/
			
			/*** Ky luc duyet don ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listApproveHistory = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEDocList(request, response, "S03");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listApproveHistory = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			request.setAttribute("listApproveHistory", listApproveHistory);
			/*****************************/
			
			if(StringUtils.stringToInt(request.getParameter("isResetCascade")) == 1){
				//Reset cascade
				iPacket = new DataPacket();
				oPacket = new DataPacket();
				iPacket = setEDocToBeApproveList(request, response, "B_CAS");
	
				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.deleteDB();
				/* End reset cascade infor */		
			}
			
			//re-show page
			showJSP(request, response, "vnmesign/ESG_ApplyForm");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5003
	public void saveEDoc_Config(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEDocList(request, response, "SAVE_CONF");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			
			request.setAttribute("oPacket", oPacket);
			if(oPacket.getIOut() == 9000){
				request.setAttribute("iEDocId", oPacket.getErrMess());
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public void saveEDoc_Process(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEDocList(request, response, "DOC_PRO");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			request.setAttribute("oPacket", oPacket);
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	

	public void saveDelegate_Process(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEDocList(request, response, "DELEGATE");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			request.setAttribute("oPacket", oPacket);
					
			/*request.setAttribute("iEDocId", "-1");
			request.setAttribute("sStepCd", "");
			request.setAttribute("iEsignId", "-1");
			if(StringUtils.stringToInt(request.getParameter("iIsScascade")) == 1) {
				*//*** Lay EDocId tiep theo ***//*
				iPacket = new DataPacket();
				oPacket = new DataPacket();
				ArrayList<Hashtable<String, String>> listEDoc = new ArrayList<Hashtable<String, String>>();
				
				iPacket = setEDocList(request, response, "S06");

				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					listEDoc = (ArrayList) oPacket.get("RESULT_SET");
					
					if(listEDoc.size()>0){
						Hashtable hashtable = (Hashtable)listEDoc.get(0);
						String iEDocId = (String)hashtable.get("EDocId");
						String sStepCd = (String)hashtable.get("StepCd");
						String iEsignId = (String)hashtable.get("EsignId");
						
						request.setAttribute("iEDocId", iEDocId);
						request.setAttribute("sStepCd", sStepCd);
						request.setAttribute("iEsignId", iEsignId);
					}
				}
				
				*//*****************************//*
			}*/
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5006
	public void showEDoc_ApprovePage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Lay chu ky esign hom nay
			String sEgisnPath = getNewEsignPath(request, response);
			request.setAttribute("sEgisnPath", sEgisnPath);
			
			/*** Thong tin loai van ban ***/
			/*DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEForm = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setCategoryList(request, response, "S02");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEForm = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEForm", listEForm);*/
			/*****************************/
			
			/*** Thong tin edoc dang ky ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEDoc = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEDocList(request, response, "S01");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEDoc = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEDoc", listEDoc);
			/*****************************/
			
			/*** Thong tin file main ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listMainFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setFileList(request, response, "SEL_MN");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listMainFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listMainFile", listMainFile);
			/*****************************/
			
			/*** Thong tin file dinh kem ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listAttFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setFileList(request, response, "SEL_ATT");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listAttFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listAttFile", listAttFile);
			/*****************************/
			
			/*** Thong tin file bo sung them ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listNewAttFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setNewFileList(request, response, "GET_ALL");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listNewAttFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listNewAttFile", listNewAttFile);
			/*****************************/
			
			genSignedFile(request, response, listEDoc, listMainFile, listAttFile, "approve_page");
			
			if(StringUtils.stringToInt(request.getParameter("isResetCascade")) == 1){
				//Reset cascade
				iPacket = new DataPacket();
				oPacket = new DataPacket();
				iPacket = setEDocToBeApproveList(request, response, "B_CAS");
	
				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.deleteDB();
				/* End reset cascade infor */
			}
			
			//re-show page
			showJSP(request, response, "vnmesign/ESG_ApproveForm");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	private DataPacket setEDocList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@iEsignId", "int", request.getParameter("hedtEsignId")));
			listParam.add(new ObjectParam("@iEDocId", "long", request.getAttribute("iEDocId")==null?request.getParameter("hedtEDocId"):request.getAttribute("iEDocId")));
			
			listParam.add(new ObjectParam("@sUserDocCd", "String", request.getParameter("edtUserDocCd")));
			listParam.add(new ObjectParam("@sTitle", "String", request.getAttribute("sTitle")==null?request.getParameter("edtTitle"):request.getAttribute("sTitle")));
			listParam.add(new ObjectParam("@sRequestDate", "String", request.getParameter("edtRequestDate")));
			listParam.add(new ObjectParam("@sApplyDeptCd", "String", request.getParameter("cboApplyDeptCd")));
			listParam.add(new ObjectParam("@sEDocFrameFileName", "String", request.getParameter("hedtEDocFrameFileName")));
			listParam.add(new ObjectParam("@iEDocFrameFileScale", "int", request.getParameter("hedtEDocFrameFileScale")));
			listParam.add(new ObjectParam("@iEDocSignType", "int", request.getParameter("cboESignType")));
			listParam.add(new ObjectParam("@sEDocRemark", "String", request.getParameter("edtEDocRemark")));
			listParam.add(new ObjectParam("@iPriorityType", "int", request.getParameter("cboPriorityType")));
			listParam.add(new ObjectParam("@iSearchRange", "int", request.getParameter("cboSearchRangeType")));
			
			listParam.add(new ObjectParam("@iEDocFromSignPage", "int", StringUtils.stringToInt(request.getParameter("edtEDocFromSignPage"),0) + ""));
			listParam.add(new ObjectParam("@iEDocToSignPage", "int", StringUtils.stringToInt(request.getParameter("edtEDocToSignPage"),0) + ""));
			listParam.add(new ObjectParam("@iEDocOptionalPage", "String", request.getParameter("edtEDocOptionalPage")));
			
			listParam.add(new ObjectParam("@sApproveStepCdList", "String", request.getParameter("hedtApproveStepCdList")));
			listParam.add(new ObjectParam("@sApproveUserCdList", "String", request.getParameter("hedtApproveUserCdList")));
			listParam.add(new ObjectParam("@sPointXList", "String", request.getParameter("hedtPointXList")));
			listParam.add(new ObjectParam("@sPointYList", "String", request.getParameter("hedtPointYList")));
			
			listParam.add(new ObjectParam("@sSysDocCd", "String", request.getAttribute("sSysDocCd")==null?request.getParameter("hedtSysDocCd"):request.getAttribute("sSysDocCd")));
			listParam.add(new ObjectParam("@sCurrentStepCd", "String", request.getParameter("hedtCurStepCd")));
			listParam.add(new ObjectParam("@sActionProcessCd", "String", request.getParameter("cboActionProcessCd")));
			listParam.add(new ObjectParam("@sComment", "String", request.getParameter("txtComment")));
			listParam.add(new ObjectParam("@sBackStepCd", "String", request.getParameter("hedtBackStepCd")));
			listParam.add(new ObjectParam("@iDocStatus", "int", StringUtils.stringToInt(request.getParameter("iDocStatus"),1) + ""));
			
			listParam.add(new ObjectParam("@sDelegateUserCd", "String", request.getParameter("hedtDelegateUserCd")));
			
			listParam.add(new ObjectParam("@sSysDocCasSrc", "String", request.getParameter("edtSourceESignCode")));
			
			iPacket.setProcedure("ESG.uspESG_EDoc_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	private DataPacket setEDocToBeApproveList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));	
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@sSysDocCd", "String", request.getParameter("edtCasSysDocCd")));
			listParam.add(new ObjectParam("@sApplyEmpCode", "String", request.getParameter("edtCasEmpCode")));
			listParam.add(new ObjectParam("@iEDocId", "String", request.getAttribute("iEDocId")==null?request.getParameter("hedtEDocId"):request.getAttribute("iEDocId")));

			iPacket.setProcedure("ESG.uspESG_EDoc_ApproveList_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	private DataPacket setOptionList(HttpServletRequest request,
			HttpServletResponse response, String strAction, String sOptionType){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@sESGOptionType", "String", sOptionType));
			
			iPacket.setProcedure("ESG.uspESG_ML_OptionList_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//post: 5002, get: 1
	public void showEDoc_Sub_ApproverList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			
			/*** DS don ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listUser = new ArrayList<Hashtable<String, String>>();
			
			if( StringUtils.stringToInt(request.getParameter("isSearch")) == 1){
				iPacket = setUserList(request, response, "S01");
	
				//Call BO, get data
				SQLStandardDBCaller comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					listUser = (ArrayList) oPacket.get("RESULT_SET");
				}
			}
			request.setAttribute("listUser", listUser);
			/*****************************/
			
			/*** DS don ***/
			ArrayList<Hashtable<String, String>> listUserGroup = new ArrayList<Hashtable<String, String>>();
			iPacket = setUserList(request, response, "S03");
			
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listUserGroup = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			request.setAttribute("listUserGroup", listUserGroup);
			/*****************************/
			
			//re-show page
			showJSP(request, response, "vnmesign/ESG_Sub_ApproverList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	private DataPacket setUserList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@sScrEmpCd", "String", request.getParameter("edtSrcEmpCode")));
			listParam.add(new ObjectParam("@sScrEmpName", "String", request.getParameter("edtScrEmpName")));
			
			listParam.add(new ObjectParam("@iRequestLevel", "int", request.getParameter("iRequestLevel")));
			
			iPacket.setProcedure("ESG.uspESG_ML_UserList_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	public DataPacket setFileList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@iCase", "int", request.getParameter("iCase")));
			listParam.add(new ObjectParam("@iEDocId", "long", request.getAttribute("iEDocId")==null?request.getParameter("hedtEDocId"):request.getAttribute("iEDocId")));
			listParam.add(new ObjectParam("@iEFileId", "long", request.getAttribute("iEFileId")));
			listParam.add(new ObjectParam("@sFileName", "String", request.getAttribute("sFileName")));
			listParam.add(new ObjectParam("@sFilePath", "String", request.getAttribute("sFilePath")));
			
			listParam.add(new ObjectParam("@iDocStatus", "int", StringUtils.stringToInt(request.getParameter("iDocStatus"),1) + ""));
						
			iPacket.setProcedure("ESG.uspESG_ESG_EFileAttachment_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	public DataPacket setNewFileList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@iEDocId", "long", request.getParameter("hedtEDocId")));
			listParam.add(new ObjectParam("@iEFileId", "int", request.getAttribute("iENewFileId")));
			listParam.add(new ObjectParam("@sFileName", "String", request.getAttribute("sFileName")));
			listParam.add(new ObjectParam("@sFilePath", "String", request.getAttribute("sFilePath")));
			
			listParam.add(new ObjectParam("@iDocStatus", "int", StringUtils.stringToInt(request.getParameter("iDocStatus"),1) + ""));
						
			iPacket.setProcedure("ESG.uspESG_ESG_ENewFileAttachment_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	public DataPacket setTokenFileList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@sFileName", "String", request.getAttribute("sFileName")));
			listParam.add(new ObjectParam("@sCreateDate", "String", request.getParameter("sCreateDate")));
			listParam.add(new ObjectParam("@iFileSize", "int", request.getParameter("iFileSize")));
			
			iPacket.setProcedure("ESG.uspESG_FileToken_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//post: 5004
	public void showEDoc_ToBeApproveList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//re-show page
			showJSP(request, response, "vnmesign/ESG_ApprovePorlet");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get 2
	public void showEDoc_Sub_ApproverHistory(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			
			/*** DS don ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listApproveHistory = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEDocList(request, response, "S03");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listApproveHistory = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			request.setAttribute("listApproveHistory", listApproveHistory);
			/*****************************/
			
			//re-show page
			showJSP(request, response, "vnmesign/ESG_Sub_ApproveHistory");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 3
	public void showEDoc_Sub_ApproverFlow(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			
			/*** DS don ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listApproveFlow = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEDocList(request, response, "S04");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listApproveFlow = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			request.setAttribute("listApproveFlow", listApproveFlow);
			/*****************************/
			
			//re-show page
			showJSP(request, response, "vnmesign/ESG_Sub_ApproveFlow");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public void saveEDoc_Sign(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			
			if(StringUtils.stringToInt(request.getParameter("isGoNext")) == -1){
				iPacket = setEDocList(request, response, "DOC_PRO");
	
				//Call BO, get data
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.saveDB();
				
				request.setAttribute("oPacket", oPacket);
				
				int iOut = oPacket.getIOut();
				int iSendRequestDigitalSign = 0;
				//System.out.println("iOut: " + iOut);
				//Buoc hien tai la buoc cuoi => 
				if(request.getParameter("hedtCurStepCd").equals("99") && iOut == 0){
					//Kiem tra xem buoc sau phai 99* hay khong
					iPacket = new DataPacket();
					oPacket = new DataPacket();
					listParam = new ArrayList<ObjectParam>();
					
					iPacket = setEDocList(request, response, "CHK_DSIGN");
	
					//Call BO, get data
					comBO = new SQLStandardDBCaller();
					comBO.setComDAO(iPacket);
					oPacket = (DataPacket) comBO.getListFromDB();
					
					request.setAttribute("oPacket", oPacket);
					
					iSendRequestDigitalSign = oPacket.getIOut();
					//Chuyen file
					if(iSendRequestDigitalSign == 99){
						//System.out.println("iEDocId: " + request.getAttribute("iEDocId")==null?request.getParameter("hedtEDocId"):request.getAttribute("iEDocId"));
						
						ArrayList<Hashtable<String, String>> listDigitalSignInfo = new ArrayList<Hashtable<String, String>>();
						listDigitalSignInfo = oPacket.getListData();
						if(listDigitalSignInfo.size()>0){
							Hashtable hashtable = listDigitalSignInfo.get(0);
							String sDigitalSignPath = (String)hashtable.get("DigitalSignPath");
							String sEFilePath = (String)hashtable.get("EFilePath");
							String sEFileId = (String)hashtable.get("EFileId");
							String sSysDocCd = (String)hashtable.get("SysDocCd");
							String sTitle = (String)hashtable.get("Title");
							
							if(!sDigitalSignPath.equals("")){
								/*** Thong tin edoc dang ky ***/
								iPacket = new DataPacket();
								oPacket = new DataPacket();
								ArrayList<Hashtable<String, String>> listEDoc = new ArrayList<Hashtable<String, String>>();
								
								iPacket = setEDocList(request, response, "S01");
					
								//Call BO, get data
								comBO = new SQLStandardDBCaller();
								comBO.setComDAO(iPacket);
								oPacket = (DataPacket) comBO.getListFromDB();
								
								if (oPacket.size() > 0) {
									listEDoc = (ArrayList) oPacket.get("RESULT_SET");
								}
								/*****************************/
								
								/*** Thong tin file main ***/
								iPacket = new DataPacket();
								oPacket = new DataPacket();
								ArrayList<Hashtable<String, String>> listMainFile = new ArrayList<Hashtable<String, String>>();
								
								iPacket = setFileList(request, response, "SEL_MN");
					
								//Call BO, get data
								comBO = new SQLStandardDBCaller();
								comBO.setComDAO(iPacket);
								oPacket = (DataPacket) comBO.getListFromDB();
								
								if (oPacket.size() > 0) {
									listMainFile = (ArrayList) oPacket.get("RESULT_SET");
								}
								/*****************************/
								
								/*** Thong tin file dinh kem ***/
								iPacket = new DataPacket();
								oPacket = new DataPacket();
								ArrayList<Hashtable<String, String>> listAttFile = new ArrayList<Hashtable<String, String>>();
								
								iPacket = setFileList(request, response, "SEL_ATT");
					
								//Call BO, get data
								comBO = new SQLStandardDBCaller();
								comBO.setComDAO(iPacket);
								oPacket = (DataPacket) comBO.getListFromDB();
								
								if (oPacket.size() > 0) {
									listAttFile = (ArrayList) oPacket.get("RESULT_SET");
								}
								/*****************************/
								
								genSignedFile(request, response, listEDoc, listMainFile, listAttFile, "detail_page_12000");
								//Copy file sang thu muc ky so quy dinh
								try {
									String sSourcePath = WFConfiguration.GetKey("VNM_PARAM001") + sEFilePath + File.separator + "F" + sEFileId + ".pdf";
						            File srcFile = new File(sSourcePath);
						            /*File destFile = new File(sDigitalSignPath + File.separator + "In" + File.separator + sSysDocCd + "_" + request.getParameter("hedtEDocId") + "_" + sEFileId + "_" + sTitle + ".pdf");
						            FileUtils.copyFile(srcFile, destFile);*/
						         
						            Path originalPath = srcFile.toPath();
						            Path copied = Paths.get(sDigitalSignPath + File.separator + "In" + File.separator + sSysDocCd + "_" + request.getParameter("hedtEDocId") + "_" + sEFileId + "_" + sTitle + ".pdf");
						            Files.copy(originalPath, copied, StandardCopyOption.REPLACE_EXISTING);
						        } catch(Exception ex) {
						        	ex.printStackTrace();
						        }
							}
						}
					}
				}
			}
			//Pass
			else{
				//Reset cascade
				iPacket = new DataPacket();
				oPacket = new DataPacket();
				listParam = new ArrayList<ObjectParam>();
				iPacket = setEDocToBeApproveList(request, response, "B_PASS");

				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.saveDB();
				/* End reset cascade infor */	
			}
			//Neu duyet don tuan tu, lay EDocId tiep theo
			request.setAttribute("iEDocId", "-1");
			request.setAttribute("sStepCd", "");
			request.setAttribute("iEsignId", "-1");
			if(StringUtils.stringToInt(request.getParameter("iIsScascade")) == 1) {
				/*** Lay EDocId tiep theo ***/
				iPacket = new DataPacket();
				oPacket = new DataPacket();
				ArrayList<Hashtable<String, String>> listEDoc = new ArrayList<Hashtable<String, String>>();
				
				//iPacket = setEDocList(request, response, "S06");
				iPacket = setEDocToBeApproveList(request, response, "S02");

				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					listEDoc = (ArrayList) oPacket.get("RESULT_SET");
					
					if(listEDoc.size()>0){
						Hashtable hashtable = (Hashtable)listEDoc.get(0);
						String iEDocId = (String)hashtable.get("EDocId");
						String sStepCd = (String)hashtable.get("StepCd");
						String iEsignId = (String)hashtable.get("EsignId");
						
						request.setAttribute("iEDocId", iEDocId);
						request.setAttribute("sStepCd", sStepCd);
						request.setAttribute("iEsignId", iEsignId);
					}
				}
				
				/*****************************/
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	
	
	public String getNewEsignPath(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		String sNewEsignPath = "";
		try{
			String sToday = new SimpleDateFormat("dd-MMM-yyyy").format(new Date()).toString().toUpperCase();
			String sTodayFolderName = new SimpleDateFormat("yyyyMMdd").format(new Date());
			
			/*** Thong tin loai van ban ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEsignToday = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEsignToday(request, response, "CHK_SGN");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			String sUserName = "";
			if (oPacket.size() > 0) {
				listEsignToday = (ArrayList) oPacket.get("RESULT_SET");
				
				if(listEsignToday.size()>0){
					Hashtable hashtable = (Hashtable)listEsignToday.get(0);
					
					int iHisSignId = StringUtils.stringToInt((String)hashtable.get("HisSignId"));
					sUserName = (String)hashtable.get("UserName");
					
					if(iHisSignId > 0) {
						String sStampText1 = (String)hashtable.get("StampText1");
						String sStampText2 = (String)hashtable.get("StampText2");
						int iStampType = StringUtils.stringToInt((String)hashtable.get("StampType"));
						String sSignFileName = (String)hashtable.get("SignFileName");
						int IsExsistFile = StringUtils.stringToInt((String)hashtable.get("IsExsistFile"));
						
						if(IsExsistFile == 0){
							boolean isSign = false;
							//Cap quan ly hoac nguoi Nhat
							if(iStampType == 1 || iStampType == 2){
								isSign = ESignUtils.createSignLevel01(sStampText1, sStampText2, iStampType, sToday, "temp_folder" + File.separator + "esign" + File.separator + sTodayFolderName, sSignFileName);
							}
							//GL, TC
							else if(iStampType == 3){
								isSign = ESignUtils.createSignLevel03(sStampText1, sStampText2, iStampType, sToday, "temp_folder" + File.separator + "esign" + File.separator + sTodayFolderName, sSignFileName);
								
							}
							
							if(isSign == true){
								sNewEsignPath = WFConfiguration.GetKey("VNM_PARAM003") + File.separator + "temp_folder" + File.separator + "esign" + 
										File.separator + sTodayFolderName + File.separator + sSignFileName;
							}
							
//							String[] sArrUserName = sUserName.split(" ");
//							String sSignName = "", sSignEmpCode = "";
//							if(sArrUserName.length == 2){
//								sSignName = sArrUserName[0].trim();
//								sSignEmpCode = sArrUserName[1].trim();
//							}
//							else{
//								sSignName = sUserName;
//								sSignEmpCode = "";
//							}
//							//Tao chu ky so hom nay
//							boolean isSign = ESignUtils.createSign(sSignName, sSignEmpCode, sToday, "temp_folder" + File.separator + "esign" + File.separator + sTodayFolderName, sSignFileName);
//							if(isSign == true){
//								sNewEsignPath = WFConfiguration.GetKey("VNM_PARAM003") + File.separator + "temp_folder" + File.separator + "esign" + 
//										File.separator + sTodayFolderName + File.separator + sSignFileName;
//							}
						}
						else{
							sNewEsignPath = WFConfiguration.GetKey("VNM_PARAM003") + File.separator + "temp_folder" + File.separator + "esign" + 
									File.separator + sTodayFolderName + File.separator + sSignFileName;
						}
						//System.out.println("sNewEsignPath: " + sNewEsignPath);
					}
				}
			}
			request.setAttribute("sUserName", sUserName);
			/*****************************/
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
		return sNewEsignPath;
	}
	
	public DataPacket setEsignToday(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			iPacket.setProcedure("ESG.uspESG_Sign_ESignHistoryList_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//post: 5008
	public void showEDoc_TransferToNextPage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** DS phong ban ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList<Hashtable<String, String>> listDepartment = new ArrayList<Hashtable<String, String>>();
			
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("dbo.uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
			//Cal store
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listDepartment", listDepartment);
			/*****************************/
			
			/*** DS phan loai don***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listForm = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setCategoryList(request, response, "S03");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listForm = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listForm", listForm);
			/*****************************/
			
			/*** Tinh trang don ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0003 = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOptionList(request, response, "S01", "ESG0003");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOption0003 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0003", listOption0003);
			/*****************************/
			
			/*** DS don da tham gia xu ly ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listTransferredToNext = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEDocSearchList(request, response, "S01");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listTransferredToNext = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listTransferredToNext", listTransferredToNext);
			/*****************************/
			
			//re-show page
			showJSP(request, response, "vnmesign/ESG_TransferredList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public void showEDoc_SearchPage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** DS phong ban ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList<Hashtable<String, String>> listDepartment = new ArrayList<Hashtable<String, String>>();
			
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("dbo.uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
			//Cal store
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listDepartment", listDepartment);
			/*****************************/
			
			/*** DS phan loai don***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listForm = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setCategoryList(request, response, "S03");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listForm = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listForm", listForm);
			/*****************************/
			
			/*** Tinh trang don ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0003 = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOptionList(request, response, "S01", "ESG0003");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOption0003 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0003", listOption0003);
			/*****************************/
			
			/*** DS don tra cuu ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listSearch = new ArrayList<Hashtable<String, String>>();
			if(StringUtils.stringToInt(request.getParameter("iSearch")) == 1){
				iPacket = setEDocSearchList(request, response, "S02");
	
				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					listSearch = (ArrayList) oPacket.get("RESULT_SET");
				}
			}
			request.setAttribute("listSearch", listSearch);
			/*****************************/
			
			//re-show page
			showJSP(request, response, "vnmesign/ESG_SearchList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public DataPacket setEDocSearchList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			/*** For paging ***/
			if(strAction.equals("S01")){
				listParam.add(new ObjectParam("@iOffset", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"), 1)+""));
				listParam.add(new ObjectParam("@iSortColumn", "int", StringUtils.stringToInt(request.getParameter("hedtSortColumn"), 9)+""));
				listParam.add(new ObjectParam("@iSortType", "int", StringUtils.stringToInt(request.getParameter("hedtSort"), 2)+""));
			}
			else{
				listParam.add(new ObjectParam("@iOffset", "int", request.getParameter("edtPageNumber")));
				listParam.add(new ObjectParam("@iSortColumn", "int", request.getParameter("hedtSortColumn")));
				listParam.add(new ObjectParam("@iSortType", "int", request.getParameter("hedtSort")));
			}
			/***************************/
			
			listParam.add(new ObjectParam("@sScrSysDocCd", "String", request.getParameter("edtScrSysDocCode")));
			listParam.add(new ObjectParam("@sScrUserDocCd", "String", request.getParameter("edtScrUserDocCode")));
			listParam.add(new ObjectParam("@iScrEsignId", "int", request.getParameter("cboScrFormCode")));
			listParam.add(new ObjectParam("@iScrProcessStatus", "int", request.getParameter("cboProcessStatus")));
			listParam.add(new ObjectParam("@sScrApplyUser", "String", request.getParameter("edtScrApplyUserName")));
			listParam.add(new ObjectParam("@sScrFromApplyDates", "String", request.getParameter("edtScrApplyFromDate")));
			listParam.add(new ObjectParam("@sScrToApplyDate", "String", request.getParameter("edtScrApplyToDate")));
			listParam.add(new ObjectParam("@ScrProcessUserName", "String", request.getParameter("edtScrProcessUserName")));
			
			listParam.add(new ObjectParam("@sScrApplyDeptCd", "String", request.getParameter("cboScrApplyDept")));
			
			listParam.add(new ObjectParam("@sScrTitle", "String", request.getParameter("edtScrTitle")));
			
			iPacket.setProcedure("ESG.uspESG_EDoc_Scr");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//get: 4, post: 5009
	public void showEDoc_DetailFormPage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** Thong tin loai van ban ***/
			/*DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEForm = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setCategoryList(request, response, "S02");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEForm = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEForm", listEForm);*/
			/*****************************/
			
			/*** Thong tin edoc dang ky ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEDoc = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEDocList(request, response, "S01");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEDoc = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEDoc", listEDoc);
			/*****************************/
			
			/*** Thong tin file main ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listMainFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setFileList(request, response, "SEL_MN");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listMainFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listMainFile", listMainFile);
			/*****************************/
			
			/*** Thong tin file dinh kem ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listAttFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setFileList(request, response, "SEL_ATT");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listAttFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listAttFile", listAttFile);
			/*****************************/
			
			if( StringUtils.stringToInt(request.getParameter("isPreview")) == 1){
				genSignedFile(request, response, listEDoc, listMainFile, listAttFile, "detail_page_preview");
			}
			
			/*** Thong tin file bo sung them ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listNewAttFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setNewFileList(request, response, "GET_ALL");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listNewAttFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listNewAttFile", listNewAttFile);
			/*****************************/
			
			//re-show page
			showJSP(request, response, "vnmesign/ESG_FormDetail");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5009
	public void reloadSignedForm(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** Thong tin phong ban user ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listUser = new ArrayList<Hashtable<String, String>>();
			

			iPacket = setUserList(request, response, "S02");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			String sUserDeptCode = "";
			if (oPacket.size() > 0) {
				listUser = (ArrayList) oPacket.get("RESULT_SET");
				
				if(listUser.size()>0){
					Hashtable hashtable = (Hashtable)listUser.get(0);
					
					sUserDeptCode = (String)hashtable.get("UserDeptCd");
				}
			}
			/*****************************/ 
			
			if(sUserDeptCode.equals("12000")){
				/*** Thong tin edoc dang ky ***/
				iPacket = new DataPacket();
				oPacket = new DataPacket();
				ArrayList<Hashtable<String, String>> listEDoc = new ArrayList<Hashtable<String, String>>();
				
				iPacket = setEDocList(request, response, "S01");
	
				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					listEDoc = (ArrayList) oPacket.get("RESULT_SET");
				}
				/*****************************/
				
				/*** Thong tin file main ***/
				iPacket = new DataPacket();
				oPacket = new DataPacket();
				ArrayList<Hashtable<String, String>> listMainFile = new ArrayList<Hashtable<String, String>>();
				
				iPacket = setFileList(request, response, "SEL_MN");
	
				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					listMainFile = (ArrayList) oPacket.get("RESULT_SET");
				}
				/*****************************/
				
				/*** Thong tin file dinh kem ***/
				iPacket = new DataPacket();
				oPacket = new DataPacket();
				ArrayList<Hashtable<String, String>> listAttFile = new ArrayList<Hashtable<String, String>>();
				
				iPacket = setFileList(request, response, "SEL_ATT");
	
				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					listAttFile = (ArrayList) oPacket.get("RESULT_SET");
				}
				/*****************************/
				
				genSignedFile(request, response, listEDoc, listMainFile, listAttFile, "detail_page_12000");
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public void genSignedFile(HttpServletRequest request,
			HttpServletResponse response, ArrayList<Hashtable<String, String>> listEDoc, 
			ArrayList<Hashtable<String, String>> listMainFile, ArrayList<Hashtable<String, String>> listAttFile, String sPageType
	) throws ServletException, IOException {
		try{
			if(listEDoc.size()>0){
				Hashtable hashtable = (Hashtable)listEDoc.get(0);
				String sActiveStepCd = (String)hashtable.get("ActiveStepCd");
				int iIsGenFile = StringUtils.stringToInt((String)hashtable.get("IsGenFile"), 0);
				int iEDocId = StringUtils.stringToInt((String)hashtable.get("EDocId"), 0);
				String sSysDocCd = (String)hashtable.get("SysDocCd");
				String sUserDocCd = (String)hashtable.get("UserDocCd");
				int iEDocSignType = StringUtils.stringToInt((String)hashtable.get("EDocSignType"), 0);
				String sLastApproveDate = (String)hashtable.get("LastApproveDate");
				int iScaleNo = StringUtils.stringToInt((String)hashtable.get("EDocFrameFileScale"));
				int iSignFromPage = StringUtils.stringToInt((String)hashtable.get("EDocFromSignPage"));
				String sSpecifedPage = (String)hashtable.get("EDocOptionalPage");
				//System.out.println(iSignFromPage);
				int iSignToPage = StringUtils.stringToInt((String)hashtable.get("EDocToSignPage"));
				
				if( ( (sPageType.equals("detail_page_12000") || (sPageType.equals("approve_page") && sActiveStepCd.equals("990"))
															 || (sPageType.equals("approve_page") && sActiveStepCd.equals("99*"))) 
							&&  iIsGenFile == 0 && !sLastApproveDate.equals(""))
					|| (sPageType.equals("approve_page") && sActiveStepCd.equals("01")) 
					|| (sPageType.equals("approve_page") && sActiveStepCd.compareTo("990") <= -1) 
					|| sPageType.equals("detail_page_preview")){
					
					//Thong tin file main
					String sEMainFilePath = "", sEFileName = "";
					int iEMainFileId = 0;
					if(listMainFile.size()>0){
						Hashtable hashtable2 = (Hashtable)listMainFile.get(0);
						
						sEMainFilePath = (String)hashtable2.get("EFilePath"); 
						iEMainFileId = StringUtils.stringToInt((String)hashtable2.get("EFileId"));
						sEFileName = (String)hashtable2.get("EFileName");
					}
					
					//Thong tin ky duyet de gen chu ky
					DataPacket iPacket = new DataPacket();
					DataPacket oPacket = new DataPacket();
					ArrayList<Hashtable<String, String>> listSignDetail = new ArrayList<Hashtable<String, String>>();
					
					if(sPageType.equals("approve_page") && sActiveStepCd.compareTo("990") <= -1 && !sActiveStepCd.equals("01"))
					{
						iPacket = setEDocList(request, response, "S08");
					}
					else{
						iPacket = setEDocList(request, response, "S05");
					}

					//Call BO, get data
					SQLStandardDBCaller comBO = new SQLStandardDBCaller();
					comBO.setComDAO(iPacket);
					oPacket = (DataPacket) comBO.getListFromDB();
					
					if (oPacket.size() > 0) {
						listSignDetail = (ArrayList<Hashtable<String, String>>)oPacket.getListData();
						
						//Moc tam
						if( (sPageType.equals("approve_page") && sActiveStepCd.equals("01")) || sPageType.equals("detail_page_preview")){
							//System.out.println("01 sing");
							boolean iSStamp = ESignUtils.stampEmptyEsign(sEMainFilePath, sEMainFilePath, iEMainFileId, iEDocSignType, iSignFromPage, iSignToPage, sSpecifedPage, iScaleNo, listSignDetail);
						}
						//Moc khong barcode
						else if(sPageType.equals("approve_page") && sActiveStepCd.compareTo("990") <= -1){
							
							boolean iSStamp = ESignUtils.stampUnfinishEsign(sEMainFilePath, sEMainFilePath, iEMainFileId, sEFileName,iEDocId, sSysDocCd, sUserDocCd, iScaleNo, iEDocSignType, iSignFromPage, iSignToPage, sSpecifedPage, listSignDetail);
						}
						//Moc that
						else if(iIsGenFile == 0 && !sLastApproveDate.equals("")){
							iPacket = new DataPacket();
							oPacket = new DataPacket();
							ArrayList<Hashtable<String, String>> listEsignString = new ArrayList<Hashtable<String, String>>();
							
							iPacket = setEDocList(request, response, "S07");

							//Call BO, get data
							comBO = new SQLStandardDBCaller();
							comBO.setComDAO(iPacket);
							oPacket = (DataPacket) comBO.getListFromDB();
							String sEsignString = "";
							String sTitle = "";
							if(oPacket.size()>0){
								listEsignString = (ArrayList<Hashtable<String, String>>)oPacket.getListData();
								if(listEsignString.size()>0){
									Hashtable hashtable2 = (Hashtable)listEsignString.get(0);
									
									sEsignString = (String)hashtable2.get("ListESign");
									sTitle = (String)hashtable2.get("PlainTitle");
								}
							}
							
							//Ky dien tu trong file van ban
							boolean iSStamp = ESignUtils.stampEsign(sEMainFilePath, sEMainFilePath, iEMainFileId, sEFileName,iEDocId, sSysDocCd, sUserDocCd, iScaleNo, iEDocSignType, iSignFromPage, iSignToPage, sSpecifedPage, sTitle,listSignDetail, sEsignString);
						
							if(iSStamp == true){
								//Luu du lieu ky nang
								iPacket = new DataPacket();
								oPacket = new DataPacket();
	
								iPacket = setEDocList(request, response, "MARK_SGN");
	
								//Call BO, get data
								comBO = new SQLStandardDBCaller();
								comBO.setComDAO(iPacket);
								oPacket = (DataPacket) comBO.saveDB();
								
								//Barcode toan bo file dinh kem
								for(int y=0; y<listAttFile.size(); y++){
									Hashtable hashtable3 = (Hashtable)listAttFile.get(y);
									
									String sEAttFilePath = (String)hashtable3.get("EFilePath"); 
									int iEAttFileId = StringUtils.stringToInt((String)hashtable3.get("EFileId"));
									String sEAttFileName = (String)hashtable3.get("EFileName");
									
									ESignUtils.referenceEsign(sEAttFilePath, sEAttFilePath, iEAttFileId, sEAttFileName, iEDocId, sSysDocCd, sUserDocCd, sTitle);
								}
							}
						}
					}
				}
			}
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
	}
	
	//post: 5012
	public void exportEsignSearchList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = setEDocSearchList(request, response, "EXCEL");
			DataPacket oPacket = new DataPacket();
			ArrayList listNewRecords = new ArrayList();
			
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				Hashtable hashtableHeading = new Hashtable();
				Hashtable hashtableEnding = new Hashtable();
				
				listNewRecords = oPacket.getListData();
				
				VNMServlet obj = new VNMServlet();
				obj.exportExcelXS_HaveGroup_New(sReportFullPath,
						"ESG_SearchList.xml",
						listNewRecords, request,
						response, hashtableHeading,
						hashtableEnding);
				
			}
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5013
	public void reuseEDoc_Config(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEDocList(request, response, "CPY");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			
			request.setAttribute("oPacket", oPacket);
			if(oPacket.getIOut() == 9000){
				request.setAttribute("iEDocId", oPacket.getErrMess());
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 5015
	public void showEShare_ApplyPage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** Bo mon phat hanh begin ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@iCASE", "int", "1"));
			iPacket.setProcedure("WF72.uspVNM_EDP_CM_UserDept_Get");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			ArrayList listApplyDepartment = new ArrayList();
			if (oPacket.size() > 0) {
				listApplyDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listApplyDepartment", listApplyDepartment);
			/*****************************/
			
			/*** Muc do uu tien ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0004 = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOptionList(request, response, "S01", "ESG0004");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOption0004 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0004", listOption0004);
			/*****************************/
			
			/*** Muc do uu tien ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0006 = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOptionList(request, response, "S01", "ESG0006");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOption0006 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0006", listOption0006);
			/*****************************/
			
			/*** Pham vi phat hanh ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0010 = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOptionList(request, response, "S01", "ESG0010");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOption0010 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0010", listOption0010);
			/*****************************/
			
			/*** Thong tin EShare ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEShareContent = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareList(request, response, "S01");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEShareContent = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEShareContent", listEShareContent);
			/*****************************/
			
			/*** DS cac kien E-Sign phat hanh gan nhat ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listNewEsign = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareList(request, response, "S03");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listNewEsign = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listNewEsign", listNewEsign);
			/*****************************/
			
			/*** DS file dinh kem EShare ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEShareFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareAttachmentList(request, response, "S04");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEShareFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEShareFile", listEShareFile);
			/*****************************/
			
			/*** DS file dinh kem ESign ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listESignFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareAttachmentList(request, response, "S02");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listESignFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listESignFile", listESignFile);
			/*****************************/
			
			/*** DS nguoi nhan lien lac ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listAssignUser = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareUserList(request, response, "S03");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listAssignUser = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listAssignUser", listAssignUser);
			/*****************************/
				
			//re-show page
			showJSP(request, response, "vnmesign/EIN_ApplyForm");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 5016
	public void showEShare_AnswerPage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Danh dau doc van ban
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareList(request, response, "SREAD");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			/****************************/
			
			/*** Thong tin EShare ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEShareContent = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareList(request, response, "S01");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEShareContent = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEShareContent", listEShareContent);
			/*****************************/
			
			/*** Noi dung phan hoi ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEShareReply = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareList(request, response, "S02");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEShareReply = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEShareReply", listEShareReply);
			/*****************************/
			
			/*** DS file dinh kem EShare ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEShareFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareAttachmentList(request, response, "S01");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEShareFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEShareFile", listEShareFile);
			/*****************************/
			
			/*** DS file dinh kem EShare phan hoi ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEShareFileReply = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareAttachmentList(request, response, "S05");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEShareFileReply = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEShareFileReply", listEShareFileReply);
			/*****************************/
			
			/*** DS file dinh kem ESign ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listESignFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareAttachmentList(request, response, "S02");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listESignFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listESignFile", listESignFile);
			/*****************************/
			
			/*** DS nguoi nhan lien lac bo sung ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listAssignUserMore = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareUserList(request, response, "S04");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listAssignUserMore = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listAssignUserMore", listAssignUserMore);
			/*****************************/
			
			/*** DS tat ca nhung nguoi phan hoi lien lac ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listAllAssignUserDetail = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareUserList(request, response, "S05");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listAllAssignUserDetail = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listAllAssignUserDetail", listAllAssignUserDetail);
			/*****************************/
			//re-show page
			showJSP(request, response, "vnmesign/EIN_AnswerForm");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 5017
	public void showEShare_ToBeConfirmList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//re-show page
			showJSP(request, response, "vnmesign/EIN_InforPorlet");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
		
	//get: 5, post: 5022
	public void showEShare_UserList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** Danh sach phong ban ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList<Hashtable<String, String>> listDepartment = new ArrayList<Hashtable<String, String>>();
			
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("dbo.uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
			//Cal store
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listDepartment", listDepartment);
			/*****************************/
			
			/*** Danh sach nhom CM ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> arrGroupList = new ArrayList<Hashtable<String, String>>();
			
			HRServlet objHRServlet = new HRServlet();
			iPacket = objHRServlet.setDeptInputPacket_2(request, response, "S09");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				arrGroupList = (ArrayList<Hashtable<String,String>>) oPacket.get("RESULT_SET");
			}
			request.setAttribute("GroupList", arrGroupList);
			/*****************************/
			
			/*** Chuc vu ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listPosition = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareUserList(request, response, "S01");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listPosition = (ArrayList<Hashtable<String,String>>) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listPosition", listPosition);
			/*****************************/
			
			/*** DS nhan vien tim duoc ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listSearchUser = new ArrayList<Hashtable<String, String>>();
			
			if( StringUtils.stringToInt(request.getParameter("isSearch")) == 1){
			
				iPacket = setEShareUserList(request, response, "S02");
	
				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					listSearchUser = (ArrayList<Hashtable<String,String>>) oPacket.get("RESULT_SET");
				}
			}
			request.setAttribute("listSearchUser", listSearchUser);
			/*****************************/
			
		
			//re-show page
			showJSP(request, response, "vnmesign/EIN_Sub_ConfirmList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	private DataPacket setEShareList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@iEShareDocId", "long",  request.getAttribute("iEShareDocId")==null?request.getParameter("hedtEShareDocId"):request.getAttribute("iEShareDocId")));
			listParam.add(new ObjectParam("@iESignDocId", "long", request.getParameter("hedtEDocId")));
			listParam.add(new ObjectParam("@sApplyDeptCd", "String", request.getParameter("cboApplyDeptCd")));
			listParam.add(new ObjectParam("@sRequestDate", "String", request.getParameter("edtRequestDate")));
			listParam.add(new ObjectParam("@sEndDate", "String", request.getParameter("edtEndDate")));
			listParam.add(new ObjectParam("@iPriorityType", "int", request.getParameter("cboPriorityType")));
			listParam.add(new ObjectParam("@iSearchRangeType", "int", request.getParameter("cboSearchRangeType")));
			listParam.add(new ObjectParam("@iIsPermitUpdateComment", "int", StringUtils.stringToInt(request.getParameter("chkIsPermitUpdateComment"), 0) + ""));
			listParam.add(new ObjectParam("@iIsPermitAddOtherUser", "int", StringUtils.stringToInt(request.getParameter("chkIsPermitAddOtherUser"), 0) + ""));
			listParam.add(new ObjectParam("@iIsRequestComment", "int", StringUtils.stringToInt(request.getParameter("chkIsRequestComment"), 0) + ""));
			listParam.add(new ObjectParam("@sTitle", "String", request.getParameter("edtTitle")));
			listParam.add(new ObjectParam("@sHTMLContent", "String", request.getParameter("txtHTMLContent")));
			listParam.add(new ObjectParam("@sPlainContent", "String", request.getParameter("hedtPlainContent")));
			listParam.add(new ObjectParam("@iPublishRangeType", "int", request.getParameter("cboPublishRangeType")));
			
			//listParam.add(new ObjectParam("@iEShareAssignId", "long", request.getParameter("hedtEShareAssignId")));
			listParam.add(new ObjectParam("@iEShareAssignId", "long",  request.getAttribute("iEShareAssignId")==null?request.getParameter("hedtEShareAssignId"):request.getAttribute("iEShareAssignId"))); 
			listParam.add(new ObjectParam("@iIsReceiveEmail", "int", StringUtils.stringToInt(request.getParameter("chkIsReceiveEmail"), 0) + ""));
			listParam.add(new ObjectParam("@iIsTracking", "int", StringUtils.stringToInt(request.getParameter("chkIsTracking"), 0) + ""));
			listParam.add(new ObjectParam("@iImportantFlag", "int", StringUtils.stringToInt(request.getParameter("chkImportantFlag"), 0) + ""));
			listParam.add(new ObjectParam("@sComment", "String", request.getParameter("txtComment")));
			
			listParam.add(new ObjectParam("@iCurEShareDocId", "long", request.getParameter("hedtEShareDocId")));
			listParam.add(new ObjectParam("@iCurEShareAssignId", "long", request.getParameter("hedtEShareAssignId")));
			
			listParam.add(new ObjectParam("@sUserEShareDocCode", "String", request.getParameter("edtUserEShareDocCode")));
			
			iPacket.setProcedure("ESG.uspEIN_EShareList_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	public DataPacket setEShareAttachmentList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@iEShareDocId", "long",  request.getAttribute("iEShareDocId")==null?request.getParameter("hedtEShareDocId"):request.getAttribute("iEShareDocId")));
			listParam.add(new ObjectParam("@iEShareFileId", "long", request.getAttribute("iEFileId")==null?request.getParameter("hedtEShareFileId"):request.getAttribute("iEFileId")));
			//listParam.add(new ObjectParam("@iEShareAssignId", "long", request.getParameter("hedtEShareAssignId")));
			listParam.add(new ObjectParam("@iEShareAssignId", "long",  request.getAttribute("iEShareAssignId")==null?request.getParameter("hedtEShareAssignId"):request.getAttribute("iEShareAssignId"))); 
			
			listParam.add(new ObjectParam("@sFileName", "String", request.getAttribute("sFileName")));
			listParam.add(new ObjectParam("@sFilePath", "String", request.getAttribute("sFilePath")));
			
			iPacket.setProcedure("ESG.uspEIN_EIN_EShareAttachment_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	private DataPacket setEShareUserList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@sScrEmpCode", "String", request.getParameter("edtScrEmpCode")));
			listParam.add(new ObjectParam("@sScrEmpName", "String", request.getParameter("edtScrEmpName")));
			listParam.add(new ObjectParam("@sScrDeptCode", "String", request.getParameter("cboScrDeptCd")));
			listParam.add(new ObjectParam("@sScrGroupCode", "String", request.getParameter("cboSrcGroupCode")));
			listParam.add(new ObjectParam("@sScrPositionCode", "String", request.getParameter("cboScrPositionCd")));
			
			listParam.add(new ObjectParam("@iEShareDocId", "long",  request.getAttribute("iEShareDocId")==null?request.getParameter("hedtEShareDocId"):request.getAttribute("iEShareDocId")));
			listParam.add(new ObjectParam("@iEShareAssignId", "long",  request.getAttribute("iEShareAssignId")==null?request.getParameter("hedtEShareAssignId"):request.getAttribute("iEShareAssignId"))); 
			listParam.add(new ObjectParam("@iSourceAssignId", "long",  request.getParameter("hedtSourceAssignId")));
			listParam.add(new ObjectParam("@iChildAssignId", "long",  request.getParameter("hedtChildAssignId")));
			
			listParam.add(new ObjectParam("@sAssignUserCdList", "String", request.getParameter("hedtEmpCodeList")));
			
			iPacket.setProcedure("ESG.uspEIN_EShareAssignUserList_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//post: 5019
	public void shareESignToEShare(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareList(request, response, "CPYES");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
			if(oPacket.getIOut() == 9000){
				request.setAttribute("iEShareDocId", oPacket.getErrMess());
			}
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5021
	public void saveEShareConfig(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareList(request, response, "SAVE01");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
			if(oPacket.getIOut() > 0){
				request.setAttribute("iEShareDocId", oPacket.getErrMess());
			}
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5023
	public void saveEShareUserList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareUserList(request, response, "SAVEU");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5024
	public void deleteEShareUserList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareUserList(request, response, "DELU");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5030
	public void deleteEShareUserListByChild(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareUserList(request, response, "DELU2");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5025
	public void clearEShareUserList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareUserList(request, response, "CLRALL");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post 5026
	public void sendEShare(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareList(request, response, "SENDTH");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
			
			processCascade(request, response);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public void processCascade(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			request.setAttribute("iEShareDocId", "-1");
			request.setAttribute("iEShareAssignId", "-1");
			
			if(StringUtils.stringToInt(request.getParameter("iIsScascade")) == 1) {
				/*** Lay EDocId tiep theo ***/
				DataPacket iPacket = new DataPacket();
				DataPacket oPacket = new DataPacket();
				ArrayList<Hashtable<String, String>> listEDoc = new ArrayList<Hashtable<String, String>>();
				
				iPacket = setEShareList(request, response, "S04");

				//Call BO, get data
				SQLStandardDBCaller comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					listEDoc = (ArrayList) oPacket.get("RESULT_SET");
					
					if(listEDoc.size()>0){
						Hashtable hashtable = (Hashtable)listEDoc.get(0);
						String iEShareDocId = (String)hashtable.get("EShareDocId");
						String iEShareAssignId = (String)hashtable.get("EShareAssignId");
						
						request.setAttribute("iEShareDocId", iEShareDocId);
						request.setAttribute("iEShareAssignId", iEShareAssignId);
					}
				}
				
				/*****************************/
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5027
	public void cancelEShare(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareList(request, response, "CANTH");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
			
			processCascade(request, response);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5028
	public void replyEShare(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareList(request, response, "REPLY");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
			
			processCascade(request, response);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get 6
	public void showEShare_PrintPage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{	
			/*** Thong tin EShare ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEShareContent = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareList(request, response, "S01");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEShareContent = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEShareContent", listEShareContent);
			/*****************************/
			
			/*** Noi dung phan hoi ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEShareReply = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareList(request, response, "S02");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEShareReply = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEShareReply", listEShareReply);
			/*****************************/
			
			/*** DS file dinh kem EShare ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEShareFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareAttachmentList(request, response, "S01");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEShareFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEShareFile", listEShareFile);
			/*****************************/
			
			/*** DS file dinh kem ESign ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listESignFile = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareAttachmentList(request, response, "S02");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listESignFile = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listESignFile", listESignFile);
			/*****************************/
			
			/*** DS tat ca nhung nguoi phan hoi lien lac ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listAllAssignUserDetail = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShareUserList(request, response, "S05");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listAllAssignUserDetail = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listAllAssignUserDetail", listAllAssignUserDetail);
			/*****************************/
			//re-show page
			showJSP(request, response, "vnmesign/EIN_PrintPreview");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5031
	public void showEShare_TransferredList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** DS phong ban ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList<Hashtable<String, String>> listDepartment = new ArrayList<Hashtable<String, String>>();
			
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("dbo.uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
			//Cal store
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listDepartment", listDepartment);
			/*****************************/
			
			/*** Tinh trang don ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0007 = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOptionList(request, response, "S01", "ESG0007");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOption0007 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0007", listOption0007);
			/*****************************/
			
			/*** DS lien lac ban than da xu ly ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listTransferredToNext = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEShare_SearchList(request, response, "S01");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listTransferredToNext = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			request.setAttribute("listTransferredToNext", listTransferredToNext);
			/*****************************/
			
			//re-show page
			showJSP(request, response, "vnmesign/EIN_TransferredList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public DataPacket setEShare_SearchList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			/*** For paging ***/
			if(strAction.equals("S01")){
				listParam.add(new ObjectParam("@iOffset", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"), 1)+""));
				listParam.add(new ObjectParam("@iSortColumn", "int", StringUtils.stringToInt(request.getParameter("hedtSortColumn"), 9)+""));
				listParam.add(new ObjectParam("@iSortType", "int", StringUtils.stringToInt(request.getParameter("hedtSort"), 2)+""));
			}
			else{
				listParam.add(new ObjectParam("@iOffset", "int", request.getParameter("edtPageNumber")));
				listParam.add(new ObjectParam("@iSortColumn", "int", request.getParameter("hedtSortColumn")));
				listParam.add(new ObjectParam("@iSortType", "int", request.getParameter("hedtSort")));
			}
			/***************************/
			
			listParam.add(new ObjectParam("@sScrEShareDocCode", "String", request.getParameter("edtScrEShareDocCode")));
			listParam.add(new ObjectParam("@sScrESignDocCd", "String", request.getParameter("edtScrESignDocCd")));
			listParam.add(new ObjectParam("@sScrApplyDeptCd", "String", request.getParameter("cboScrApplyDeptCd")));
			listParam.add(new ObjectParam("@sScrAppyUserName", "String", request.getParameter("edtScrAppyUserName")));
			listParam.add(new ObjectParam("@sScrFromApplyDate", "String", request.getParameter("edtScrApplyFromDate")));
			listParam.add(new ObjectParam("@sScrToApplyDate", "String", request.getParameter("edtScrApplyToDate")));
			listParam.add(new ObjectParam("@sScrTitle", "String", request.getParameter("edtScrTitle")));
			if(strAction.equals("S01")){
				listParam.add(new ObjectParam("@iScrStatus", "int", StringUtils.stringToInt(request.getParameter("cboScrStatus"),1) + ""));
			}
			else{
				listParam.add(new ObjectParam("@iScrStatus", "int", request.getParameter("cboScrStatus")));
			}
			
			listParam.add(new ObjectParam("@sScrUserEShareDocCode", "String", request.getParameter("edtScrUserEShareDocCode")));
			listParam.add(new ObjectParam("@iScrCommentStatus", "int", request.getParameter("cboScrCommentStatus")));
			
			iPacket.setProcedure("ESG.uspEIN_EShareList_Scr");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//post: 5032
	public void withdrawEShareThread(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareList(request, response, "WTH_TH");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5033
	public void withdrawEShareComment(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareList(request, response, "WTH_CM");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5018
	public void showEShare_SearchList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** DS phong ban ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList<Hashtable<String, String>> listDepartment = new ArrayList<Hashtable<String, String>>();
			
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("dbo.uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
			//Cal store
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listDepartment", listDepartment);
			/*****************************/
			
			/*** Tinh trang don ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0008 = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOptionList(request, response, "S01", "ESG0008");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOption0008 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0008", listOption0008);
			/*****************************/
			
			/*** Tinh trang comment ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0009 = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOptionList(request, response, "S01", "ESG0009");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOption0009 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0009", listOption0009);
			/*****************************/
			
			/*** DS lien lac ban than da xu ly ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEShareSearch = new ArrayList<Hashtable<String, String>>();
			
			if( StringUtils.stringToInt(request.getParameter("iSearch")) == 1){
				iPacket = setEShare_SearchList(request, response, "S02");
	
				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					listEShareSearch = (ArrayList) oPacket.get("RESULT_SET");
				}
			}
			
			request.setAttribute("listEShareSearch", listEShareSearch);
			/*****************************/
			
			//re-show page
			showJSP(request, response, "vnmesign/EIN_SearchList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5034
	public void copyEShare(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareList(request, response, "CPY_TH");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
			
			if(oPacket.getIOut() > 0){
				request.setAttribute("iEShareDocId", oPacket.getErrMess());
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5035
	public void clearEShareUserList2(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setEShareUserList(request, response, "CLRALL2");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5037
	public void setEsignRegisterCascade(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		int iErroCase = 0;

		try{
			String sSourcePath = request.getParameter("edtFilePath");
			
			DataPacket iPacket;
			DataPacket oPacket;
			
			int iMssingUpload = 0;
			
			DateFormat dateFormat = new SimpleDateFormat("yyyy/MM/dd HH:mm:ss");
		
			//get current date time with Date()
			Date date = new Date();
			String strCurrentDateTime = dateFormat.format(date);
			String sLogPath = sSourcePath + File.separator + "00000";
			File file0 = new File(sLogPath);
			if(!file0.exists()) {
				file0.mkdirs(); 
			}
			
			PrintWriter writer = new PrintWriter(sLogPath + File.separator + "FileUploadLog_"
					+ strCurrentDateTime.replaceAll("\\W", "_")+ ".txt", "UTF-8");
			
			File folder = new File(sSourcePath);
			File[] listOfFiles;
			
			int iOKCount = 0,  iFailedCount = 0; 
			
			if(folder.exists() && folder.isDirectory()){
				listOfFiles = folder.listFiles();
				
				writer = new PrintWriter(sLogPath + File.separator + "FileUploadLog_"
						+ strCurrentDateTime.replaceAll("\\W", "_")+ ".txt", "UTF-8");
				writer.println("Thư mục " + sSourcePath + " chứa tổng cộng " + (listOfFiles.length-1) + " file.");
				writer.flush();
				
				String sFileName = "", sFileNameNoExt = "", sDesFileName = "", sExt = "";
				
				if(listOfFiles.length > 21 || listOfFiles.length == 0){
					iErroCase = 10;
				}
				else{
					for(int i = 0; i < listOfFiles.length; i++){
						try{
							sFileName = "";
							sFileNameNoExt = "";
							sDesFileName = ""; 
							sExt = "";
							if (listOfFiles[i].isFile()) {
								sFileName = listOfFiles[i].getName().trim();
								sExt = FilenameUtils.getExtension(sFileName).toLowerCase();
								File fSource = new File(sSourcePath + File.separator + sFileName);
								
								if(!sExt.equals("pdf")){
									writer.println(sFileName + " file không hợp lệ!");
									writer.flush();
									iErroCase = 1;
								}
								else if(sFileName.length() > 54){
									writer.println(sFileName + " tên file không được vượt quá 50 ký tự!");
									writer.flush();
									iErroCase = 1;
								}
								else if(fSource.length() > 5242880){
									writer.println(sFileName + " dung lượng vượt quá 5MB!");
									writer.flush();
									iErroCase = 1;
								}
							}
						}
						catch(Exception exx){
							writer.println(sFileName + " bị lỗi " + exx.getMessage());
							writer.flush();
							iErroCase = 1;
						}
					}
				}
				
				if(iErroCase == 0){
					for(int i = 0; i < listOfFiles.length; i++){
						try{
							sFileName = "";
							sFileNameNoExt = "";
							sDesFileName = ""; 
							sExt = "";
						
							if (listOfFiles[i].isFile()) {
								sFileName = listOfFiles[i].getName().trim();
								sExt = FilenameUtils.getExtension(sFileName).toLowerCase();
								File fSource = new File(sSourcePath + File.separator + sFileName);
								
								//Neu hop le lay len so don, ma don 
								iPacket = new DataPacket();
								oPacket = new DataPacket();
								ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
								
								//Lay tieu de la ten file
								request.setAttribute("sTitle", FilenameUtils.getBaseName(sFileName));
								
								iPacket = setEDocList(request, response, "CPYCAS");

								//Call BO, get data
								SQLStandardDBCaller comBO = new SQLStandardDBCaller();
								comBO.setComDAO(iPacket);
								oPacket = (DataPacket) comBO.saveDB();
								
								if(oPacket.getIOut() == 9000){
									String iEDocId = oPacket.getErrMess();
									request.setAttribute("iEDocId", iEDocId);
									
									//Lay thong tin E-Sign moi tao
									iPacket = new DataPacket();
									oPacket = new DataPacket();
									ArrayList<Hashtable<String, String>> listEDoc = new ArrayList<Hashtable<String, String>>();
									
									iPacket = setEDocList(request, response, "S01");

									//Call BO, get data
									comBO = new SQLStandardDBCaller();
									comBO.setComDAO(iPacket);
									oPacket = (DataPacket) comBO.getListFromDB();
									
									if (oPacket.size() > 0) {
										listEDoc = (ArrayList) oPacket.get("RESULT_SET");
										
										if(listEDoc.size()>0){
											Hashtable hashtable = (Hashtable)listEDoc.get(0);
											
											int isPermitCopyFile = 1;
											//Lay ra loai bieu mau la gi
											//Neu la 23 bao cao muc tieu: khong cho copy file
											if(StringUtils.stringToInt((String)hashtable.get("EsignId")) == 23){
												isPermitCopyFile = 2;
											}
											//Neu la bieu xac nhan cong doan thi TH NG se khong duoc phat hanh 
											else if(StringUtils.stringToInt((String)hashtable.get("EsignId")) == 68){
												//Copy qua thu muc tam
												String sTempPath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "temp_folder" + File.separator + "ESG_" + (String)hashtable.get("EsignId") + ".pdf";
												File fTemp = new File(sTempPath);
						        				if(fTemp.exists()){
						        					fTemp.delete();
						        				}
						        				
						        				//FileUtils.copyFile(listOfFiles[i], fTemp);
						        				Path originalPath = listOfFiles[i].toPath();
						        				Path copied = Paths.get(sTempPath);
						        				Files.copy(originalPath, copied, StandardCopyOption.REPLACE_EXISTING);
						        				
						        				boolean isMarked = ESignUtils.isSpecialMark(sTempPath);						        				
						        				if(isMarked == true){
						        					isPermitCopyFile = 3;
						        				}
											}
											
											if(isPermitCopyFile == 1){
												String sSysDocCd = ((String)hashtable.get("SysDocCd")).replace("-", "");
												request.setAttribute("sSysDocCd", sSysDocCd);
											
												//Copy file
												if(!sSysDocCd.equals("")){
													String strSubFolder = "esign" + File.separator + "data";
												    String sUploadFolder = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + strSubFolder + 
						        						File.separator + request.getParameter("hedtCreateYear") + File.separator + request.getParameter("hedtCreateMonth") + 
						        						File.separator + sSysDocCd;
												    
												    request.setAttribute("sFilePath", File.separator + strSubFolder + 
															File.separator + request.getParameter("hedtCreateYear") + File.separator + request.getParameter("hedtCreateMonth") + 
															File.separator + sSysDocCd);
												    
												    File fUploadFolder = new File(sUploadFolder);
											        if(!fUploadFolder.exists()){
											        	fUploadFolder.mkdirs(); 
											        }
											        
											        request.setAttribute("sFileName", sFileName);
											        
								                    iPacket = new DataPacket();
								        			oPacket = new DataPacket();
								        			
								        			iPacket = setFileList(request, response, "UP_FILE");
	
								        			//Call BO, get data
								        			comBO = new SQLStandardDBCaller();
								        			comBO.setComDAO(iPacket);
								        			oPacket = (DataPacket) comBO.saveDB();
								        			
								        			//Lay ra file
								        			int iFileCode = oPacket.getIOut();
								        				
								        			String sSysfileName = iFileCode + "." + sExt;
								        			String filePath = sUploadFolder + File.separator + sSysfileName;
								                    
								                    if(iFileCode>0){
								                    	/*File fUploadedFile = new File(filePath);
									                    FileUtils.copyFile(listOfFiles[i], fUploadedFile);*/
									                    
									                    Path originalPath = listOfFiles[i].toPath();
									                    Path copied = Paths.get(filePath);
									                    Files.copy(originalPath, copied, StandardCopyOption.REPLACE_EXISTING);
									                    
									                    writer.println(sFileName + " upload thanh cong!");
														writer.flush();
								                    }
												}
											}
											else if(isPermitCopyFile == 2){
												writer.println(sFileName + " upload file khong thanh cong, do bao cao muc tieu khong duoc phat hanh hang loat!");
												writer.flush();
											}
											else if(isPermitCopyFile == 3){
												writer.println(sFileName + " upload file khong thanh cong, thong tin kiem tra bi NG!");
												writer.flush();
											}
										}
									}
									
									
								}
								else{
									
								}
								
								iOKCount++;
								
							}
						}
						catch(Exception exx){
							writer.println(sFileName + " bị lỗi " + exx.getMessage());
							writer.flush();
							iErroCase = 1;
						}
						
					}
				}
				
				if(listOfFiles.length == 0){
					writer.println("Không tìm thấy file trong thư mục được chỉ định!");
					writer.flush();
					iErroCase = 1;
				}
			}
			else{
				writer.println("Thư mục " + sSourcePath + " không hợp lệ");
				writer.flush();
			}
	
			writer.flush();
			writer.close();
		
			request.setAttribute("iErroCase", String.valueOf(iErroCase));
			request.setAttribute("iUploadResult", String.valueOf(iOKCount));
		} catch (Exception ex) {
			request.setAttribute("iErroCase", "1");
			request.setAttribute("sUploadResultMsg", ex.getMessage());
			request.setAttribute("iUploadResult", "-1");
			ex.printStackTrace();
		}
	}
	
	//post: 5036
	public void showESign_ShowApplyCascade(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//re-show page
			showJSP(request, response, "vnmesign/ESG_ApplyFormCascade");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
 //Source cua Dung 	
	//post: 5038
	public void export_EShareSearchList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** DS phong ban ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList<Hashtable<String, String>> listEShareExport = new ArrayList<Hashtable<String, String>>();
			
			
			iPacket = setEShare_SearchList(request, response, "S03");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEShareExport = (ArrayList) oPacket.get("RESULT_SET");
				//System.out.println(listEShareExport.size());
				
				Hashtable hashtableHeading = new Hashtable();
				Hashtable hashtableEnding = new Hashtable();
				
				VNMServlet obj = new VNMServlet();
				obj.exportExcelXS_HaveGroup_New(sReportFullPath,
						"EIN_SearchList.xml",
						listEShareExport, request,
						response, hashtableHeading,
						hashtableEnding);
			}
			/*****************************/
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}

	//post = 5039
	public void showEDoc_CategoryListAdmin(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{		
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();						
		
			/*** Danh sach phong ban ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			ArrayList<Hashtable<String, String>> listDepartment = new ArrayList<Hashtable<String, String>>();
		
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
		
			//Call store, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
		
			if (oPacket.size() > 0) {
				listDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
		
			//DS phong ban
			request.setAttribute("listDepartment", listDepartment);		
			/*****************************/	
		
			/*** DS phan loai don***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listForm = new ArrayList<Hashtable<String, String>>();
			if(StringUtils.stringToInt(request.getParameter("iSearch")) == 1){	
				iPacket = setCategoryListAdmin(request, response, "S01");

				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
		
				if (oPacket.size() > 0) {
					listForm = (ArrayList) oPacket.get("RESULT_SET");
				}
			}
			request.setAttribute("listForm", listForm);
			/*****************************/
		
			//re-show page
			showJSP(request, response, "vnmesign/ESG_CategoryListAdmin");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	//post: 5040
	public void exportEsignSearchListAdmin(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = setCategoryListAdmin(request, response, "EXCEL");
			DataPacket oPacket = new DataPacket();
			ArrayList listNewRecords = new ArrayList();
		
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
		
			if (oPacket.size() > 0) {
				Hashtable hashtableHeading = new Hashtable();
				Hashtable hashtableEnding = new Hashtable();
			
				listNewRecords = oPacket.getListData();
			
				VNMServlet obj = new VNMServlet();
				obj.exportExcelXS_HaveGroup_New(sReportFullPath,
						"ESG_SearchListAdmin.xml",
						listNewRecords, request,
						response, hashtableHeading,
						hashtableEnding);	
			}
		
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}

	//post: 5041 chuyen du lieu tu server test len server chinh
	public void tranEsign_Config(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();	
		
			iPacket = setCategoryListAdmin(request, response, "TRANS");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
		
			request.setAttribute("oPacket", oPacket);
			if(oPacket.getIOut() == 6000){
				request.setAttribute("iEsignId", oPacket.getErrMess());
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}

	private DataPacket setCategoryListAdmin(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
		
			//Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
				
			/*** For paging ***/		
			listParam.add(new ObjectParam("@iOffset", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"), 1)+""));
			listParam.add(new ObjectParam("@iSortColumn", "int", StringUtils.stringToInt(request.getParameter("hedtSortColumn"), 1)+""));
			listParam.add(new ObjectParam("@iSortType", "int", StringUtils.stringToInt(request.getParameter("hedtSort"), 1)+""));
			
			listParam.add(new ObjectParam("@sScrDept", "String", request.getParameter("cboScrDept")));
			listParam.add(new ObjectParam("@sScrKeyWord", "String", request.getParameter("edtScrKeyWord")));
			
			listParam.add(new ObjectParam("@iScrValid", "int", StringUtils.stringToInt(request.getParameter("cboScrValid"), 1)+""));
			listParam.add(new ObjectParam("@sEsignCode", "String", request.getParameter("sEsignCode")));	
			listParam.add(new ObjectParam("@iEsignId", "int", request.getAttribute("iEsignId")==null?request.getParameter("hedtEsignId"):request.getAttribute("iEsignId")));
		
			iPacket.setProcedure("ESG.uspESG_ML_CategoryListAdmin_Src");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
			return iPacket;
	}
	
	//action = 13
	public void getEsignUserListAjax(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();	
			ArrayList listRecord = new ArrayList();
			
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			
			iPacket = setEsignUserListAjax(request, response, request.getParameter("sActionType"));
			//Call BO, get data
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
	        response.setContentType("text/html");
	        response.setHeader("Cache-control", "no-cache, no-store");
	        response.setHeader("Pragma", "no-cache");
	        response.setHeader("Expires", "-1");
	        response.setContentType("application/json;charset=utf-8");
	        
	        PrintWriter out = response.getWriter();
	        	        
			if (oPacket.size() > 0) {
				listRecord = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			JSONArray arrayObj=new JSONArray();
			
			if(listRecord != null){
				Hashtable hashtable;
				for(int i=0; i<listRecord.size(); i++) {
					hashtable = (Hashtable)listRecord.get(i);
					String strName = (String)hashtable.get("OptionName");            
					arrayObj.add(strName);
				}     
			}
		
			out.println(arrayObj.toString());        
			out.close();
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	private DataPacket setEsignUserListAjax(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			//Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@sOptionType", "String", request.getParameter("sOptionType")));
			listParam.add(new ObjectParam("@sParentCd", "String", request.getParameter("sParentCd")));
			listParam.add(new ObjectParam("@sKeyWord", "String", request.getParameter("term")));
					
			iPacket.setProcedure("ESG.uspESG_ML_UserCode_GetAjax");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	//post = 5042
	public void showEsign_RegisterPage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();						
		
			/*** Danh sach phong ban ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
		
			ArrayList<Hashtable<String, String>> listDepartment = new ArrayList<Hashtable<String, String>>();
		
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
		
			//Call store, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
		
			if (oPacket.size() > 0) {
				listDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
		
			//DS phong ban
			request.setAttribute("listDepartment", listDepartment);		
		
			/*** Hinh thuc duyet don ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0001 = new ArrayList<Hashtable<String, String>>();
		
			iPacket = setOptionList(request, response, "S01", "ESG0001");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
		
			if (oPacket.size() > 0) {
				listOption0001 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0001", listOption0001);
			/*****************************/
			/*** Pham vi tra cuu ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0002 = new ArrayList<Hashtable<String, String>>();
		
			iPacket = setOptionList(request, response, "S01", "ESG0005");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
		
			if (oPacket.size() > 0) {
				listOption0002 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0002", listOption0002);
			/*****************************/
		
			/*** Lay thong tin don ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEsign = new ArrayList<Hashtable<String, String>>();
		
			iPacket = setCategoryListAdmin(request, response, "S02");
				//Call BO, get data
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
			
				if (oPacket.size() > 0) {
					listEsign = (ArrayList) oPacket.get("RESULT_SET");
				}
		
			request.setAttribute("listEsign", listEsign);
			/********************************************/
		
			/*** Thong tin loai van ban ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEsignForm = new ArrayList<Hashtable<String, String>>();
		
			iPacket = setEsignList(request, response, "S01");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
		
			if (oPacket.size() > 0) {
				listEsignForm = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEsignForm", listEsignForm);
			/*****************************/
		
			/*** Thong tin chi tiet esign dang ky ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEsignDetail = new ArrayList<Hashtable<String, String>>();
		
			iPacket = setEsignList(request, response, "S02");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
		
			if (oPacket.size() > 0) {
				listEsignDetail = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listEsignDetail", listEsignDetail);
			/*****************************/
			
			/*** Thong user email ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listUserEmail = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEsignList(request, response, "S03");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listUserEmail = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			request.setAttribute("listUserEmail", listUserEmail);
			/*****************************/
			//re-show page
			showJSP(request, response, "vnmesign/ESG_CategoryListInput");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	//post: 5043
	public void saveEsign_Config(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
	
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
		
			iPacket = setEsignList(request, response, "SAVE");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
		
			request.setAttribute("oPacket", oPacket);
					
			if(oPacket.getIOut() == 9000){
				request.setAttribute("iEsignId", oPacket.getErrMess());				
			}
		
		} catch (Exception ex) {
			ex.printStackTrace();
	
		}
	}
	private DataPacket setEsignList(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
		
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
		
			//[ESG_ML_CategoryList]
			listParam.add(new ObjectParam("@iEsignId", "int", request.getAttribute("iEsignId")==null?request.getParameter("hedtEsignId"):request.getAttribute("iEsignId")));									
			
			listParam.add(new ObjectParam("@sEsignCd", "String", request.getParameter("hedtEsignCd")));
			listParam.add(new ObjectParam("@sEsignNameVN", "String", request.getParameter("edtEsignNameVN")));
			listParam.add(new ObjectParam("@sEsignNameEN", "String", request.getParameter("edtEsignNameEN")));
			listParam.add(new ObjectParam("@sMainDeptCd", "String", request.getParameter("cboMainDeptCd")));
		
			listParam.add(new ObjectParam("@iESignType", "int", request.getParameter("cboESignType")));
			listParam.add(new ObjectParam("@iESignFromPage", "int", StringUtils.stringToInt(request.getParameter("edtESignFromPage"),0) + ""));
			listParam.add(new ObjectParam("@iESignToPage", "int", StringUtils.stringToInt(request.getParameter("edtESignToPage"),0) + ""));
			listParam.add(new ObjectParam("@iEsignFrameFileScale", "int", request.getParameter("edtEsignFrameFileScale")));
			listParam.add(new ObjectParam("@iESignSearchRangeType", "int", request.getParameter("cboESignSearchRangeType")));
		
			listParam.add(new ObjectParam("@iIsVNMDigitalSign", "int", StringUtils.stringToInt(request.getParameter("chkIsVNMDigitalSign"),0) + ""));
			listParam.add(new ObjectParam("@sDigitalSignPath", "String", request.getParameter("edtDigitalSignPath")));
			listParam.add(new ObjectParam("@iRequestLevel", "int", request.getParameter("cboRequestLevel")));		
			listParam.add(new ObjectParam("@sStoragePath", "String", request.getParameter("edtStoragePath")));
			listParam.add(new ObjectParam("@sRemarkVN", "String", request.getParameter("edtRemarkVN")));
			listParam.add(new ObjectParam("@sRemarkEN", "String", request.getParameter("edtRemarkEN")));			
			listParam.add(new ObjectParam("@iValid", "int", StringUtils.stringToInt(request.getParameter("chkValid"),0) + ""));
		
			//[ESG_ML_ESignConfig]	
			listParam.add(new ObjectParam("@sUserCdList", "String", request.getParameter("hedtUserCdList")));
			//System.out.println("sUserCdList: " + request.getParameter("hedtUserCdList"));
			listParam.add(new ObjectParam("@sApproveStepCdList", "String", request.getParameter("hedtApproveStepCdList")));
			listParam.add(new ObjectParam("@sApproveUserCdList", "String", request.getParameter("hedtApproveUserCdList")));
			listParam.add(new ObjectParam("@sPointXList", "String", request.getParameter("hedtPointXList")));
			listParam.add(new ObjectParam("@sPointYList", "String", request.getParameter("hedtPointYList")));
			listParam.add(new ObjectParam("@sIsCmtNotList", "String", request.getParameter("hedtIsCmtNotList")));		
		
			iPacket.setProcedure("ESG.uspESG_ML_CategoryListInput_Exc");
			iPacket.setInputParam(listParam);		
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}

	//post = 5044
	public void showESG_StampUserPage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
		
			/*** Kieu con dau ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOption0011 = new ArrayList<Hashtable<String, String>>();
		
			iPacket = setOptionList(request, response, "S01", "ESG0011");
			
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();					
	        
			if (oPacket.size() > 0) {
				listOption0011 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0011", listOption0011);
			/*****************************/
			
			ArrayList<Hashtable<String, String>> listStampUser = new ArrayList<Hashtable<String, String>>();				
				iPacket = setStampUser(request, response, "S01");
		
				//Call BO, get data
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();		
			
				if (oPacket.size() > 0) {
					listStampUser = (ArrayList) oPacket.get("RESULT_SET");
				}			
			request.setAttribute("listStampUser", listStampUser);
		
			/*************************************************************/
						
			ArrayList<Hashtable<String, String>> listOneUser = new ArrayList<Hashtable<String, String>>();
			if(StringUtils.stringToInt(request.getParameter("iSearch")) == 1){	
				iPacket = setStampUser(request, response, "S03");
		
				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
					
				if (oPacket.size() > 0) {
					listOneUser = (ArrayList) oPacket.get("RESULT_SET");
				}
			}
				request.setAttribute("listOneUser", listOneUser);					
			
				showJSP(request, response, "vnmesign/ESG_StampConfigInput");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//Get = 7
	public void chkUserInfo(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecord = new ArrayList();			
			
			iPacket = setStampUser(request, response, "AX1");
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();									
						
	        response.setContentType("text/html");
	        response.setHeader("Cache-control", "no-cache, no-store");
	        response.setHeader("Pragma", "no-cache");
	        response.setHeader("Expires", "-1");

	        response.setHeader("Access-Control-Allow-Origin", "*");
	        response.setHeader("Access-Control-Allow-Methods", "POST");
	        response.setHeader("Access-Control-Allow-Headers", "Content-Type");
	        response.setHeader("Access-Control-Max-Age", "86400");
	        response.setContentType("application/json;charset=utf-8");
	        
	        PrintWriter out = response.getWriter();
	        	        
	        Gson gson = new Gson(); 
	        JsonObject myObj = new JsonObject();
	        
			if (oPacket.size() > 0) {
				listRecord = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			Hashtable hashtable = new Hashtable();
			JsonElement jsonObj;						
			
			if(listRecord != null && listRecord.size() > 0){
				myObj.addProperty("success", true);
				hashtable = (Hashtable) listRecord.get(0);
			}
			else{
				myObj.addProperty("success", false);
			}
			  
			jsonObj = gson.toJsonTree(hashtable);
	        myObj.add("jsnUserInfo", jsonObj);
	        
	        out.println(myObj.toString());
	        out.close();			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5045
	public void saveESG_StampUser(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();		
		
			iPacket = setStampUser(request, response, "SAVE");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
		
			request.setAttribute("oPacket", oPacket);
			if(oPacket.getIOut() != 0){
				request.setAttribute("sUserCd", oPacket.getErrMess());
			}
		
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}

	private DataPacket setStampUser(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
		
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));				
		
			/*** For paging ***/
			listParam.add(new ObjectParam("@iOffset", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"), 1)+""));
			listParam.add(new ObjectParam("@iSortColumn", "int", StringUtils.stringToInt(request.getParameter("hedtSortColumn"), 1)+""));
			listParam.add(new ObjectParam("@iSortType", "int", StringUtils.stringToInt(request.getParameter("hedtSort"), 1)+""));
			/***************************/
			listParam.add(new ObjectParam("@sSrUserCd", "String", request.getParameter("edtSrUserCd")));			
			listParam.add(new ObjectParam("@iSrValid", "int", StringUtils.stringToInt(request.getParameter("cboSrValid"), 1)+""));
			listParam.add(new ObjectParam("@@sKeyWords1", "String", request.getParameter("sKeyWords1")));
		
			listParam.add(new ObjectParam("@iUserId", "int", StringUtils.stringToInt(request.getParameter("hedtUserId"),0) + ""));
			listParam.add(new ObjectParam("@sUserCd", "String", request.getParameter("edtUserCd")));	
			//System.out.println("sUserCd:" + request.getParameter("edtUserCd"));

			listParam.add(new ObjectParam("@sStampName", "String", request.getParameter("edtStampName")));
			listParam.add(new ObjectParam("@sStampText", "String", request.getParameter("edtStampText")));
			listParam.add(new ObjectParam("@iStampType", "int", request.getParameter("cboStampType")));		
			listParam.add(new ObjectParam("@sPostCd", "String", request.getParameter("edtPostCd")));
			listParam.add(new ObjectParam("@sNote", "String", request.getParameter("edtNote")));
			listParam.add(new ObjectParam("@iValid", "int", StringUtils.stringToInt(request.getParameter("chkValid"),0) + ""));
		
			//Store name
			iPacket.setProcedure("ESG.uspESG_ML_StampUser_Exc");
			iPacket.setInputParam(listParam);
		
		} catch (Exception ex) {
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//get 8, post: 5046
	public void showESign_TemplatePage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{		
			/*** DS template ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listEDoc = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEsignTemplate(request, response, "S01");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listEDoc = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listTemplate", listEDoc);
			
			/*** Chi tiet 1 template ***/
			ArrayList<Hashtable<String, String>> listOneTemplate = new ArrayList<Hashtable<String, String>>();
			if(StringUtils.stringToInt(request.getParameter("iTemplateId")) != -1){
				iPacket = new DataPacket();
				oPacket = new DataPacket();
				
				iPacket = setEsignTemplate(request, response, "S03");
	
				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
			
				if (oPacket.size() > 0) {
					listOneTemplate = (ArrayList) oPacket.get("RESULT_SET");
				}
			}
			request.setAttribute("listOneTemplate", listOneTemplate);
			/*****************************/
			
			//re-show page
			showJSP(request, response, "vnmesign/ESG_Sub_TemplateList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	private DataPacket setEsignTemplate(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@iEsignId", "int",  request.getParameter("iEsignId")));
			listParam.add(new ObjectParam("@iTemplateId", "int",  request.getParameter("iTemplateId")));
			
			iPacket.setProcedure("ESG.uspESG_ML_EsignTemplate_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//post: 5054
	public void showESign_TemplatePageAdmin(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{		
			/*** DS template ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> arrEsignList = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setEsignTemplateAdmin(request, response, "S01");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				arrEsignList = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("EsignList", arrEsignList);						
			
			ArrayList<Hashtable<String, String>> arrEsignTemplateList = new ArrayList<Hashtable<String, String>>();			
				iPacket = setEsignTemplateAdmin(request, response, "S02");

				//Call BO, get data
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
			
				if (oPacket.size() > 0) {
					arrEsignTemplateList = (ArrayList) oPacket.get("RESULT_SET");
				}
			
			request.setAttribute("EsignTemplateList", arrEsignTemplateList);						
			
			//re-show page
			showJSP(request, response, "vnmesign/ESG_TemplateListAdmin");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	private DataPacket setEsignTemplateAdmin(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@iEsignId", "int", request.getParameter("hedtEsignId")));			
			listParam.add(new ObjectParam("@iTemplateId", "int", request.getParameter("iTemplateId")));
			
			iPacket.setProcedure("ESG.uspESG_ML_EsignTemplateAdmin_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//post = 5055
	public void showEsign_TemplateAdminInput(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();						
				
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
				
			//Call store, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO = new SQLStandardDBCaller();											
		
			/*** Thong tin loai van ban ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listTemplateForm = new ArrayList<Hashtable<String, String>>();
		
			iPacket = setEsignTemplateInput(request, response, "S01");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
		
			if (oPacket.size() > 0) {
				listTemplateForm = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listTemplateForm", listTemplateForm);
			/*****************************/
		
			/*** Thong tin chi tiet esign dang ky ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listTemplateDetail = new ArrayList<Hashtable<String, String>>();
			
				iPacket = setEsignTemplateInput(request, response, "S02");

				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
		
				if (oPacket.size() > 0) {
					listTemplateDetail = (ArrayList) oPacket.get("RESULT_SET");
				}
			
			request.setAttribute("listTemplateDetail", listTemplateDetail);
			/*****************************/
			
			//re-show page
			showJSP(request, response, "vnmesign/ESG_TemplateInputAdmin");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	//post: 5043
	public void saveEsign_TemplateAdminInput(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
	
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
		
			iPacket = setEsignTemplateInput(request, response, "SAVE");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
		
			request.setAttribute("oPacket", oPacket);
					
			if(oPacket.getIOut() == 9000){
				request.setAttribute("iTemplateId", oPacket.getErrMess());				
			}
		
		} catch (Exception ex) {
			ex.printStackTrace();
	
		}
	}
	
	private DataPacket setEsignTemplateInput(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
		
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));		
							
			listParam.add(new ObjectParam("@iEsignId", "int", request.getParameter("hedtEsignId")));
			listParam.add(new ObjectParam("@iTemplateId", "int", request.getAttribute("iTemplateId")==null?request.getParameter("hedtTemplateId"):request.getAttribute("iTemplateId")));					
			//System.out.println("iTemplateId: " + request.getParameter("iTemplateId"));
			//System.out.println("hedtTemplateId: " + request.getParameter("hedtTemplateId"));
			
			listParam.add(new ObjectParam("@sTemplateName", "String", request.getParameter("edtTemplateName")));			
			listParam.add(new ObjectParam("@iValid", "int", StringUtils.stringToInt(request.getParameter("chkValid"),0) + ""));		
			
			listParam.add(new ObjectParam("@sApproveStepCdList", "String", request.getParameter("hedtApproveStepCdList")));
			listParam.add(new ObjectParam("@sApproveUserCdList", "String", request.getParameter("hedtApproveUserCdList")));
			listParam.add(new ObjectParam("@sPointXList", "String", request.getParameter("hedtPointXList")));
			listParam.add(new ObjectParam("@sPointYList", "String", request.getParameter("hedtPointYList")));
			listParam.add(new ObjectParam("@sIsCmtNotList", "String", request.getParameter("hedtIsCmtNotList")));		
		
			iPacket.setProcedure("ESG.uspESG_ML_EsignTemplateInput_Exc");
			iPacket.setInputParam(listParam);		
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}

	//post: 5047
	public void showOD_AdminList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** DS nhom benh ly can theo doi ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			
			iPacket = setOptionList(request, response, "S01", "ESG0014");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			ArrayList<Hashtable<String, String>> listOption0014 = new ArrayList<Hashtable<String, String>>();
			if (oPacket.size() > 0) {
				listOption0014 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0014", listOption0014);
			/*****************************/
			
			/*** Danh sach phong ban ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			ArrayList<Hashtable<String, String>> arrDeptList = new ArrayList<Hashtable<String, String>>();
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			ArrayList listDepartment = new ArrayList();
			if (oPacket.size() > 0) {
				listDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listDepartment", listDepartment);
			/*****************************/
			
			//DS van ban
			ArrayList<Hashtable<String, String>> arrED_AdminList = new ArrayList<Hashtable<String, String>>();
			if(StringUtils.stringToInt(request.getParameter("iSearch")) == 1){
				/*** Danh sach van ban ***/
				iPacket = new DataPacket();
				oPacket = new DataPacket();
				
				iPacket = setOD_OfficialDocList_Search(request, response, "S01");

				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					arrED_AdminList = (ArrayList<Hashtable<String,String>>) oPacket.get("RESULT_SET");
				}
				/*****************************/	
			}
			request.setAttribute("arrED_AdminList", arrED_AdminList);
			
			showJSP(request, response, "vnmesign/EDOC_Admin_SearchList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	private DataPacket setOD_OfficialDocList_Search(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			/*** For paging ***/
			listParam.add(new ObjectParam("@iOffset", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"), 1)+""));
			listParam.add(new ObjectParam("@iSortColumn", "int", StringUtils.stringToInt(request.getParameter("hedtSortColumn"), 2)+""));
			listParam.add(new ObjectParam("@iSortType", "int", StringUtils.stringToInt(request.getParameter("hedtSort"), 1)+""));
			/***************************/
			
			listParam.add(new ObjectParam("@sPICDeptCd", "String", request.getParameter("cboScrPICDeptCd")));
			listParam.add(new ObjectParam("@sKeywords", "String", request.getParameter("edtScrKeywords")));
			listParam.add(new ObjectParam("@sOfficialDocCode", "String", request.getParameter("edtScrOfficialDocCode")));
			listParam.add(new ObjectParam("@sOfficialDocUserCode", "String", request.getParameter("edtScrOfficialDocUserCode")));
			listParam.add(new ObjectParam("@iOfficialDocType", "int", request.getParameter("cboScrOfficialDocType")));
			listParam.add(new ObjectParam("@iStatus", "int", request.getParameter("cboScrStatus")));
			
			iPacket.setProcedure("ESG.uspEDC_OfficialDocList_Scr");
			iPacket.setInputParam(listParam);
			
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//post: 5048
	public void showOD_InputDoc(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** DS phan loai ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			
			iPacket = setOptionList(request, response, "S01", "ESG0014");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			ArrayList<Hashtable<String, String>> listOption0014 = new ArrayList<Hashtable<String, String>>();
			if (oPacket.size() > 0) {
				listOption0014 = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOption0014", listOption0014);
			/*****************************/
			
			/*** Danh sach phong ban ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			ArrayList<Hashtable<String, String>> arrDeptList = new ArrayList<Hashtable<String, String>>();
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@iCASE", "int", "1"));
			iPacket.setProcedure("WF72.uspVNM_EDP_CM_UserDept_Get");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			ArrayList listApplyDepartment = new ArrayList();
			if (oPacket.size() > 0) {
				listApplyDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listDepartment", listApplyDepartment);
			/*****************************/
			
			/*** Lay thong tin 1 van ban ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listMasterDoc = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "S01");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listMasterDoc = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listMasterDoc", listMasterDoc);
			/*****************************/
			
			/*** Lay thong tin 1 version ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listVersionMasterDoc = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "S02");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listVersionMasterDoc = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listVersionMasterDoc", listVersionMasterDoc);
			/*****************************/
			
			/*** Lay thong tin danh sach cac version ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listAllVersionMasterDoc = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "S03");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listAllVersionMasterDoc = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listAllVersionMasterDoc", listAllVersionMasterDoc);
			/*****************************/
			
			/*** Lay danh sach phan quyen noi bo ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listInterAccessRoles = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "S04");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listInterAccessRoles = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listInterAccessRoles", listInterAccessRoles);
			/*****************************/
			
			/*** Lay danh sach phan quyen ben ngoai ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOuterAccessRoles = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "S05");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOuterAccessRoles = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOuterAccessRoles", listOuterAccessRoles);
			/*****************************/
			
			/*** Lay danh sach E-sign dang cho phat hanh ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listAvailableESignDoc = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "S06");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listAvailableESignDoc = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listAvailableESignDoc", listAvailableESignDoc);
			/*****************************/
			
			/*** Lay danh sach E-sign dang cho phat hanh ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listPermitUser = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "S07");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listPermitUser = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listPermitUser", listPermitUser);
			/*****************************/
			
			showJSP(request, response, "vnmesign/EDOC_Admin_AddNew");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	private DataPacket setOD_OfficialDocList_Exc(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			///Set input params
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			
			listParam.add(new ObjectParam("@iOfficialDocId", "int", request.getAttribute("iOfficialDocId")==null?request.getParameter("hedtOfficialDocId"):request.getAttribute("iOfficialDocId")));
			listParam.add(new ObjectParam("@iRevisionId", "int", request.getAttribute("iRevisionId")==null?request.getParameter("hedtRevisionId"):request.getAttribute("iRevisionId")));
			
			listParam.add(new ObjectParam("@sOfficialDocUserCode", "String", request.getParameter("edtOfficialDocUserCode")));
			listParam.add(new ObjectParam("@iOfficialDocType", "int", request.getParameter("cboOfficialDocType")));
			listParam.add(new ObjectParam("@sPICDeptCd", "String", request.getParameter("cboPICDeptCd")));
			listParam.add(new ObjectParam("@sOfficialDocNameVN", "String", request.getParameter("edtOfficialDocNameVN")));
			listParam.add(new ObjectParam("@sOfficialDocNameEN", "String", request.getParameter("edtOfficialDocNameEN")));
			listParam.add(new ObjectParam("@sOfficialDocNameJP", "String", request.getParameter("edtOfficialDocNameJP")));
			listParam.add(new ObjectParam("@sShortDescription", "String", request.getParameter("edtShortDescription")));
			listParam.add(new ObjectParam("@iValid", "int", StringUtils.stringToInt(request.getParameter(""),1) + ""));
			
			listParam.add(new ObjectParam("@sPermitGroupList", "String", request.getParameter("hedtPermitGroupList")));
			listParam.add(new ObjectParam("@sPermitAccessList", "String", request.getParameter("hedtPermitAccessList")));
			listParam.add(new ObjectParam("@sPermitPrintList", "String", request.getParameter("hedtPermitPrintList")));
			
			listParam.add(new ObjectParam("@sPermitUserList", "String", request.getParameter("hedtPermitUserList")));
			listParam.add(new ObjectParam("@sPermitUserAccessList", "String", request.getParameter("hedtPermitUserAccessList")));
			listParam.add(new ObjectParam("@sPermitUserPrintList", "String", request.getParameter("hedtPermitUserPrintList")));
			
			listParam.add(new ObjectParam("@sRevisionCd", "String", request.getParameter("edtRevisionCd")));
			listParam.add(new ObjectParam("@iESignDocId", "long", request.getParameter("cboESignDocId")));
			listParam.add(new ObjectParam("@sRemark", "String", request.getParameter("txtRemark")));
			listParam.add(new ObjectParam("@sIssueDate", "String", request.getParameter("edtIssueDate")));
			listParam.add(new ObjectParam("@sCancelDate", "String", request.getParameter("edtCancelDate")));
			
			iPacket.setProcedure("ESG.uspEDC_OfficialDocList_Exc");
			iPacket.setInputParam(listParam);
			
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//post: 5049
	public void saveOD_OfficialDocList_Master(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "SAVE_M");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
			
			String sMsg = oPacket.getErrMess();
			request.setAttribute("iOfficialDocId", sMsg);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public void saveOD_OfficialDocList_Detail(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "SAVE_D");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
			
			String sMsg = oPacket.getErrMess();
			request.setAttribute("iRevisionId", sMsg);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5051
	public void delOD_OfficialDocList_Detail(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Luu du lieu ky nang
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "DEL_VER");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
					
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5052
	public void showOD_IR_UserList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** Danh sach phong ban ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			ArrayList<Hashtable<String, String>> arrDeptList = new ArrayList<Hashtable<String, String>>();
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			ArrayList listDepartment = new ArrayList();
			if (oPacket.size() > 0) {
				listDepartment = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listDepartment", listDepartment);
			/*****************************/
			
			//DS van ban
			ArrayList<Hashtable<String, String>> arrED_UserList = new ArrayList<Hashtable<String, String>>();
			if(StringUtils.stringToInt(request.getParameter("iSearch")) == 1){
				/*** Danh sach van ban ***/
				iPacket = new DataPacket();
				oPacket = new DataPacket();
				
				iPacket = setOD_OfficialDocList_Search(request, response, "S02");

				//Call BO, get data
				comBO = new SQLStandardDBCaller();
				comBO.setComDAO(iPacket);
				oPacket = (DataPacket) comBO.getListFromDB();
				
				if (oPacket.size() > 0) {
					arrED_UserList = (ArrayList<Hashtable<String,String>>) oPacket.get("RESULT_SET");
				}
				/*****************************/	
			}
			request.setAttribute("arrED_UserList", arrED_UserList);
			
			showJSP(request, response, "vnmesign/EDOC_User_SearchList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5053, get: 10
	public void download_ODFile(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** Lay thong tin 1 van ban ***/
			String sCurrentFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + 
														request.getParameter("hedtFilePath") + File.separator + 
														request.getParameter("hedtSourceFileName");
			
			String newFileName = AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString() + "_" + request.getParameter("hedtSourceFileName"); 
			
			String sTempFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "temp_folder";
			String sNewFileName = sTempFilePath + File.separator + request.getParameter("hedtSourceFileName");
			String sChangeFileName = sTempFilePath + File.separator + newFileName;
			
			File fSourceFile = new File(sCurrentFilePath);
			//File fDestDir = new File(sTempFilePath);
			File fNewFile = new File(sNewFileName);
			File fChangeFile = new File(sChangeFileName);
			
			if(fNewFile.exists()){
				fNewFile.delete();
			}
			
			//FileUtils.copyFileToDirectory(fSourceFile, fDestDir);
			Path originalPath = fSourceFile.toPath();
			Path copied = Paths.get(sTempFilePath + File.separator + request.getParameter("hedtSourceFileName"));
			Files.copy(originalPath, copied, StandardCopyOption.REPLACE_EXISTING);
			
			fNewFile.renameTo(fChangeFile);
			
			//Copy file qua thu muc tam, sau do show file
			String sFilePath = WFConfiguration.GetKey("VNM_PARAM003") + File.separator 
			+ "temp_folder" + File.separator + newFileName;
			
			request.setAttribute("sFilePath", sFilePath);
			
			showJSP(request, response, "vnmesign/EDOC_User_FileOpener");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 9
	public void showOD_File(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** Lay thong tin 1 van ban ***/
			String sCurrentFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + 
														request.getParameter("hedtFilePath") + File.separator + 
														request.getParameter("hedtSourceFileName");
			
			String newFileName = AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString() + "_" + request.getParameter("hedtSourceFileName"); 
			
			String sTempFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "temp_folder";
			String sNewFileName = sTempFilePath + File.separator + request.getParameter("hedtSourceFileName");
			String sChangeFileName = sTempFilePath + File.separator + newFileName;
			
			File fSourceFile = new File(sCurrentFilePath);
			//File fDestDir = new File(sTempFilePath);
			File fNewFile = new File(sNewFileName);
			File fChangeFile = new File(sChangeFileName);
			
			if(fNewFile.exists()){
				fNewFile.delete();
			}
			
			//FileUtils.copyFileToDirectory(fSourceFile, fDestDir);
			Path originalPath = fSourceFile.toPath();
			Path copied = Paths.get(sTempFilePath + File.separator + request.getParameter("hedtSourceFileName"));
			Files.copy(originalPath, copied, StandardCopyOption.REPLACE_EXISTING);
			
			fNewFile.renameTo(fChangeFile);
			
			//Copy file qua thu muc tam, sau do show file
			String sFilePath = WFConfiguration.GetKey("VNM_PARAM003") + File.separator 
			+ "temp_folder" + File.separator + newFileName;
			
        	response.sendRedirect("/imart/vnmjs/pdfjs/web/viewer.jsp?file=" + URLEncoder.encode(sFilePath,"UTF-8") + "&strEU=" 
					+ "&sFileValue=" + "&iFileId=" /*+ "#zoom=page-fit"*/);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 11
	public void showOD_PermissionPage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** DS phan loai ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			
			/*** Lay danh sach phan quyen noi bo ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listInterAccessRoles = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "S04");

			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listInterAccessRoles = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listInterAccessRoles", listInterAccessRoles);
			/*****************************/
			
			/*** Lay danh sach phan quyen ben ngoai ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listOuterAccessRoles = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "S05");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listOuterAccessRoles = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listOuterAccessRoles", listOuterAccessRoles);
			/*****************************/
				
			/*** Lay danh sach E-sign dang cho phat hanh ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listPermitUser = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "S07");

			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listPermitUser = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listPermitUser", listPermitUser);
			/*****************************/
			
			showJSP(request, response, "vnmesign/EDOC_User_PermissionList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 12
	public void showOD_RevisePage(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			/*** DS phan loai ***/
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			
			/*** Lay thong tin danh sach cac version ***/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			ArrayList<Hashtable<String, String>> listAllVersionMasterDoc = new ArrayList<Hashtable<String, String>>();
			
			iPacket = setOD_OfficialDocList_Exc(request, response, "S03");
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listAllVersionMasterDoc = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listAllVersionMasterDoc", listAllVersionMasterDoc);
			/*****************************/
			
			showJSP(request, response, "vnmesign/EDOC_User_ReviseList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
}
