package vnm.imart.wf.addon.edp.controller;

import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.io.OutputStreamWriter;
import java.io.PrintWriter;
import java.io.File;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Hashtable;
import java.util.Map;

import javax.naming.NamingException;
import javax.servlet.RequestDispatcher;
import javax.servlet.ServletContext;
import javax.servlet.ServletException;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

import org.apache.poi.hssf.usermodel.HSSFCell;
import org.apache.poi.hssf.usermodel.HSSFRichTextString;
import org.apache.poi.hssf.usermodel.HSSFRow;
import org.apache.poi.hssf.usermodel.HSSFSheet;
import org.apache.poi.hssf.usermodel.HSSFWorkbook;
import org.apache.poi.poifs.filesystem.POIFSFileSystem;
import org.apache.poi.ss.usermodel.Cell;
import org.apache.poi.ss.usermodel.Row;
import org.apache.poi.ss.usermodel.Sheet;
import org.apache.poi.ss.usermodel.Workbook;
import org.apache.poi.xssf.usermodel.XSSFWorkbook;

import org.apache.commons.io.FileUtils;

import jp.co.intra_mart.foundation.database.DatabaseManager;
import jp.co.intra_mart.foundation.security.AccessSecurityManager;
import jp.co.intra_mart.foundation.security.exception.AccessSecurityException;
import jp.co.intra_mart.foundation.security.exception.NotExistException;
import jp.co.intra_mart.framework.system.exception.SystemException;

//import net.sf.json.JSONArray;
import net.sf.json.JSONArray;

import vn.com.nttdata.imart.wf.addon.WFConfiguration;
import vnm.imart.wf.addon.edp.com.DataPacket;
import vnm.imart.wf.addon.edp.com.ObjectParam;
import vnm.imart.wf.addon.edp.com.PoiUtils;
import vnm.imart.wf.addon.edp.com.PoiUtilsXS;
import vnm.imart.wf.addon.edp.com.StringUtils;
import vnm.imart.wf.addon.edp.dao.SQLStandardDBCaller;

import com.itextpdf.text.pdf.PdfReader;
import com.itextpdf.text.pdf.PdfStamper;
import com.itextpdf.text.pdf.PdfWriter;
import com.itextpdf.text.pdf.BaseFont;
import com.itextpdf.text.pdf.PdfContentByte;
import com.itextpdf.text.pdf.BarcodeQRCode;
import com.itextpdf.text.Image;

//import com.google.gson.Gson;
//import com.google.gson.JsonElement;
//import com.google.gson.JsonObject;
import com.google.gson.Gson;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.zxing.BarcodeFormat;
import com.google.zxing.EncodeHintType;
import com.google.zxing.MultiFormatWriter;
import com.google.zxing.client.j2se.MatrixToImageWriter;
import com.google.zxing.common.BitMatrix;
import com.google.zxing.qrcode.decoder.ErrorCorrectionLevel;
import java.nio.charset.Charset;

public class EDPServlet extends VNMServlet{
	/**
	 * 
	 */
	private static final long serialVersionUID = 1L;
	/***
	 * Tuyen: Servlet dung cho phong Nhan su
	 */
	

	public String sReportFullPath = sReportPath + "edp";	
	
	//Initialize global variables
	public void init() throws ServletException {}
		
	public void destroy() {}
	
	public EDPServlet() {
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
		if(request.isRequestedSessionIdValid()){
			super.doGet(request, response);
			executeDoGet(request, response);
		}
	}

	//Process the HTTP Post request
	public void doPost(HttpServletRequest request, HttpServletResponse response) throws
	ServletException, IOException {
		if(request.isRequestedSessionIdValid()){
			super.doPost(request, response);
			executeDoPost(request, response);
		}
	}

	private void executeDoGet(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException 
			{
		int iAction = StringUtils.stringToInt(request.getParameter("action"));
		switch (iAction) 
		{
		case 1:
			showEDPHistory(request, response);
			break;
		case 2:
			showAccPayment(request, response);
			break;
		case 3:
			showAccRating(request, response);
			break;
		case 4:
			getGAItemByAjax(request, response);
			break;
		case 5:
			showEDPList(request, response);
			break;
		case 6:
			showArchivePetition(request, response);
			break;
		case 7:
			getAjaxEmail(request, response);
			break;
		case 8:
			showStandartItemList(request, response);
			break;
		//vdm
		//Xem truoc ky dien tu
		case 9:
			vdm_showESignPreview(request, response);
			break;
		//Lay van ban ky duyet theo phong ban
		case 10:
			vdm_getDocumentForDept(request, response);
			break;
		//Lay luu cai dat
		case 11:
			vdm_getSaveSettings(request, response);
			break;
		//Van ban chi tiet
		case 12:
			vdm_showESignDetail(request, response);
			break;
		//Van ban chi tiet
		case 13:
			vdm_getDocumentPDF(request, response);
			break;
		//Lich su ky duyet
		case 14:
			vdm_eSign_ShowFlowHistory(request, response);
			break;
		//Quy trinh ky duyet
		case 15:
			vdm_eSign_ShowFlowApproval(request, response);
			break;
		//User IM
		case 16:
			vdm_eSgin_getUserIntra_Mart(request, response);
			break;
		//Thong tin user IM
		case 17:
			vdm_eSign_getEmpInfo(request, response);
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
			showEDPForm(request, response);
			break;
		case 5001:
			export_FormList(request, response);
			break;
		case 5002:
			showProcessControl(request, response);
			break;
		case 5003:
			showEDPSearchList(request, response);
			break;
		case 5004:
			showEDPSearchListRPT(request, response);
			break;
		case 5005:
			showEDPFormCategoryList(request, response);
			break;
		case 5006:
			saveAccPayment(request, response);
			showAccPayment(request, response);
			break;
		case 5007:
			export_InternetEmailList(request, response);
			break;
		case 5008:
			showInternetEmailList(request, response);
			break;
		case 5009:
			saveAccCheck(request, response, "SAVERE");
			break;
		case 5010:
			saveAccCheck(request, response, "SAVEACC");
			break;
		case 5011:
			showVendorList(request, response);
			break;
		case 5012:
			saveVendorList(request, response);
			showVendorList(request, response);
			break;
		case 5013:
			delVendorList(request, response);
			showVendorList(request, response);
			break;
		case 5014:
			getVendor(request, response);
			showVendorList(request, response);
			break;
		case 5015:
			setAS400Confirm(request, response);
			break;
		case 5016:
			saveEDPList(request, response);
			showEDPList(request, response);
			break;
		case 5017:
			saveEDPDate(request, response);
			break;
		case 5018:
			export_AS400Form(request, response);
			break;
		case 5019:
			showErrorList(request, response);
			break;
		case 5020:
			showScheduleForm(request, response);
			break;	
		case 5021:
			saveScheduleForm(request, response);
			showScheduleForm(request, response);
			break;
		case 5022:
			copyScheduleForm(request, response);
			showScheduleForm(request, response);
			break;
		case 5023:
			delScheduleForm(request, response);
			showScheduleForm(request, response);
			break;
		case 5024:
			showScheduleSearchForm(request,response);
			break;
		case 5025:
			showStandardItemInput(request, response);
			break;
		case 5026:
			saveStandardItemInput(request, response);
			showStandardItemInput(request, response);
			break;
		case 5027:
			delStandardItemInput(request, response);
			showStandardItemInput(request, response);
			break;
		case 5029:
			showMap(request, response);
			break;
		//vdm
		case 6000:
			vdm_eSign_ShowAppply(request, response);
			break;
		case 6001:
			vdm_eSign_Apply(request, response);
			vdm_eSign_ShowAppply(request, response);
			break;
		case 6002:
			vdm_eSign_Approval(request, response);
			vdm_eSign_ShowApproval(request, response);
			break;
		case 6003:
			vdm_eSign_ReturnApply(request, response);
			vdm_eSign_ShowApproval(request, response);
			break;
		case 6004:
			vdm_eSign_Return(request, response);
			vdm_eSign_ShowApproval(request, response);
			break;
		case 6005:
			vdm_eSign_Close(request, response);
			vdm_eSign_ShowApproval(request, response);
			break;
		case 6006:
			vdm_eSign_Cancel(request, response);
			vdm_eSign_ShowApproval(request, response);
			break;
		case 6007:
			vdm_downloadDocumentFile(request, response);
			break;
		case 6100:
			vdm_eSign_ShowApproval(request, response);
			break;
		case 6200:
			vdm_eSign_ShowApproved(request, response);
			break;
		case 6201:
			vdm_eSign_Withdraw(request, response);
			vdm_eSign_ShowApproved(request, response);
			break;
		case 6300:
			vdm_eSign_ShowSearch(request, response);
			break;
		case 6301:
			vdm_eSign_Search(request, response);
			vdm_eSign_ShowSearch(request, response);
			break;
		//Ghi log xem file đính kèm trong đơn
		case 6400:
			vdm_IMW_ViewAttachmentsFile(request, response);
			break;	
		case 6500:
			vdm_EC_HangThuongDung_Export(request, response);
			break;
		case 9000:
			exportChartSummary(request, response);
			break;
		case 9001:
			showTestChart(request, response);
			break;
		case 9002:
			showSQLWithInjection(request, response);
			break;
//		case 9003:
//			//updateSQLWithInjection(request, response);
//			break;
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
	
	//post: 5000
	public void showEDPForm(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
		
			//Thiet lap cac thong so truyen vao
			iPacket.setProcedure("uspVNM_EDP_GetEDPEmployeeList");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//Danh sach nv phong EDP
			request.setAttribute("listEDPEmployee", listRecords);
			
			//-------------------
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listParam = new ArrayList();
			listRecords = new ArrayList();
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@iFormCD", "int", request.getParameter("cboFormCode")));
			listParam.add(new ObjectParam("@sPersonInCharge", "String", request.getParameter("cboPersonInCharge")));	
			listParam.add(new ObjectParam("@sRequirePerson", "String", request.getParameter("edtRequirePerson")));
			listParam.add(new ObjectParam("@sDeptCode", "String", request.getParameter("cboDeptCode")));	
			listParam.add(new ObjectParam("@sRequireType", "String", request.getParameter("cboRequireType")));
			listParam.add(new ObjectParam("@iStatus", "String", StringUtils.stringToInt(request.getParameter("cboStatus"),-1) + ""));	
			listParam.add(new ObjectParam("@sSeqNo", "String", request.getParameter("edtSeqNo")));
			listParam.add(new ObjectParam("@sSolutionType", "String", request.getParameter("cboSolutionType")));	
			listParam.add(new ObjectParam("@iOFFSET", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"),1) + ""));	
			listParam.add(new ObjectParam("@iSortColumn", "int", StringUtils.stringToInt(request.getParameter("hedtSortColumn"),1) + ""));
			listParam.add(new ObjectParam("@iSortPor", "int", StringUtils.stringToInt(request.getParameter("hedtSort"),1) + ""));
			listParam.add(new ObjectParam("@sPROCESS_USER", "String", request.getParameter("edtProcessUser")));
			iPacket.setProcedure("uspVNM_EDP_GetEDPWork");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//Danh sach nv phong EDP
			request.setAttribute("listEDPWork", listRecords);
			
			//------------------
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listParam = new ArrayList();
			listRecords = new ArrayList();
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
			//Cal store
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//DS phong ban
			request.setAttribute("listDepartment", listRecords);
			
			//re-show page
			showJSP(request, response, "vnmjsp/EDP_FormList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5001
	private void export_FormList(HttpServletRequest request,
			HttpServletResponse response) throws
			ServletException, IOException {
		try {
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listDataExport = new ArrayList();
			
			//Thiet lap cac thong so truyen vao
			int iFormCd = StringUtils.stringToInt(request.getParameter("cboFormCode"));
			listParam.add(new ObjectParam("@iFormCD", "int", iFormCd + ""));
			listParam.add(new ObjectParam("@sPersonInCharge", "String", request.getParameter("cboPersonInCharge")));	
			listParam.add(new ObjectParam("@sRequirePerson", "String", request.getParameter("edtRequirePerson")));
			listParam.add(new ObjectParam("@sDeptCode", "String", request.getParameter("cboDeptCode")));	
			listParam.add(new ObjectParam("@sRequireType", "String", request.getParameter("cboRequireType")));
			listParam.add(new ObjectParam("@iStatus", "String", StringUtils.stringToInt(request.getParameter("cboStatus"),-1) + ""));	
			listParam.add(new ObjectParam("@sSeqNo", "String", request.getParameter("edtSeqNo")));
			listParam.add(new ObjectParam("@sSolutionType", "String", request.getParameter("cboSolutionType")));	
			listParam.add(new ObjectParam("@sPROCESS_USER", "String", request.getParameter("edtProcessUser")));
			iPacket.setProcedure("uspVNM_EDP_GetEDPWorkRPT");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			//Dua ra thong so tra ve
			if (oPacket.size() > 0) {
				listDataExport = (ArrayList) oPacket.get("RESULT_SET");
				Hashtable hashtableHeading = new Hashtable();
				
				Hashtable hashtableEnding = new Hashtable();
				VNMServlet obj = new VNMServlet();
				
				if(iFormCd == 1)
				{
					obj.exportExcel_HaveGroup(sReportFullPath,
							"EDP_SummaryList.xml",
							listDataExport, request,
							response, hashtableHeading,
							hashtableEnding);
				}
				else if(iFormCd == 2)
				{
					obj.exportExcel_HaveGroup(sReportFullPath,
							"EDP_HardwareRepaired_SummaryList.xml",
							listDataExport, request,
							response, hashtableHeading,
							hashtableEnding);
				}
				else if(iFormCd == 3){
					obj.exportExcel_HaveGroup(sReportFullPath,
							"EDP_EmailInternet_SummaryList.xml",
							listDataExport, request,
							response, hashtableHeading,
							hashtableEnding);
				}
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5002
	public void showProcessControl(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException {
			//re-show page
			showJSP(request, response, "vnmjsp/EDP_ProcessControl");
	}
	
	public void showEDPHistory(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sPttnNo", "String", request.getParameter("pttn_no")));
			
			//Thiet lap cac thong so truyen vao
			iPacket.setProcedure("uspVNM_EDP_GetHistory");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//Danh sach nv phong EDP
			request.setAttribute("listEDPHistory", listRecords);
			
			//re-show page
			showJSP(request, response, "vnmjsp/EDP_HistoryPopup");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	
	/* Test Charge */
	public void exportChartSummary(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		FileInputStream fIn = null;
        HSSFWorkbook wb = null; 
		try{
			String excelFilePath = sReportFullPath + "\\EDP_Charge.xls";
            
           //Khai bao cac object can thiet cho excel
    		fIn = new FileInputStream(excelFilePath);
    		PoiUtils baseRP = new PoiUtils();
    		POIFSFileSystem ps = new POIFSFileSystem(fIn);
    		wb = new HSSFWorkbook(ps);
    		HSSFCell hc;
    		HSSFRow hr = null;
    		HSSFRichTextString rtsTemp;
    		//s0: template sheet
    		HSSFSheet s0 = wb.getSheetAt(0);
    		//s1: executing sheet
    		HSSFSheet s1 = wb.getSheetAt(1);
    		wb.setSheetName(1, "VNM Sheet");
    		
    		HSSFSheet s2 = wb.getSheetAt(2);
    		
    		hr = s2.createRow(1);
    		hc = hr.createCell(0);
    		hc.setCellValue(100);
    		
    		hr = s2.createRow(2);
    		hc = hr.createCell(0);
    		hc.setCellValue(1000);
    		
    		//set cac thuoc tinh cho executing sheet
            baseRP.setMarginFromTempSheet(s0, s1);
            baseRP.setHeaderAndFooter(s0, s1);
            //**********
            
            //Chep header qua
            baseRP.copyRows(s0, s1, 0, 1, 0);
            
			setReportResponse(response, "Charge.xls");
//            response.setHeader("Content-Disposition",
//                    "attachment;filename=" + "Charge.pdf");
//            response.setContentType("application/pdf"); 
			wb.write(response.getOutputStream());
			fIn.close();
			
//			//Instantiate a new workbook with excel file path
//			Workbook workbook = new Workbook("F:\\FileTemp\\Book1.xls");
//
//			//Save the document in Pdf format
//			workbook.save("F:\\FileTemp\\MyPdfFile.pdf", FileFormatType.PDF);

		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public void showTestChart(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException {
			//re-show page
			showJSP(request, response, "vnmjsp/Test_Charge");
	}
	/* End test chage */
//	
//	public void showTestSQLInjection(HttpServletRequest request,
//			HttpServletResponse response) throws ServletException, IOException {
//			//re-show page
//			showJSP(request, response, "vnmjsp/Test_SQL_Injection");
//	}
//	
//	//post: 9003
//	public void updateSQLWithoutInjection(HttpServletRequest request,
//			HttpServletResponse response) throws ServletException, IOException {
//		   Connection conn = null;
//		   PreparedStatement stmt = null;
//		   try {
//		      conn = DatabaseManager.getInstance().getLoginGroupConnection("default");
//		      stmt = conn.prepareStatement("INSERT INTO ZZZ_Chart (UName) values (?)");
//		      stmt.setString(1, request.getParameter("edtInput"));
//		      stmt.executeUpdate();
//		   } catch (Exception e) {
//			// TODO Auto-generated catch block
//			   e.printStackTrace();
//		   }
//		   finally {
//		      try {
//		         if (stmt != null) { stmt.close(); }
//		      }
//		      catch (Exception e) {
//		         // log this error
//		      }
//		      try {
//		         if (conn != null) { conn.close(); }
//		      }
//		      catch (Exception e) {
//		         // log this error
//		      }
//		   }
//
//		//re-show page
//		showJSP(request, response, "vnmjsp/Test_SQL_Injection");
//	}
//	
	public void showSQLWithInjection(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException {
		   Connection conn = null;
		   ResultSet rs=null;
		   String strName = "";
		   int iScore = 0;
		   try {
			   conn=DatabaseManager.getInstance().getLoginGroupConnection("default");
			   Statement st = conn.createStatement();
			   String strQuery = "Select * from ZZZ_Chart where UName='" + request.getParameter("edtInput") + "'";
			   rs=st.executeQuery(strQuery);
			   if(rs!=null && rs.next()){
				   strName = rs.getString("UName");
				   iScore = StringUtils.stringToInt(rs.getString("Score"));
			   }
			   request.setAttribute("strName", strName);
			   request.setAttribute("iScore", iScore);
		   } catch (Exception e) {
			// TODO Auto-generated catch block
			   e.printStackTrace();
		   }
		   finally {
		      try {
		         if (rs != null) { rs.close(); }
		      }
		      catch (Exception e) {
		         // log this error
		      }
		      try {
		         if (conn != null) { conn.close(); }
		      }
		      catch (Exception e) {
		         // log this error
		      }
		   }
		//re-show page
		showJSP(request, response, "vnmjsp/Test_SQL_Injection");
	}
	
	public void show_WFS_AS_Application(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException {
		//re-show page
		showJSP(request, response, "vnmwfjsp/");
	}
	
	//post: 5003
	public void showEDPSearchList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			listParam.add(new ObjectParam("@iPolicy", "int", request.getParameter("hedtPolicy")));
			listParam.add(new ObjectParam("@sFormCD", "String", request.getParameter("cboFormCode")));
			listParam.add(new ObjectParam("@iCase", "int", request.getParameter("hedtCase")));	
			listParam.add(new ObjectParam("@iStatus", "int", request.getParameter("cboStatus")));	
			listParam.add(new ObjectParam("@sIssueName", "String", request.getParameter("cboIssueName")));
			listParam.add(new ObjectParam("@sIssueDept", "String", request.getParameter("cboDeptCode")));	
			listParam.add(new ObjectParam("@iIssueNo", "int", request.getParameter("edtAppNo")));
			listParam.add(new ObjectParam("@sSeqNo", "String", request.getParameter("edtSeqNo")));	
			listParam.add(new ObjectParam("@sDescription", "String", request.getParameter("edtDescription")));
			listParam.add(new ObjectParam("@sPersonInCharge", "String", request.getParameter("edtPersonInCharge")));	
			listParam.add(new ObjectParam("@sIssueFormDate", "String", request.getParameter("edtApplyFromDate")));
			listParam.add(new ObjectParam("@sIssueToDate", "String", request.getParameter("edtApplyToDate")));	
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sProcessDept", "String", request.getParameter("cboExeDeptCode")));
			listParam.add(new ObjectParam("@iOFFSET", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"),1) + ""));	
			listParam.add(new ObjectParam("@iSortColumn", "int", StringUtils.stringToInt(request.getParameter("hedtSortColumn"),1) + ""));
			listParam.add(new ObjectParam("@iSortPor", "int", StringUtils.stringToInt(request.getParameter("hedtSort"),1) + ""));
			
			//Thiet lap cac thong so truyen vao
			iPacket.setProcedure("WF72.uspVNM_EDP_CM_SearchList");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//Danh sach nv phong EDP
			request.setAttribute("listEDPSearch", listRecords);
			
			//------------------
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listParam = new ArrayList();
			listRecords = new ArrayList();
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
			//Cal store
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//DS phong ban
			request.setAttribute("listDepartment", listRecords);
			request.setAttribute("strLocalCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString());
			
			//DS don theo phong
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listParam = new ArrayList();
			ArrayList listEDPOrderItem = new ArrayList();
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sActionType", "String", "S11"));
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sNodeId", "String", ""));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sUserDataId", "String", ""));
			listParam.add(new ObjectParam("@sSystemMatterId", "String", ""));
			iPacket.setProcedure("WF72.uspVNM_EDP_CM_Get");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listForm", listRecords);
			
			//re-show page
			showJSP(request, response, "vnmwfjsp/EDP_CommonSearchList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5004
	public void showEDPSearchListRPT(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			listParam.add(new ObjectParam("@iPolicy", "int", request.getParameter("hedtPolicy")));
			listParam.add(new ObjectParam("@sFormCD", "String", request.getParameter("cboFormCode")));
			listParam.add(new ObjectParam("@iCase", "int", request.getParameter("hedtCase")));	
			listParam.add(new ObjectParam("@iStatus", "int", request.getParameter("cboStatus")));	
			listParam.add(new ObjectParam("@sIssueName", "String", request.getParameter("cboIssueName")));
			listParam.add(new ObjectParam("@sIssueDept", "String", request.getParameter("cboDeptCode")));	
			listParam.add(new ObjectParam("@iIssueNo", "int", request.getParameter("edtAppNo")));
			listParam.add(new ObjectParam("@sSeqNo", "String", request.getParameter("edtSeqNo")));	
			listParam.add(new ObjectParam("@sDescription", "String", request.getParameter("edtDescription")));
			listParam.add(new ObjectParam("@sPersonInCharge", "String", request.getParameter("edtPersonInCharge")));	
			listParam.add(new ObjectParam("@sIssueFormDate", "String", request.getParameter("edtApplyFromDate")));
			listParam.add(new ObjectParam("@sIssueToDate", "String", request.getParameter("edtApplyToDate")));	
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sProcessDept", "String", request.getParameter("cboExeDeptCode")));
			listParam.add(new ObjectParam("@iOFFSET", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"),1) + ""));	
			listParam.add(new ObjectParam("@iSortColumn", "int", StringUtils.stringToInt(request.getParameter("hedtSortColumn"),1) + ""));
			listParam.add(new ObjectParam("@iSortPor", "int", StringUtils.stringToInt(request.getParameter("hedtSort"),1) + ""));
			
			//Thiet lap cac thong so truyen vao
			iPacket.setProcedure("WF72.uspVNM_EDP_CM_SearchListRPT");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			//Dua ra thong so tra ve
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
				Hashtable hashtableHeading = new Hashtable();
				
				Hashtable hashtableEnding = new Hashtable();
				VNMServlet obj = new VNMServlet();
				
				if(StringUtils.stringToInt(request.getParameter("hedtCase")) == 1)
				{
					obj.exportExcel_HaveGroup(sReportFullPath,
							"EDP_SearchList.xml",
							listRecords, request,
							response, hashtableHeading,
							hashtableEnding);
				}
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6
	public void showArchivePetition(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			//------------------
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listParam = new ArrayList();
			listRecords = new ArrayList();
			//Input object
			listParam.add(new ObjectParam("@sActionType", "String", "S31"));
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sNodeId", "String", request.getParameter("sFormCode")));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sUserDataId", "String", request.getParameter("sUserDataId")));
			listParam.add(new ObjectParam("@sSystemMatterId", "String", request.getParameter("sSystemMasterId")));
				
			iPacket.setProcedure("WF72.uspVNM_EDP_CM_Get");
			iPacket.setInputParam(listParam);
			//Cal store
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			String strFlowId = "";
			String strDetailArchiveForm = "";
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
				if(listRecords.size()>0){
					Hashtable hashtable = (Hashtable)listRecords.get(0);
					strFlowId = (String)hashtable.get("FlowId");
					strDetailArchiveForm = (String)hashtable.get("ArchiveDetailFormName");
				}
			}
		
			request.setAttribute("imwUserCode", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString());
			request.setAttribute("imwNodeId", "");
			request.setAttribute("imwUserDataId", request.getParameter("sUserDataId"));
			request.setAttribute("imwSystemMatterId", request.getParameter("sSystemMasterId"));
			request.setAttribute("imwFlowId", strFlowId);
			request.setAttribute("imwPageType", "7");
			request.setAttribute("isArchive", "1");
			
			//Danh sach file dinh kem
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listParam = new ArrayList();
			ArrayList listAttachment = new ArrayList();
			
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sActionType", "String", "S32"));
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sNodeId", "String", request.getParameter("sFormCode")));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sUserDataId", "String", request.getParameter("sUserDataId")));
			listParam.add(new ObjectParam("@sSystemMatterId", "String", request.getParameter("sSystemMasterId")));
				
			iPacket.setProcedure("WF72.uspVNM_EDP_CM_Get");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listAttachment = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listAttachment", listAttachment);
			
			showJSP(request, response, "vnmwfjsp/" + strDetailArchiveForm);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5005
	public void showEDPFormCategoryList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			//------------------
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listParam = new ArrayList();
			listRecords = new ArrayList();
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			iPacket.setProcedure("uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
			//Cal store
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//DS phong ban
			request.setAttribute("listDepartment", listRecords);
			request.setAttribute("strLocalCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString());
			request.setAttribute("strUserCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString());
			
			//DS don theo phong
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listParam = new ArrayList();
			ArrayList listEDPOrderItem = new ArrayList();
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sKeyWord", "String", request.getParameter("edtKeyWord")));
			listParam.add(new ObjectParam("@sDeptCode", "String", request.getParameter("cboMainDept")==null?"A":request.getParameter("cboMainDept")));
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			iPacket.setProcedure("WF72.uspVNM_EDP_CM_GetCategoryList");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listForm", listRecords);
			
			//re-show page
			showJSP(request, response, "vnmwfjsp/EDP_CommonCategory");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 2
	public void showAccPayment(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			//------------------
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listParam = new ArrayList();
			listRecords = new ArrayList();
			//Input object
			listParam.add(new ObjectParam("@sFormCode", "String", request.getParameter("paramFormCd")));
			listParam.add(new ObjectParam("@sActionType", "String", "GET"));	
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			listParam.add(new ObjectParam("@sUserDataId", "String", request.getParameter("paramUserDataId")));
			listParam.add(new ObjectParam("@sDetailNoList", "String", ""));	
			listParam.add(new ObjectParam("@sAccValidList", "String", ""));
			listParam.add(new ObjectParam("@sAccRemarkList", "String", ""));	
			iPacket.setProcedure("WF72.uspVNM_EDP_Purchase_AccPayment");
			iPacket.setInputParam(listParam);
			//Cal store
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listAccPayment", listRecords);
			//re-show page
			showJSP(request, response, "vnmwfjsp/ACC_PU_Payment");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5006
	public void saveAccPayment(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
		
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sFormCode", "String", request.getParameter("paramFormCd")));
			listParam.add(new ObjectParam("@sActionType", "String", "SAVE"));	
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			listParam.add(new ObjectParam("@sUserDataId", "String", request.getParameter("paramUserDataId")));
			listParam.add(new ObjectParam("@sDetailNoList", "String", request.getParameter("hedtDetailNoList")));	
			listParam.add(new ObjectParam("@sAccValidList", "String", request.getParameter("hedtAccCheckList")));
			listParam.add(new ObjectParam("@sAccRemarkList", "String", request.getParameter("hedtAccRemark")));	
			iPacket.setProcedure("WF72.uspVNM_EDP_Purchase_AccPayment");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 3
	public void showAccRating(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			//------------------
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listParam = new ArrayList();
			listRecords = new ArrayList();
			//Input object
			listParam.add(new ObjectParam("@sActionType", "String", "S12"));
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sNodeId", "String", ""));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sUserDataId", "String", ""));
			listParam.add(new ObjectParam("@sSystemMatterId", "String", ""));
			iPacket.setProcedure("WF72.uspVNM_EDP_CM_Get");
			iPacket.setInputParam(listParam);
			//Cal store
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("listRating", listRecords);
			//re-show page
			showJSP(request, response, "vnmwfjsp/ACC_Rate");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5007
	private void export_InternetEmailList(HttpServletRequest request,
			HttpServletResponse response) throws
			ServletException, IOException {
		try {
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listDataExport = new ArrayList();
			
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@iListType", "String", StringUtils.stringToInt(request.getParameter("cboListType"),-1) + ""));	
			listParam.add(new ObjectParam("@iStatus", "String", StringUtils.stringToInt(request.getParameter("cboStatus"),-1) + ""));	
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			iPacket.setProcedure("uspVNM_EDP_GetInternetEmailList");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			//Dua ra thong so tra ve
			if (oPacket.size() > 0) {
				listDataExport = (ArrayList) oPacket.get("RESULT_SET");
				Hashtable hashtableHeading = new Hashtable();
				
				Hashtable hashtableEnding = new Hashtable();
				VNMServlet obj = new VNMServlet();
				
				if(StringUtils.stringToInt(request.getParameter("cboListType")) == 1)
				{
					if(StringUtils.stringToInt(request.getParameter("hedtHaveGroup")) == 1){
						obj.exportExcel_HaveGroup(sReportFullPath,
								"EDP_InternetList_Group.xml",
								listDataExport, request,
								response, hashtableHeading,
								hashtableEnding);
					}
					else{
						obj.exportExcel_HaveGroup(sReportFullPath,
								"EDP_InternetList.xml",
								listDataExport, request,
								response, hashtableHeading,
								hashtableEnding);
					}
				}
				else if(StringUtils.stringToInt(request.getParameter("cboListType")) == 2)
				{
					if(StringUtils.stringToInt(request.getParameter("hedtHaveGroup")) == 1){
						obj.exportExcel_HaveGroup(sReportFullPath,
								"EDP_EmailList_Group.xml",
								listDataExport, request,
								response, hashtableHeading,
								hashtableEnding);
					}
					else{
						obj.exportExcel_HaveGroup(sReportFullPath,
								"EDP_EmailList.xml",
								listDataExport, request,
								response, hashtableHeading,
								hashtableEnding);
					}
				}
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5008
	public void showInternetEmailList(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException {
			//re-show page
			showJSP(request, response, "vnmjsp/EDP_InternetEmailList");
	}
	
	//post: 5009
	public void saveAccCheck(HttpServletRequest request,
			HttpServletResponse response, String strActionType
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecord = new ArrayList();
		
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sFormCode", "String", request.getParameter("paramFormCd")));
			listParam.add(new ObjectParam("@sActionType", "String", strActionType));	
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));	
			listParam.add(new ObjectParam("@sUserDataId", "String", request.getParameter("paramUserDataId")));
			listParam.add(new ObjectParam("@iDetailNo", "int", request.getParameter("paramDetailNo")));	
			listParam.add(new ObjectParam("@iValid", "int", request.getParameter("iCheck")));
			listParam.add(new ObjectParam("@sAccRemark", "String", request.getParameter("sRemark")));	
			iPacket.setProcedure("WF72.uspVNM_EDP_Purchase_AccPayment");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			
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
	        
			String strDate = oPacket.getErrMess();
	        
			if(strDate.length() > 0){
				myObj.addProperty("result", strDate);
			}
			else{
				myObj.addProperty("result", "error");
			}
			  
	        out.println(myObj.toString());
	        out.close();			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5011
	public void showVendorList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = excVendorList(request, response, "GET");
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			//Danh sach tra ve
			request.setAttribute("listVendor", listRecords);
			
			//-------------------
			//re-show page
			showJSP(request, response, "vnmwfjsp/PO_PU_ContactVendorItem");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public void getVendor(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = excVendorList(request, response, "GET1");
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			//Danh sach tra ve
			request.setAttribute("listOneVendor", listRecords);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public void saveVendorList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = excVendorList(request, response, "SAVE");
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public void delVendorList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = excVendorList(request, response, "DEL");
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.deleteDB();
			
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public DataPacket excVendorList(HttpServletRequest request,
			HttpServletResponse response, String strAction
	) throws ServletException, IOException {
		DataPacket iPacket = new DataPacket();
		ArrayList listParam = new ArrayList();
		
		try{
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@iOFFSET", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"),1) + ""));
			listParam.add(new ObjectParam("@sAction", "String", strAction));
			listParam.add(new ObjectParam("@iVendorCode", "int", 
					request.getParameter("hedtVendorCode")));
			if(strAction.equals("SAVE")){
				listParam.add(new ObjectParam("@sVendorName", "String", request.getParameter("edtVendorName")));
			}
			else{
				listParam.add(new ObjectParam("@sVendorName", "String",
						StringUtils.stringToInt(request.getParameter("isSearch"))==1?request.getParameter("edtVendorName"):""));
			}
			listParam.add(new ObjectParam("@sEmail", "String",
					request.getParameter("edtEmail")));
			listParam.add(new ObjectParam("@sContactDetail", "String",
					request.getParameter("edtContactDetail")));
			listParam.add(new ObjectParam("@sAddress", "String",
					request.getParameter("edtAddress")));
			listParam.add(new ObjectParam("@sPhoneNo", "String",
					request.getParameter("edtPhoneNo")));
			listParam.add(new ObjectParam("@sFaxNo", "String",
					request.getParameter("edtFaxNo")));
			listParam.add(new ObjectParam("@iValid", "int",
					request.getParameter("chkValid")));	
			
			//Store name
			iPacket.setProcedure("WF72.uspVNM_PO_Vendor_Exc");
			iPacket.setInputParam(listParam);
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//get: 4
	public void getGAItemByAjax(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecord = new ArrayList();
		
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sAction", "String", "GETAJAX"));
			listParam.add(new ObjectParam("@sKEYWORDS", "String", request.getParameter("term")));
			iPacket.setProcedure("WF72.uspVNM_GA_ItemList_Exc");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
		
	        response.setContentType("text/html");
	        response.setHeader("Cache-control", "no-cache, no-store");
	        response.setHeader("Pragma", "no-cache");
	        response.setHeader("Expires", "-1");
	        response.setContentType("application/json;charset=utf-8");
	        
	        PrintWriter out = response.getWriter();

			if (oPacket.size() > 0) {
				listRecord = (ArrayList) oPacket.getListData();
			}
			
			JSONArray arrayObj=new JSONArray();
			String query = request.getParameter("term");        
			//System.out.println("Query: " + query);
			
			if(listRecord != null){
				Hashtable hashtable;
				for(int i=0; i<listRecord.size(); i++) {
					hashtable = (Hashtable)listRecord.get(i);
					String strName = (String)hashtable.get("ItemName");            
					arrayObj.add(strName);
				}     
			}
			out.println(arrayObj.toString());        
			out.close();
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 5
	public void showEDPList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//re-show page
			showJSP(request, response, "vnmwfjsp/EDP_AS_EDPList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5016
	public void saveEDPList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
		
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sAction", "String", "SAVE1"));
			listParam.add(new ObjectParam("@sUserDataId", "String", request.getParameter("imwUserDataId")));
			listParam.add(new ObjectParam("@sDetailNoList", "String", request.getParameter("hedtDetailNoList")));
			listParam.add(new ObjectParam("@sActionDecideList", "String", request.getParameter("hedtActionNameList")));
			listParam.add(new ObjectParam("@sProgramNameList", "String", request.getParameter("hedtProgramNameList")));
			listParam.add(new ObjectParam("@sNewList", "String", request.getParameter("hedtNewList")));
			listParam.add(new ObjectParam("@sTypeList", "String", request.getParameter("hedtTypeList")));
			listParam.add(new ObjectParam("@sDescriptionList", "String", request.getParameter("hedtDescriptionList")));
			listParam.add(new ObjectParam("@sFinishDateList", "String", request.getParameter("hedtFinishDateList")));
			
			listParam.add(new ObjectParam("@sTestDateList", "String", ""));
			listParam.add(new ObjectParam("@sApproveDateList", "String", ""));
			listParam.add(new ObjectParam("@sPublishDateList", "String", ""));
			
			iPacket.setProcedure("WF72.uspVNM_EDP_SW_ProgramList_Exc");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//5017: ajax
	public void saveEDPDate(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
		
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sAction", "String", "SAVE2"));
			listParam.add(new ObjectParam("@sUserDataId", "String", request.getParameter("imwUserDataId")));
			listParam.add(new ObjectParam("@sDetailNoList", "String", request.getParameter("sDetailNoList")));
			listParam.add(new ObjectParam("@sActionDecideList", "String", ""));
			listParam.add(new ObjectParam("@sProgramNameList", "String", ""));
			listParam.add(new ObjectParam("@sNewList", "String", ""));
			listParam.add(new ObjectParam("@sTypeList", "String", ""));
			listParam.add(new ObjectParam("@sDescriptionList", "String", ""));
			listParam.add(new ObjectParam("@sFinishDateList", "String", ""));
			
			listParam.add(new ObjectParam("@sTestDateList", "String", request.getParameter("sTestDateList")));
			listParam.add(new ObjectParam("@sApproveDateList", "String", request.getParameter("sApproveDateList")));
			listParam.add(new ObjectParam("@sPublishDateList", "String", request.getParameter("sPublishDateList")));
			
			iPacket.setProcedure("WF72.uspVNM_EDP_SW_ProgramList_Exc");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5015
	public void setAS400Confirm(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sActionType", "String", ""));
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sNodeId", "String", request.getParameter("sNodeId")));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sUserDataId", "String", request.getParameter("sUserDataId")));
			listParam.add(new ObjectParam("@sSystemMatterId", "String", request.getParameter("sSystemMatterId")));
			listParam.add(new ObjectParam("@iResultConfirm", "String", request.getParameter("iResultConfirm")));
			listParam.add(new ObjectParam("@sRejectReason", "String", request.getParameter("sReason")));
			
			iPacket.setProcedure("WF72.uspVNM_EDP_SW_Requirement_Confirm");
			iPacket.setInputParam(listParam);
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
	private void export_AS400Form(HttpServletRequest request,
			HttpServletResponse response) throws
			ServletException, IOException {
		try {
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listDataExport = new ArrayList();
			
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sActionType", "String", request.getParameter("sReportType")));	
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));	
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sSeqNo", "String", request.getParameter("edtSeqNo")));
			
			iPacket.setProcedure("WF72.uspVNM_EDP_SW_Requirement_Report");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			//Dua ra thong so tra ve
			if (oPacket.size() > 0) {
				listDataExport = (ArrayList) oPacket.get("RESULT_SET");
				if(request.getParameter("sReportType").equals("S02")){
					exportFormDetail(request, response, listDataExport, sReportFullPath, "EDP_AS400_Form72.xlsm", 70);	
				}
				
				else if(request.getParameter("sReportType").equals("S03")){
					String strSeqNo = "";
					if(listDataExport.size()>0){
						Hashtable hashtable = (Hashtable)listDataExport.get(0);
						strSeqNo = (String)hashtable.get("SeqNo");
					}
					
					Hashtable hashtableHeading = new Hashtable();
					hashtableHeading.put("SOQUANLY", strSeqNo);
					
					Hashtable hashtableEnding = new Hashtable();
					VNMServlet obj = new VNMServlet();
					obj.exportExcel_HaveGroup(sReportFullPath,
							"EDP_AS400_EDPList72.xml",
							listDataExport, request,
							response, hashtableHeading, hashtableEnding);
				}
				//Xuat du lieu tinh KPI don AS400
				else if(request.getParameter("sReportType").equals("S01")){
					export_EDPList(request, response, listDataExport);
				}
				//Xuat du lieu tinh KPI don sua chua thiet bi thong tin
				else if(request.getParameter("sReportType").equals("S04")){
					export_EDPRPList(request, response, listDataExport);
				}
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public void export_EDPList(HttpServletRequest request,
			HttpServletResponse response, ArrayList listDataExport
	) throws ServletException, IOException {
		FileInputStream fIn = null;
        Workbook wb = null; 
        Hashtable hashtable = null;
		try{			
			String excelFilePath = sReportFullPath + "\\EDP_AS400_MainList72.xlsm";
            
           //Khai bao cac object can thiet cho excel
    		fIn = new FileInputStream(excelFilePath);
    		PoiUtilsXS baseRP = new PoiUtilsXS();
    		InputStream ps = new FileInputStream(excelFilePath);
    		wb = new XSSFWorkbook(ps);
    		Cell hc;
    		Row hr = null;
  
    		//s0: template sheet
    		Sheet s0 = wb.getSheetAt(0);
    		
    		wb.createSheet();
    		Sheet s1 = wb.getSheetAt(wb.getNumberOfSheets()-1);
            wb.setSheetName(wb.getNumberOfSheets()-1, "VNM Sheet New");
    		
            //Header
            baseRP.copyRows(s0, s1, 0, 1, 0);
            
            String strFormula1 = s0.getRow(3).getCell(38).getStringCellValue();
            String strFormula2 = s0.getRow(3).getCell(39).getStringCellValue();
            String strFormula3 = s0.getRow(3).getCell(40).getStringCellValue();
            String strFormula4 = s0.getRow(3).getCell(41).getStringCellValue();
            String strFormula5 = s0.getRow(3).getCell(42).getStringCellValue();
            
            String strNewFormula1, strNewFormula2, strNewFormula3, strNewFormula4, strNewFormula5;
            
    		int iCurrentRow=2;
			for (int i=0;i<listDataExport.size();i++) {
				hashtable = (Hashtable)listDataExport.get(i);
				baseRP.copySingleRow(wb, s0, s1, 3, iCurrentRow, true);
				
				hr = s1.getRow(iCurrentRow);
				if(hr==null){
					hr=s1.createRow(iCurrentRow);
				}
				
				hc = hr.getCell(0);
				if(hc==null){
					hc = hr.createCell(0);
				}
				hc.setCellValue(i+1);
				
				hc = hr.getCell(1);
				if(hc==null){
					hc = hr.createCell(1);
				}
				hc.setCellValue((String)hashtable.get("SeqNo"));
				
				hc = hr.getCell(2);
				if(hc==null){
					hc = hr.createCell(2);
				}
				hc.setCellValue((String)hashtable.get("RequiredType"));
				
				hc = hr.getCell(3);
				if(hc==null){
					hc = hr.createCell(3);
				}
				hc.setCellValue((String)hashtable.get("matter_name"));
				
				hc = hr.getCell(4);
				if(hc==null){
					hc = hr.createCell(4);
				}
				hc.setCellValue((String)hashtable.get("RequiredPurpose"));
				
				hc = hr.getCell(5);
				if(hc==null){
					hc = hr.createCell(5);
				}
				hc.setCellValue((String)hashtable.get("RequiredApplyUser"));
				
				hc = hr.getCell(6);
				if(hc==null){
					hc = hr.createCell(6);
				}
				hc.setCellValue((String)hashtable.get("RequiredApplyDept"));
				
				hc = hr.getCell(7);
				if(hc==null){
					hc = hr.createCell(7);
				}
				hc.setCellValue((String)hashtable.get("RequiredApproveDate"));
				
				hc = hr.getCell(8);
				if(hc==null){
					hc = hr.createCell(8);
				}
				hc.setCellValue((String)hashtable.get("RequiredApproveUser"));
				
				hc = hr.getCell(9);
				if(hc==null){
					hc = hr.createCell(9);
				}
				hc.setCellValue((String)hashtable.get("RequiredSolution"));
				
				hc = hr.getCell(10);
				if(hc==null){
					hc = hr.createCell(10);
				}
				hc.setCellValue((String)hashtable.get("EDPDecide"));
				
				hc = hr.getCell(11);
				if(hc==null){
					hc = hr.createCell(11);
				}
				hc.setCellValue((String)hashtable.get("EDPIsStop"));
				
				hc = hr.getCell(12);
				if(hc==null){
					hc = hr.createCell(12);
				}
				hc.setCellValue((String)hashtable.get("EDPDevKeyName"));
				
				hc = hr.getCell(13);
				if(hc==null){
					hc = hr.createCell(13);
				}
				hc.setCellValue((String)hashtable.get("RequiredDate"));
				
				hc = hr.getCell(14);
				if(hc==null){
					hc = hr.createCell(14);
				}
				hc.setCellValue((String)hashtable.get("EDPDateOfRecvGL"));
				
				hc = hr.getCell(15);
				if(hc==null){
					hc = hr.createCell(15);
				}
				hc.setCellValue((String)hashtable.get("EDPUserOfRecvGL"));
				
				hc = hr.getCell(16);
				if(hc==null){
					hc = hr.createCell(16);
				}
				hc.setCellValue((String)hashtable.get("EDPDateOfRecvMan"));
				
				hc = hr.getCell(17);
				if(hc==null){
					hc = hr.createCell(17);
				}
				hc.setCellValue((String)hashtable.get("EDPStatus"));
				
				hc = hr.getCell(18);
				if(hc==null){
					hc = hr.createCell(18);
				}
				hc.setCellValue((String)hashtable.get("EDPPlanFormDate"));
				
				hc = hr.getCell(19);
				if(hc==null){
					hc = hr.createCell(19);
				}
				hc.setCellValue((String)hashtable.get("EDPPlanToDate"));
				
				hc = hr.getCell(20);
				if(hc==null){
					hc = hr.createCell(20);
				}
				hc.setCellValue((String)hashtable.get("EDPRealFromDate"));
				
				hc = hr.getCell(21);
				if(hc==null){
					hc = hr.createCell(21);
				}
				hc.setCellValue((String)hashtable.get("EDPRealToDate"));
				
				hc = hr.getCell(22);
				if(hc==null){
					hc = hr.createCell(22);
				}
				hc.setCellValue((String)hashtable.get("EDPIsByPassTest"));
				
				hc = hr.getCell(23);
				if(hc==null){
					hc = hr.createCell(23);
				}
				hc.setCellValue((String)hashtable.get("EDPDateOfOtherTest"));
				
				hc = hr.getCell(24);
				if(hc==null){
					hc = hr.createCell(24);
				}
				hc.setCellValue((String)hashtable.get("EDPUserOfOtherTest"));
				
				hc = hr.getCell(25);
				if(hc==null){
					hc = hr.createCell(25);
				}
				hc.setCellValue((String)hashtable.get("EDPIsAffectSystem"));
				
				hc = hr.getCell(26);
				if(hc==null){
					hc = hr.createCell(26);
				}
				hc.setCellValue((String)hashtable.get("EDPIsAffectReport"));
				
				hc = hr.getCell(27);
				if(hc==null){
					hc = hr.createCell(27);
				}
				hc.setCellValue((String)hashtable.get("EDPDateOfPubMan"));
				
				hc = hr.getCell(28);
				if(hc==null){
					hc = hr.createCell(28);
				}
				hc.setCellValue((String)hashtable.get("EDPDateOfPubDev"));
				
				hc = hr.getCell(29);
				if(hc==null){
					hc = hr.createCell(29);
				}
				hc.setCellValue((String)hashtable.get("EDPUserOfPubDev"));
				
				hc = hr.getCell(30);
				if(hc==null){
					hc = hr.createCell(30);
				}
				hc.setCellValue((String)hashtable.get("EDPDateOfAccApp"));
				
				hc = hr.getCell(31);
				if(hc==null){
					hc = hr.createCell(31);
				}
				hc.setCellValue((String)hashtable.get("EDPUserOfAccApp"));
				
				hc = hr.getCell(32);
				if(hc==null){
					hc = hr.createCell(32);
				}
				hc.setCellValue((String)hashtable.get("EDPDateOfAccMan"));
				
				hc = hr.getCell(33);
				if(hc==null){
					hc = hr.createCell(33);
				}
				hc.setCellValue((String)hashtable.get("EvalRankType"));
				
				hc = hr.getCell(34);
				if(hc==null){
					hc = hr.createCell(34);
				}
				hc.setCellValue((String)hashtable.get("EvalOpinion"));
				
				hc = hr.getCell(35);
				if(hc==null){
					hc = hr.createCell(35);
				}
				hc.setCellValue((String)hashtable.get("EDPIsUpdateDoc"));
				
				hc = hr.getCell(36);
				if(hc==null){
					hc = hr.createCell(36);
				}
				hc.setCellValue((String)hashtable.get("EDPIsUpdateFlow"));
				
				hc = hr.getCell(37);
				if(hc==null){
					hc = hr.createCell(37);
				}
				hc.setCellValue((String)hashtable.get("exe_user_name"));
				
				strNewFormula1 = strFormula1.replaceAll("#", "" + (iCurrentRow+1));
				strNewFormula2 = strFormula2.replaceAll("#", "" + (iCurrentRow+1));
				strNewFormula3 = strFormula3.replaceAll("#", "" + (iCurrentRow+1));
				strNewFormula4 = strFormula4.replaceAll("#", "" + (iCurrentRow+1));
				strNewFormula5 = strFormula5.replaceAll("#", "" + (iCurrentRow+1));
				
				hc = hr.getCell(38);
				if(hc==null){
					hc = hr.createCell(38);
				}
				hc.setCellFormula(strNewFormula1);
				
				hc = hr.getCell(39);
				if(hc==null){
					hc = hr.createCell(39);
				}
				hc.setCellFormula(strNewFormula2);
				
				hc = hr.getCell(40);
				if(hc==null){
					hc = hr.createCell(40);
				}
				hc.setCellFormula(strNewFormula3);
				
				hc = hr.getCell(41);
				if(hc==null){
					hc = hr.createCell(41);
				}
				hc.setCellFormula(strNewFormula4);
				
				hc = hr.getCell(42);
				if(hc==null){
					hc = hr.createCell(42);
				}
				hc.setCellFormula(strNewFormula5);
					
				iCurrentRow++;
			}
			
			 //Delete template sheet
            if (wb.getNumberOfSheets() > 1) {
            	wb.removeSheetAt(0);
            	wb.getSheetAt(1).setSelected(true);
            	wb.setSheetName(1, "VNM Sheet");
            }
			
			//setReportResponse(response, "EDP_AS400_MainList72.xlsm");
			//wb.write(response.getOutputStream());
			//fIn.close();
		} catch (Exception ex) {
			ex.printStackTrace();
		}
		finally{
       	 if(wb != null){
       		 setReportResponse(response, "EDP_AS400_MainList72.xlsm");
             wb.write(response.getOutputStream());
             fIn.close();
             response.getOutputStream().close(); 
       	 }
       }
	}
	
	public void export_EDPRPList(HttpServletRequest request,
			HttpServletResponse response, ArrayList listDataExport
	) throws ServletException, IOException {
		FileInputStream fIn = null;
        Workbook wb = null; 
        Hashtable hashtable = null;
		try{			
			String excelFilePath = sReportFullPath + "\\EDP_RP_MainList72.xlsm";
            
           //Khai bao cac object can thiet cho excel
    		fIn = new FileInputStream(excelFilePath);
    		PoiUtilsXS baseRP = new PoiUtilsXS();
    		InputStream ps = new FileInputStream(excelFilePath);
    		wb = new XSSFWorkbook(ps);
    		Cell hc;
    		Row hr = null;
  
    		//s0: template sheet
    		Sheet s0 = wb.getSheetAt(0);
    		
    		wb.createSheet();
    		Sheet s1 = wb.getSheetAt(wb.getNumberOfSheets()-1);
            wb.setSheetName(wb.getNumberOfSheets()-1, "VNM Sheet New");
    		
            //Header
            baseRP.copyRows(s0, s1, 0, 1, 0);
            
            String strFormula1 = s0.getRow(2).getCell(23).getStringCellValue();
            String strFormula2 = s0.getRow(2).getCell(24).getStringCellValue();
            String strFormula3 = s0.getRow(2).getCell(25).getStringCellValue();
            String strFormula4 = s0.getRow(2).getCell(26).getStringCellValue();
            
            String strNewFormula1, strNewFormula2, strNewFormula3, strNewFormula4, strNewFormula5;
            
    		int iCurrentRow=1;
			for (int i=0;i<listDataExport.size();i++) {
				hashtable = (Hashtable)listDataExport.get(i);
				baseRP.copySingleRow(wb, s0, s1, 2, iCurrentRow, true);
				
				hr = s1.getRow(iCurrentRow);
				if(hr==null){
					hr=s1.createRow(iCurrentRow);
				}
				
				hc = hr.getCell(0);
				if(hc==null){
					hc = hr.createCell(0);
				}
				hc.setCellValue(i+1);
				
				hc = hr.getCell(1);
				if(hc==null){
					hc = hr.createCell(1);
				}
				hc.setCellValue((String)hashtable.get("F1_SeqNo"));
				
				hc = hr.getCell(2);
				if(hc==null){
					hc = hr.createCell(2);
				}
				hc.setCellValue((String)hashtable.get("RequiredType"));
				
				hc = hr.getCell(3);
				if(hc==null){
					hc = hr.createCell(3);
				}
				hc.setCellValue((String)hashtable.get("F1_DeviceName"));
				
				hc = hr.getCell(4);
				if(hc==null){
					hc = hr.createCell(4);
				}
				hc.setCellValue((String)hashtable.get("F1_ApplyUser"));
				
				hc = hr.getCell(5);
				if(hc==null){
					hc = hr.createCell(5);
				}
				hc.setCellValue((String)hashtable.get("F1_DeptCode"));
				
				hc = hr.getCell(6);
				if(hc==null){
					hc = hr.createCell(6);
				}
				hc.setCellValue((String)hashtable.get("F1_ApproveDate"));
				
				hc = hr.getCell(7);
				if(hc==null){
					hc = hr.createCell(7);
				}
				hc.setCellValue((String)hashtable.get("F1_ApproveName"));
				
				hc = hr.getCell(8);
				if(hc==null){
					hc = hr.createCell(8);
				}
				hc.setCellValue((String)hashtable.get("ResponseType"));
				
				hc = hr.getCell(9);
				if(hc==null){
					hc = hr.createCell(9);
				}
				hc.setCellValue((String)hashtable.get("F1_NeedDate"));
				
				hc = hr.getCell(10);
				if(hc==null){
					hc = hr.createCell(10);
				}
				hc.setCellValue((String)hashtable.get("F2_ReceiveDate"));
				
				hc = hr.getCell(11);
				if(hc==null){
					hc = hr.createCell(11);
				}
				hc.setCellValue((String)hashtable.get("F2_PersonInChargeName"));
				
				hc = hr.getCell(12);
				if(hc==null){
					hc = hr.createCell(12);
				}
				hc.setCellValue((String)hashtable.get("F2_GiveSolConfDate"));
				
				hc = hr.getCell(13);
				if(hc==null){
					hc = hr.createCell(13);
				}
				hc.setCellValue((String)hashtable.get("F2_GiveSolConfName"));
				
				hc = hr.getCell(14);
				if(hc==null){
					hc = hr.createCell(14);
				}
				hc.setCellValue((String)hashtable.get("EDPStatus"));
				
				hc = hr.getCell(15);
				if(hc==null){
					hc = hr.createCell(15);
				}
				hc.setCellValue((String)hashtable.get("F2_EstimateDate"));
				
				hc = hr.getCell(16);
				if(hc==null){
					hc = hr.createCell(16);
				}
				hc.setCellValue((String)hashtable.get("F2_ResponseDate"));
				
				hc = hr.getCell(17);
				if(hc==null){
					hc = hr.createCell(17);
				}
				hc.setCellValue((String)hashtable.get("F2_ResponseConfDate"));
				
				hc = hr.getCell(18);
				if(hc==null){
					hc = hr.createCell(18);
				}
				hc.setCellValue((String)hashtable.get("EvalRankType"));
				
				hc = hr.getCell(19);
				if(hc==null){
					hc = hr.createCell(19);
				}
				hc.setCellValue((String)hashtable.get("F3_EvalDate"));
				
				hc = hr.getCell(20);
				if(hc==null){
					hc = hr.createCell(20);
				}
				hc.setCellValue((String)hashtable.get("F3_EvalName"));
				
				hc = hr.getCell(21);
				if(hc==null){
					hc = hr.createCell(21);
				}
				hc.setCellValue((String)hashtable.get("F3_EDPFinDate"));
				
				hc = hr.getCell(22);
				if(hc==null){
					hc = hr.createCell(22);
				}
				hc.setCellValue((String)hashtable.get("F3_EDPFinConfDate"));
				
				
				
				strNewFormula1 = strFormula1.replaceAll("#", "" + (iCurrentRow+1));
				strNewFormula2 = strFormula2.replaceAll("#", "" + (iCurrentRow+1));
				strNewFormula3 = strFormula3.replaceAll("#", "" + (iCurrentRow+1));
				strNewFormula4 = strFormula4.replaceAll("#", "" + (iCurrentRow+1));
				
				hc = hr.getCell(23);
				if(hc==null){
					hc = hr.createCell(23);
				}
				hc.setCellFormula(strNewFormula1);
				
				hc = hr.getCell(24);
				if(hc==null){
					hc = hr.createCell(24);
				}
				hc.setCellFormula(strNewFormula2);
				
				hc = hr.getCell(25);
				if(hc==null){
					hc = hr.createCell(25);
				}
				hc.setCellFormula(strNewFormula3);
				
				hc = hr.getCell(26);
				if(hc==null){
					hc = hr.createCell(26);
				}
				hc.setCellFormula(strNewFormula4);
					
				iCurrentRow++;
			}
			
			 //Delete template sheet
            if (wb.getNumberOfSheets() > 1) {
            	wb.removeSheetAt(0);
            	wb.getSheetAt(1).setSelected(true);
            	wb.setSheetName(1, "VNM Sheet");
            }
			
			//setReportResponse(response, "EDP_AS400_MainList72.xlsm");
			//wb.write(response.getOutputStream());
			//fIn.close();
		} catch (Exception ex) {
			ex.printStackTrace();
		}
		finally{
       	 if(wb != null){
       		 setReportResponse(response, "EDP_RP_MainList72.xlsm");
             wb.write(response.getOutputStream());
             fIn.close();
             response.getOutputStream().close(); 
       	 }
       }
	}
	
	//post: 5019
	public void showErrorList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			listParam.add(new ObjectParam("@sActionType", "String", "S34"));
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sNodeId", "String", ""));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sUserDataId", "String", ""));
			listParam.add(new ObjectParam("@sSystemMatterId", "String", ""));
			
			//Thiet lap cac thong so truyen vao
			iPacket.setProcedure("WF72.uspVNM_EDP_CM_Get");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//Danh sach nv phong EDP
			request.setAttribute("listError", listRecords);
			
			//re-show page
			showJSP(request, response, "vnmwfjsp/EDP_CommonErrorList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5020
	public void showScheduleForm(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			
			/****************************/
			//Lay chi tiet lich lam viec
			iPacket = setScheduleForm(request, response, "S01");
			
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			ArrayList listSchedueDetail = (ArrayList)oPacket.getListData();
			request.setAttribute("ScheduleDetailList", listSchedueDetail);
			
			/****************************/
			//Lay danh sach email to
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			
			iPacket = setScheduleForm(request, response, "S02");
			
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			ArrayList listToEmail = (ArrayList)oPacket.getListData();
			request.setAttribute("ToEmailList", listToEmail);
			
			/****************************/
			//Lay danh sach email cc
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			
			iPacket = setScheduleForm(request, response, "S03");
			
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			ArrayList listCcEmail = (ArrayList)oPacket.getListData();
			request.setAttribute("CcEmailList", listCcEmail);
			
			/****************************/
			//Lay danh sach phan loai
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			
			iPacket = setScheduleForm(request, response, "S04");
			
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			ArrayList listScheduleType = (ArrayList)oPacket.getListData();
			request.setAttribute("ScheduleTypeList", listScheduleType);
			
			showJSP(request, response, "vnmjsp/EDP_SCH_ScheduleAdding");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5021
	public void saveScheduleForm(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			
			iPacket = setScheduleForm(request, response, "SAV");
	
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5022
	public void copyScheduleForm(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			
			iPacket = setScheduleForm(request, response, "COPY");
	
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5023
	public void delScheduleForm(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			
			iPacket = setScheduleForm(request, response, "DEL");
	
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.deleteDB();
			
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	private DataPacket setScheduleForm(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			//Set input params
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			
			listParam.add(new ObjectParam("@iScheduleId", "int", request.getParameter("hedtScheduleId")));
			listParam.add(new ObjectParam("@sTitle", "String", request.getParameter("edtTitle")));
			listParam.add(new ObjectParam("@sScheduleDate", "String", request.getParameter("edtScheduleDate")));
			listParam.add(new ObjectParam("@sBeginEmailDate", "String", request.getParameter("edtBeginEmailDate")));
			listParam.add(new ObjectParam("@iRepeatStatus", "int", request.getParameter("edtRepeatStatus")));
			listParam.add(new ObjectParam("@iViewStatus", "int", request.getParameter("edtViewStatus")));
			listParam.add(new ObjectParam("@iPriorityStatus", "int", request.getParameter("edtPriorityStatus")));
			listParam.add(new ObjectParam("@sScheduleContent", "String", request.getParameter("txtScheduleContent")));
			
			listParam.add(new ObjectParam("@sToMailList", "String", request.getParameter("hedtToMailList")));
			listParam.add(new ObjectParam("@sCcMaliList", "String", request.getParameter("hedtCcMaliList")));
			
			listParam.add(new ObjectParam("@iScheduleType", "int", request.getParameter("cboScheduleType")));
			
			iPacket.setProcedure("EDP.uspSHC_Schedule_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//get: 7
	public void getAjaxEmail(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecord = new ArrayList();
		
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sActionType", "String", "S01"));
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
	
			listParam.add(new ObjectParam("@sKEYWORDS", "String", request.getParameter("term")));
			iPacket.setProcedure("EDP.uspSHC_Email_Get");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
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
					String strName = (String)hashtable.get("EmpName");            
					arrayObj.add(strName);
				}     
			}
		
			out.println(arrayObj.toString());        
			out.close();
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5024
	public void showScheduleSearchForm(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			listParam.add(new ObjectParam("@sActionType", "String", "S01"));
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			
			listParam.add(new ObjectParam("@sSearchDeptCode", "String", request.getParameter("cboDeptCode")));
			listParam.add(new ObjectParam("@sFromCreateDate", "String", request.getParameter("edtFromCreateDate")));
			listParam.add(new ObjectParam("@sToCreateDate", "String", request.getParameter("edtToCreateDate")));
			listParam.add(new ObjectParam("@sFromScheduleDate", "String", request.getParameter("edtFromScheduleDate")));
			listParam.add(new ObjectParam("@sToScheduleDate", "String", request.getParameter("edtToScheduleDate")));
			listParam.add(new ObjectParam("@sToName", "String", request.getParameter("edtToName")));
			listParam.add(new ObjectParam("@sCcName", "String", request.getParameter("edtCcName")));
			listParam.add(new ObjectParam("@sCreateName", "String", request.getParameter("edtCreateName")));
			listParam.add(new ObjectParam("@sTitle", "String", request.getParameter("edtSrcTitle")));
			listParam.add(new ObjectParam("@iStatus", "int", request.getParameter("cboStatus")));
			
			listParam.add(new ObjectParam("@iScheduleType", "int", request.getParameter("cboSrcScheduleType")));
			
			listParam.add(new ObjectParam("@iOffset", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"), 1) + ""));
			
			//Thiet lap cac thong so truyen vao
			iPacket.setProcedure("EDP.uspSHC_Schedule_Search");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//Danh sach nv phong EDP
			request.setAttribute("listSchedule", listRecords);
			
			//------------------
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listParam = new ArrayList();
			listRecords = new ArrayList();
			//Input object
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", "en"));	
			iPacket.setProcedure("uspVNM_HR_EDU_Department_Get");
			iPacket.setInputParam(listParam);
			//Cal store
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//DS phong ban
			request.setAttribute("listDepartment", listRecords);
			
			/****************************/
			//Lay danh sach phan loai
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			
			iPacket = setScheduleForm(request, response, "S04");
			
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			ArrayList listScheduleType = (ArrayList)oPacket.getListData();
			request.setAttribute("ScheduleTypeList", listScheduleType);
			
			//re-show page
			showJSP(request, response, "vnmjsp/EDP_SCH_ScheduleSearch");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get 8
	public void showStandartItemList(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listStandardGroup = new ArrayList();
			
			iPacket = setStandardItem(request, response, "S02");
			
			//Cal store
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listStandardGroup = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("ListStandardGroup", listStandardGroup);
			//re-show page
			showJSP(request, response, "vnmwfjsp/EDP_PU_V2_StandardItemList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	private DataPacket setStandardItem(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			//Set input params
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			
			listParam.add(new ObjectParam("@sFormDeptCode", "String", request.getParameter("sFormDeptCode")));
			listParam.add(new ObjectParam("@sStandardId", "int", request.getParameter("hedtStandardId")));
			listParam.add(new ObjectParam("@sStandardGroupId", "int", request.getParameter("cboStandardGroupId")));

			iPacket.setProcedure("WF72.uspVNM_EDP_Purchase_V2_ItemList");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//get: 5025
	public void showStandardItemInput(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			
			ArrayList listStandardGroup = new ArrayList();
			
			iPacket = setStandardItemInput(request, response, "S01");
			
			//Cal store
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listStandardGroup = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("ListStandardGroup", listStandardGroup);
			/******************************************/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			
			ArrayList listStandardDetail = new ArrayList();
			
			iPacket = setStandardItemInput(request, response, "S02");
			
			//Cal store
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listStandardDetail = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("ListStandardDetail", listStandardDetail);
			
			/******************************************/
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			
			ArrayList listStandardOne = new ArrayList();
			
			iPacket = setStandardItemInput(request, response, "S03");
			
			//Cal store
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listStandardOne = (ArrayList) oPacket.get("RESULT_SET");
			}
			request.setAttribute("ListStandardOne", listStandardOne);
			
			//re-show page
			showJSP(request, response, "vnmwfjsp/EDP_PU_V2_StandardItemInput");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	private DataPacket setStandardItemInput(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			
			//Set input params
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			listParam.add(new ObjectParam("@sUserCode", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			
			listParam.add(new ObjectParam("@sStandardId", "int", request.getParameter("hedtStandardId")));
			listParam.add(new ObjectParam("@sStandardGroupId", "int", request.getParameter("cboStandardGroupId")));
			listParam.add(new ObjectParam("@sStandardContentVN", "String", request.getParameter("edtStandardNameVN")));
			listParam.add(new ObjectParam("@sStandardContentJP", "String", request.getParameter("edtStandardNameJP")));
			listParam.add(new ObjectParam("@iOrderNo", "int", request.getParameter("edtOrderNo")));
			
			listParam.add(new ObjectParam("@sSrStandardGroupId", "int", request.getParameter("cboSrStandardGroupId")));
			listParam.add(new ObjectParam("@sSrStandardContentVN", "String", request.getParameter("edtSrStandardNameVN")));
			listParam.add(new ObjectParam("@sSrStandardContentJP", "String", request.getParameter("edtSrStandardNameJP")));
			listParam.add(new ObjectParam("@iSrOrderNo", "int", request.getParameter("edtSrOrderNo")));
			
			listParam.add(new ObjectParam("@iOFFSET", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"),1) + ""));

			iPacket.setProcedure("WF72.uspVNM_EDP_Purchase_V2_ItemList_Exc");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//post: 5026
	public void saveStandardItemInput(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			
			iPacket = setStandardItemInput(request, response, "SAVE");
	
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5027
	public void delStandardItemInput(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			
			iPacket = setStandardItemInput(request, response, "DEL");
	
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.deleteDB();
			
			request.setAttribute("oPacket", oPacket);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 5029
	public void showMap(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException {
		try{
			showJSP(request, response, "vdmgajsp/GA_PU_Report");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//vdm
	
	//get: 9
	public void vdm_showESignPreview(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try {
			String sYear = String.valueOf(StringUtils.getCurrentYear());
			String iFileId = request.getParameter("iFileId");
			String iDocCode = request.getParameter("iDocCode");
			int iClassify = StringUtils.stringToInt(request.getParameter("iClassify"));
			int iPageFrom = StringUtils.stringToInt(request.getParameter("iPageFrom"));
			int iPageTo = StringUtils.stringToInt(request.getParameter("iPageTo"));
			
			String inputFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" + 
				File.separator + "securityfile" + File.separator + iFileId + ".pdf";
			
			String outputFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator 
				+ "esign" + File.separator + "review" + File.separator + iFileId + ".pdf";
				
			OutputStream fos = new FileOutputStream(new File(outputFilePath));
			 
			PdfReader pdfReader = new PdfReader(inputFilePath);
			PdfStamper pdfStamper = new PdfStamper(pdfReader, fos);
			
			//pdfStamper.setEncryption("pwd123".getBytes(), "cp123".getBytes(),PdfWriter.ALLOW_COPY, PdfWriter.ENCRYPTION_AES_256);
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
		
			iPacket = vdm_eSign_Get(request, response, "S10", "", iDocCode, "", "");
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			int x = 0;
			if(listRecords != null){
				Hashtable hashtable;
				for(int i=0; i<listRecords.size(); i++) {
					hashtable = (Hashtable)listRecords.get(i);
					int iCx = StringUtils.stringToInt((String)hashtable.get("CoordinatesX"));
					int iCy = StringUtils.stringToInt((String)hashtable.get("CoordinatesY"));
					
					//Ky trang dau
					if(iClassify == 1){
						PdfContentByte pdfContentByte = pdfStamper.getOverContent(1);
						vdm_createSeal(pdfContentByte, iCx, iCy, 18, "ESIGN", "HERE");
					} 
					//Ky trang cuoi
					else if(iClassify == 2){
						PdfContentByte pdfContentByte = pdfStamper.getOverContent(pdfReader.getNumberOfPages());
						vdm_createSeal(pdfContentByte, iCx, iCy, 18, "ESIGN", "HERE");
					} 
					//Ky lap lai moi trang
					else if(iClassify == 3){
						 for (int j = 1; j <= pdfReader.getNumberOfPages(); j++) {
							 PdfContentByte pdfContentByte = pdfStamper.getOverContent(j);
							 vdm_createSeal(pdfContentByte, iCx, iCy, 18, "ESIGN", "HERE");
						 }
					}
					//Ky trang tu chon (Tu trang - den trang)
					else if(iClassify == 4){
						if(iPageFrom == 0){
							iPageFrom = 1;
						}
						if(iPageTo > pdfReader.getNumberOfPages()){
							iPageTo = pdfReader.getNumberOfPages();
						}
						for (int j = iPageFrom; j <= iPageTo; j++) {
							 PdfContentByte pdfContentByte = pdfStamper.getOverContent(j);
							 vdm_createSeal(pdfContentByte, iCx, iCy, 18, "ESIGN", "HERE");
						 }
					}
				}
			}
            
            pdfStamper.close();
            pdfReader.close();
            fos.close();
			
			request.setAttribute("iFileId", iFileId);
			//re-show page
			showJSP(request, response, "vdmesignjsp/eSign_Preview");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 10
	public void vdm_getDocumentForDept(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecord = new ArrayList();
			
			iPacket = vdm_eSign_Get(request, response, "S01", request.getParameter("depCode"), "", "", "");
			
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
			
			if (oPacket.size() > 0) {
				listRecord = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			JSONArray arrayObj=new JSONArray();
			String query = request.getParameter("term");        
			//System.out.println("Query: " + query);
			
			if(listRecord != null){
				Hashtable hashtable;
				for(int i=0; i<listRecord.size(); i++) {
					hashtable = (Hashtable)listRecord.get(i);
					String strCode = (String)hashtable.get("DocCode");
					String strName = (String)hashtable.get("DocName");            
					arrayObj.add(strCode+"@"+strName);
					//arrayObj.add(strName);
				}     
			}
			out.println(arrayObj.toString());	
			out.close();
	        
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 11
	public void vdm_getSaveSettings(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecord = new ArrayList();
			
			iPacket = vdm_eSign_Get(request, response, "S08", "", request.getParameter("docCode"), "", "");
			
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
			
			if (oPacket.size() > 0) {
				listRecord = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			JSONArray arrayObj=new JSONArray();
			String query = request.getParameter("term");        
			//System.out.println("Query: " + query);
			
			if(listRecord != null){
				Hashtable hashtable;
				for(int i=0; i<listRecord.size(); i++) {
					hashtable = (Hashtable)listRecord.get(0);
					arrayObj.add((String)hashtable.get("NumberSeal"));
					/*arrayObj.add((String)hashtable.get("SealCode"));
					arrayObj.add((String)hashtable.get("Classify"));
					arrayObj.add((String)hashtable.get("PageFrom"));
					arrayObj.add((String)hashtable.get("PageTo"));
					arrayObj.add((String)hashtable.get("SearchScope"));
					arrayObj.add((String)hashtable.get("UserCodeApp1"));
					arrayObj.add((String)hashtable.get("UserCodeApp2"));
					arrayObj.add((String)hashtable.get("UserCodeApp3"));
					arrayObj.add((String)hashtable.get("UserCodeApp4"));
					arrayObj.add((String)hashtable.get("UserCodeApp5"));
					arrayObj.add((String)hashtable.get("UserCodeApp6"));
					arrayObj.add((String)hashtable.get("UserCodeApp7"));
					arrayObj.add((String)hashtable.get("UserCodeApp8"));
					arrayObj.add((String)hashtable.get("UserCodeApp9"));
					arrayObj.add((String)hashtable.get("UserCodeApp10"));
					arrayObj.add((String)hashtable.get("UserCodeApp11"));
					arrayObj.add((String)hashtable.get("UserCodeApp12"));*/
				}     
			}
			out.println(arrayObj.toString());
			//System.out.println("Query: " + arrayObj.toString());
			out.close();
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 12
	public void vdm_showESignDetail(HttpServletRequest request, HttpServletResponse response
	) throws ServletException, IOException {
		try {
			String sDocCodeSeq = request.getParameter("DocSeqNo");
			
			request.setAttribute("strUserCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString());
			request.setAttribute("strLocalCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString());
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			
			iPacket = vdm_eSign_Get(request, response, "S09", "", "", request.getParameter("DocSeqNo"), "");
			
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//DS phong ban
			request.setAttribute("listContent", listRecords);
			
			//re-show page
			showJSP(request, response, "vdmesignjsp/eSign_Detail");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 13
	public void vdm_getDocumentPDF(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecord = new ArrayList();
			
			iPacket = vdm_eSign_Get(request, response, "S09", "", "", request.getParameter("DocSeqNo"), "");
			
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
			
			if (oPacket.size() > 0) {
				listRecord = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			JSONArray arrayObj=new JSONArray();
			String query = request.getParameter("term");        
			//System.out.println("Query: " + query);
			
			if(listRecord != null){
				Hashtable hashtable;
				for(int i=0; i<listRecord.size(); i++) {
					hashtable = (Hashtable)listRecord.get(i);
					String strDocSeqNo = (String)hashtable.get("DocSeqNo");
					String strDocFileId = (String)hashtable.get("DocFileId");       
					arrayObj.add(strDocSeqNo);
					arrayObj.add(strDocFileId);
				}     
			}
			out.println(arrayObj.toString());	
			out.close();
	        
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 14
	public void vdm_eSign_ShowFlowHistory(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			String sDocCodeSeq = request.getParameter("DocSeqNo");
			
			request.setAttribute("strUserCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString());
			request.setAttribute("strLocalCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString());
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			
			iPacket = vdm_eSign_Get(request, response, "S17", "", "", request.getParameter("DocSeqNo"), "");
			
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//DS lich su ky duyet
			request.setAttribute("listFlowHistory", listRecords);
			
			iPacket = vdm_eSign_Get(request, response, "S20", "", "", request.getParameter("DocSeqNo"), "");
			
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//DS lich su ky duyet
			request.setAttribute("listFlowApproval", listRecords);
				
			showJSP(request, response, "vdmesignjsp/eSign_FlowHistory");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 15
	public void vdm_eSign_ShowFlowApproval(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			String sDocCodeSeq = request.getParameter("DocSeqNo");
			
			request.setAttribute("strUserCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString());
			request.setAttribute("strLocalCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString());
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			
			iPacket = vdm_eSign_Get(request, response, "S17", "", "", request.getParameter("DocSeqNo"), "");
			
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			//DS phong ban
			request.setAttribute("listContent", listRecords);
				
			showJSP(request, response, "vdmesignjsp/eSign_FlowApproval");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 16
	public void vdm_eSgin_getUserIntra_Mart(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecord = new ArrayList();
		
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sDeptCode", "String", request.getParameter("hedtDeptCode")));
			listParam.add(new ObjectParam("@sUserCode", "String", request.getParameter("sEmpCode")));
			iPacket.setProcedure("uspVDM_EDP_Get_UserIM");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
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
			String query = request.getParameter("term");
			//System.out.println("Query: " + query);
			
			if(listRecord != null){
				Hashtable hashtable;
				for(int i=0; i<listRecord.size(); i++) {
					hashtable = (Hashtable)listRecord.get(i);
					String strName = (String)hashtable.get("user_name");
					String strCode = (String)hashtable.get("user_cd");
					arrayObj.add(strCode+'@'+strName);
				}     
			}
			out.println(arrayObj.toString());
			out.close();
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//get: 17
	//Lay ms nhan vien theo phan quyen
	public void vdm_eSign_getEmpInfo(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecord = new ArrayList();
		
			//Thiet lap cac thong so truyen vao
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sDeptCode", "String", request.getParameter("hedtDeptCode")));
			listParam.add(new ObjectParam("@sUserCode", "String", request.getParameter("sEmpCode")));
			iPacket.setProcedure("uspVDM_EDP_Get_UserIM");
			iPacket.setInputParam(listParam);
			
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
	        myObj.add("empInfo", jsonObj);
	        
	        out.println(myObj.toString());
	        out.close();			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6000
	public void vdm_eSign_ShowAppply(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException {
		try {
			showJSP(request, response, "vdmesignjsp/eSign_Apply");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//Get eSign
	private DataPacket vdm_eSign_Get(HttpServletRequest request, HttpServletResponse response, 
		String strAction, String strDepCode, String strDocCode, String strDocSeqNo, String strStatusDoc){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sAction", "String", strAction));
			listParam.add(new ObjectParam("@sDepCode", "String", strDepCode));
			listParam.add(new ObjectParam("@sDocCode", "String", strDocCode));
			listParam.add(new ObjectParam("@sDocSeqNo", "String", strDocSeqNo));
			iPacket.setProcedure("uspVDM_EDP_ESIGN_Get");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//Save Sign
	private DataPacket vdm_eSign_Save(HttpServletRequest request,
			HttpServletResponse response, String strAction){
		DataPacket iPacket = new DataPacket();
		try{
			ArrayList<ObjectParam> listParam = new ArrayList<ObjectParam>();
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", strAction));
			listParam.add(new ObjectParam("@sDocCode", "String", request.getParameter("cboDocList")));
			listParam.add(new ObjectParam("@sDocSeqNo", "String", request.getParameter("hedtDocSeqNo")));
			listParam.add(new ObjectParam("@sTitle", "String", request.getParameter("edtTitle")));
			listParam.add(new ObjectParam("@sAutonomyCode", "String", request.getParameter("edtAutonomyCode")));
			listParam.add(new ObjectParam("@sDesiredDate", "String", request.getParameter("edtDesiredDate")));
			listParam.add(new ObjectParam("@iClassify", "String", request.getParameter("cboClassify")));
			listParam.add(new ObjectParam("@iPageFrom", "String", request.getParameter("edtPageFrom")));
			listParam.add(new ObjectParam("@iPageTo", "String", request.getParameter("edtPageTo")));
			listParam.add(new ObjectParam("@iSearchScope", "String", request.getParameter("cboSearchScope")));
			listParam.add(new ObjectParam("@iPrioprity", "String", request.getParameter("cboPrioprity")));
			listParam.add(new ObjectParam("@sRemark", "String", request.getParameter("txtRemark")));
			listParam.add(new ObjectParam("@iSealCode", "String", request.getParameter("cboSealList")));
			listParam.add(new ObjectParam("@sDocFileId", "String", request.getParameter("hedtDocFileId")));
			listParam.add(new ObjectParam("@sAttachedFilesId1", "String", request.getParameter("hedtAttFileId1")));
			listParam.add(new ObjectParam("@sAttachedFilesId2", "String", request.getParameter("hedtAttFileId2")));
			listParam.add(new ObjectParam("@sAttachedFilesId3", "String", request.getParameter("hedtAttFileId3")));
			listParam.add(new ObjectParam("@sAttachedFilesId4", "String", request.getParameter("hedtAttFileId4")));
			listParam.add(new ObjectParam("@sAttachedFilesId5", "String", request.getParameter("hedtAttFileId5")));
			listParam.add(new ObjectParam("@hedtAssUserCodeList", "String", request.getParameter("hedtAssUserCodeList")));
			iPacket.setProcedure("uspVDM_EDP_ESIGN_Save");
			iPacket.setInputParam(listParam);
		}
		catch(Exception ex){
			ex.printStackTrace();
		}
		return iPacket;
	}
	
	//post: 6001
	public void vdm_eSign_Apply(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			int iFileId = StringUtils.stringToInt(request.getParameter("hedtDocFileId"));
			
        	File f1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
				+ File.separator + "securityfile" + File.separator + iFileId + ".pdf");
			
        	if(f1.exists()){
        		DataPacket iPacket = new DataPacket();
    			DataPacket oPacket = new DataPacket();
    			ArrayList listRecords = new ArrayList();
    			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
    			iPacket = vdm_eSign_Save(request, response, "S01");
    			//Call BO, get data
    			comBO = new SQLStandardDBCaller();
    			comBO.setComDAO(iPacket);
    			oPacket = (DataPacket) comBO.saveDB();
    			int iOut=0;
    			String strErrMsg="";
    			if (oPacket != null) {
    				iOut = oPacket.getIOut();
    				strErrMsg = oPacket.getErrMess();
    				//Thanh cong: iOut = 100
    				if (iOut>0) {
    					//Lấy mã số quản lý hệ thống
    					String strDocSeqNo = strErrMsg;
    					
    					//Lấy lên thông tin đơn
    					iPacket = new DataPacket();
    					oPacket = new DataPacket();
    					listRecords = new ArrayList();
    					iPacket = vdm_eSign_Get(request, response, "S18", "", "", strDocSeqNo, "");
    					//Call BO, get data
    					comBO = new SQLStandardDBCaller();
    					comBO.setComDAO(iPacket);
    					oPacket = (DataPacket) comBO.getListFromDB();
    					
    					if (oPacket.size() > 0) {
    						listRecords = (ArrayList) oPacket.get("RESULT_SET");
    						Hashtable hashtable = (Hashtable)listRecords.get(0);

    						iFileId = StringUtils.stringToInt((String)hashtable.get("DocFileId"));
    						String strActionId = (String)hashtable.get("ActionId");
    						
    						File f2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
    								+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + strActionId);
    						
    						//Copy van ban chinh tu security -> temp
    						//Kiểm tra có file thì mới copy
    						if(f1.exists()){
    							FileUtils.copyFileToDirectory(f1, f2);
    							
    							//Copy văn bản đính kèm
    							for(int i=1; i<6; i++){
    								int iAttFileId = StringUtils.stringToInt((String)hashtable.get("AttachedFilesId"+i));
    								
    					        	File fAtt1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
    									+ File.separator + "securityfile" + File.separator + iAttFileId + ".pdf");
    					        	
    								File fAtt2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
    									+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + "attachment");
    								
    								//Kiểm tra có file thì mới copy
    								if(fAtt1.exists()){
    									FileUtils.copyFileToDirectory(fAtt1, fAtt2);
    								}
    							}
    							
    							int iCx = StringUtils.stringToInt((String)hashtable.get("CoordinatesX"));
    							int iCy = StringUtils.stringToInt((String)hashtable.get("CoordinatesY"));
    							
    							String strAppDate = (String)hashtable.get("ApprovalDate");
    							int iClassify = StringUtils.stringToInt((String)hashtable.get("Classify"));
    							int iPageFrom = StringUtils.stringToInt((String)hashtable.get("PageFrom"));
    							int iPageTo = StringUtils.stringToInt((String)hashtable.get("PageTo"));
    							
    							//Gạch chép ô trống
    							String strEmptyList = (String)hashtable.get("EmptyList");
    							
    							//Ten viet tat phong ban nguoi duyet
    							String strDeptShort = request.getParameter("hedtDeptShort");
    							//Ten nguoi duyet
    							String[] arrayUserName = request.getParameter("hedtUserName").split(" ");
    							String strUserName = arrayUserName[0];
    							String strUserCode ="";
    							if (arrayUserName.length > 1){
    								strUserCode = arrayUserName[1];
    							}
    							//Dau ca nhan
    							int iSeal = StringUtils.stringToInt((String)request.getParameter("cboSealList"));
    							String strLocaId = AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString();
    							//Ky dau moc
    							vdm_eSign_SealDocument(strDocSeqNo, strActionId, iCx, iCy, strDeptShort, strAppDate, 
    								strUserName, strUserCode, iFileId, iSeal, iClassify, iPageFrom, iPageTo, false, "",
    								0, 0, 0, 0, 0, 0, 0, 0, "", strEmptyList, strLocaId);
    						}
    						else{
    							request.setAttribute("strError", "Error: Apply failed. Please contact administrator!");
    						}
    					}
    				}
    				else{
    					request.setAttribute("strError", strErrMsg);
    				}
    			}
        	}else{
				request.setAttribute("strError", "Error: Apply failed. Please contact administrator!");
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6002
	public void vdm_eSign_Approval(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			//Kiểm tra error systrem
			boolean bErrorSystem = true;
			//Thu muc dong dau
			String strNodeFrom;
			//Toa do nguoi duyet
			int iCx;
			int iCy;
			//Ten viet tat phong ban nguoi duyet
			String strDeptShort = request.getParameter("hedtDeptShort");
			//Ngay duyet don
			String strAppDate;
			//Ten nguoi duyet
			String[] arrayUserName = request.getParameter("hedtUserName").split(" ");
			String strUserName = arrayUserName[0];
			String strUserCode ="";
			if (arrayUserName.length > 1){
				strUserCode = arrayUserName[1];
			}
			//Ma van ban chinh
			int iFileId;
			//Dau ca nhan
			int iSeal = StringUtils.stringToInt((String)request.getParameter("cboSealList"));
			//Phan loai hinh thuc ky
			int iClassify;
			//Ky tu trang
			int iPageFrom;
			//Ky den trang
			int iPageTo;
			String strEmptyList;
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			
			String strDocSeqNo = (String)request.getParameter("hedtDocSeqNo");
			
			//Lấy lên thông tin đơn
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listRecords = new ArrayList();
			iPacket = vdm_eSign_Get(request, response, "S18", "", "", strDocSeqNo, "");
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
				Hashtable hashtable = (Hashtable)listRecords.get(0);
				
				//Kiểm tra có được duyệt hoặc tái phát hành
				int iCheck_Approval = StringUtils.stringToInt((String)hashtable.get("CHECK_APPROVAL_RETURN"));
				if(iCheck_Approval == 1){
					String strNodeId = (String)hashtable.get("NodeId");
					
					//Tái phát hành
					if(strNodeId.equals("edp_eSign_app0")){
						iFileId = StringUtils.stringToInt(request.getParameter("hedtDocFileId"));
						
						File f1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
							+ File.separator + "securityfile" + File.separator + iFileId + ".pdf");
						
						if(f1.exists()){
							iPacket = vdm_eSign_Save(request, response, "S02");
							//Call BO, get data
							comBO = new SQLStandardDBCaller();
							comBO.setComDAO(iPacket);
							oPacket = (DataPacket) comBO.saveDB();
							int iOut=0;
							String strErrMsg="";
							if(oPacket != null){
								iOut = oPacket.getIOut();
								strErrMsg = oPacket.getErrMess();
								//Thanh cong: iOut = 100
								if(iOut>0){
									//Lấy lên thông tin đơn
									iPacket = new DataPacket();
									oPacket = new DataPacket();
									listRecords = new ArrayList();
									iPacket = vdm_eSign_Get(request, response, "S18", "", "", strDocSeqNo, "");
									//Call BO, get data
									comBO = new SQLStandardDBCaller();
									comBO.setComDAO(iPacket);
									oPacket = (DataPacket) comBO.getListFromDB();
									
									if (oPacket.size() > 0) {
										listRecords = (ArrayList) oPacket.get("RESULT_SET");
										hashtable = (Hashtable)listRecords.get(0);
								
										iFileId = StringUtils.stringToInt((String)hashtable.get("DocFileId"));
							        	
										File f2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
											+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + strNodeId);
										
										//Copy văn bản chính từ security -> temp
										//Kiểm tra có file thì mới copy
										if(f1.exists()){
											FileUtils.copyFileToDirectory(f1, f2);
											
											//Copy văn bản đính kèm
											for(int i=1; i<6; i++){
												int iAttFileId = StringUtils.stringToInt((String)hashtable.get("AttachedFilesId"+i));
												
									        	File fAtt1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
													+ File.separator + "securityfile" + File.separator + iAttFileId + ".pdf");
									        	
												File fAtt2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
													+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + "attachment");
												
												//Kiểm tra có file thì mới copy
												if(fAtt1.exists()){
													FileUtils.copyFileToDirectory(fAtt1, fAtt2);
												}
											}
											
											//Toa do nguoi duyet
											iCx = StringUtils.stringToInt((String)hashtable.get("CoordinatesX"));
											iCy = StringUtils.stringToInt((String)hashtable.get("CoordinatesY"));
											
											//Ngay duyet don
											strAppDate = (String)hashtable.get("ApprovalDate");
											//Phan loai hinh thuc ky
											iClassify = StringUtils.stringToInt((String)hashtable.get("Classify"));
											//Ky tu trang
											iPageFrom = StringUtils.stringToInt((String)hashtable.get("PageFrom"));
											//Ky den trang
											iPageTo = StringUtils.stringToInt((String)hashtable.get("PageTo"));
											//Toa do gach cheo o trong
											strEmptyList = (String)hashtable.get("EmptyList");
											
											String strLocaId = AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString();
											//Ky dau moc
											vdm_eSign_SealDocument(strDocSeqNo, strNodeId, iCx, iCy, strDeptShort, strAppDate, 
												strUserName, strUserCode, iFileId, iSeal, iClassify, iPageFrom, iPageTo, false, "",
												0, 0, 0, 0, 0, 0, 0, 0, "", strEmptyList, strLocaId);
										}
										else{
											request.setAttribute("strError", "Error: Apply failed. Please contact administrator!");
										}
									}
								}else{
									request.setAttribute("strError", strErrMsg);
								}
							}
						}
						else{
							request.setAttribute("strError", "Error: Apply failed. Please contact administrator!");
						}
					}
					//Duyệt đơn
					else{
						iFileId = StringUtils.stringToInt((String)hashtable.get("DocFileId"));
						
						File f1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
							+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + iFileId + ".pdf");
						
						File f2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
							+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + strNodeId);
						
						//Kiểm tra có file thì mới copy
						if(f1.exists()){
							FileUtils.copyFileToDirectory(f1, f2);
							
							iPacket = vdm_eSign_Save(request, response, "S02");
							//Call BO, get data
							comBO = new SQLStandardDBCaller();
							comBO.setComDAO(iPacket);
							oPacket = (DataPacket) comBO.saveDB();
							int iOut=0;
							String strErrMsg="";
							if(oPacket != null){
								iOut = oPacket.getIOut();
								strErrMsg = oPacket.getErrMess();
								//Thanh cong: iOut = 100
								if(iOut>0){
									//Lấy lên thông tin đơn
									iPacket = new DataPacket();
									oPacket = new DataPacket();
									listRecords = new ArrayList();
									iPacket = vdm_eSign_Get(request, response, "S18", "", "", strDocSeqNo, "");
									//Call BO, get data
									comBO = new SQLStandardDBCaller();
									comBO.setComDAO(iPacket);
									oPacket = (DataPacket) comBO.getListFromDB();
									
									if (oPacket.size() > 0) {
										listRecords = (ArrayList) oPacket.get("RESULT_SET");
										hashtable = (Hashtable)listRecords.get(0);
										
										strNodeId = (String)hashtable.get("NodeId");
										
										Boolean bClose = false;
										//Toa do nguoi duyet
										iCx = StringUtils.stringToInt((String)hashtable.get("CoordinatesX"));
										iCy = StringUtils.stringToInt((String)hashtable.get("CoordinatesY"));
										//Ngay duyet don
										strAppDate = (String)hashtable.get("ApprovalDate");
										//Phan loai hinh thuc ky
										iClassify = StringUtils.stringToInt((String)hashtable.get("Classify"));
										//Ky tu trang
										iPageFrom = StringUtils.stringToInt((String)hashtable.get("PageFrom"));
										//Ky den trang
										iPageTo = StringUtils.stringToInt((String)hashtable.get("PageTo"));
										//So tu chu
										String strAutonomyCode = (String)hashtable.get("AutonomyCode");
										//Toa do X ma so quan ly
										int iCoordinatesX_SeqNo = StringUtils.stringToInt((String)hashtable.get("CoordinatesX_SeqNo"));
										//Toa do Y ma so quan ly 
										int iCoordinatesY_SeqNo = StringUtils.stringToInt((String)hashtable.get("CoordinatesY_SeqNo"));
										//Toa do X ma so tu chu
										int iCoordinatesX_AutonomyCode = StringUtils.stringToInt((String)hashtable.get("CoordinatesX_AutonomyCode"));
										//Toa do Y ma so tu 
										int iCoordinatesY_AutonomyCode = StringUtils.stringToInt((String)hashtable.get("CoordinatesY_AutonomyCode"));
										//Toa do X QrCode
										int iCoordinatesX_QrCode = StringUtils.stringToInt((String)hashtable.get("CoordinatesX_QrCode"));
										//Toa do Y QrCode
										int iCoordinatesY_QrCode = StringUtils.stringToInt((String)hashtable.get("CoordinatesY_QrCode"));
										//Rong QrCode
										int iScaleW_QrCode = StringUtils.stringToInt((String)hashtable.get("ScaleW_QrCode"));
										//Cao Y QrCode
										int iScaleH_QrCode = StringUtils.stringToInt((String)hashtable.get("ScaleH_QrCode"));
										
										//Noi dung QRCode: So tu quan ly, So tu chu, Tieu De khong dau, Danh sach phe duyet
										String strQRCodeData = "["+strDocSeqNo +"]["+ strAutonomyCode +"][" + 
											StringUtils.converUnicode((String)hashtable.get("Title")) +"]["+ 
											StringUtils.converUnicode((String)hashtable.get("ApprovedList"))+"]";
	
										//Kiểm tra duyệt bước cuối -> bước hiện tại là đóng đơn
										//Thêm số quản lý, số tự chủ và văn bản chính và văn bản đính kèm
										if(strNodeId.equals("edp_eSign_close")){
											bClose = true;
											/*//Noi dung QRCode: So tu quan ly, So tu chu, Tieu De khong dau, Danh sach phe duyet
											String strQRCodeData = "["+strDocSeqNo +"]["+ strAutonomyCode +"][" + 
												StringUtils.converUnicode((String)hashtable.get("Title")) +"]";*/
											//Văn bản đính kèm
											for(int i=1; i<6; i++){
												int iAttFileId = StringUtils.stringToInt((String)hashtable.get("AttachedFilesId"+i));
												//Kiểm tra có văn bản đính kèm
												if(iAttFileId > 0){
													//Thêm số quản lý, số tự chủ vào văn bản đính kèm
													vdm_eSign_SealAttached(request, response, strDocSeqNo, strAutonomyCode, "attachment", iAttFileId, 
														iCoordinatesX_SeqNo, iCoordinatesY_SeqNo, iCoordinatesX_AutonomyCode, iCoordinatesY_AutonomyCode, 
														iCoordinatesX_QrCode, iCoordinatesY_QrCode, iScaleW_QrCode, iScaleH_QrCode, strQRCodeData);
												}
											}
										}
										
										String strLocaId = AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString();
										//Ky dau moc
										vdm_eSign_SealDocument(strDocSeqNo, (String)hashtable.get("ActionId"), iCx, iCy, strDeptShort, strAppDate, 
											strUserName, strUserCode, iFileId, iSeal, iClassify, iPageFrom, iPageTo, bClose, strAutonomyCode,
											iCoordinatesX_SeqNo, iCoordinatesY_SeqNo, iCoordinatesX_AutonomyCode, iCoordinatesY_AutonomyCode, 
											iCoordinatesX_QrCode, iCoordinatesY_QrCode, iScaleW_QrCode, iScaleH_QrCode, strQRCodeData, "", strLocaId);
									}	
								}else{
									request.setAttribute("strError", strErrMsg);
								}
							}
						}
						else{
							request.setAttribute("strError", "Approval failed. Please contact administrator!");
						}
					}
				}
			}
			
				
			/*//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			int iOut=0;
			String strErrMsg="";
			
			if(oPacket != null){
				iOut = oPacket.getIOut();
				strErrMsg = oPacket.getErrMess();
				//Thành công: iOut = 100
				if(iOut>0){
					//Lấy mã số quản lý hệ thống
					strDocSeqNo = strErrMsg;
					
					//Lấy lên thông tin đơn
					iPacket = new DataPacket();
					oPacket = new DataPacket();
					listRecords = new ArrayList();
					iPacket = vdm_eSign_Get(request, response, "S09", "", "", strDocSeqNo, "");
					//Call BO, get data
					comBO = new SQLStandardDBCaller();
					comBO.setComDAO(iPacket);
					oPacket = (DataPacket) comBO.getListFromDB();
					
					if (oPacket.size() > 0) {
						listRecords = (ArrayList) oPacket.get("RESULT_SET");
						Hashtable hashtable = (Hashtable)listRecords.get(0);
						//Id file van ban chinh
						int iFileId = StringUtils.stringToInt((String)hashtable.get("DocFileId"));
						//Buoc duyet
						String strNodeFrom = (String)hashtable.get("ActionId");
						//Buoc hien tai
						String strNodeId = (String)hashtable.get("NodeId");
						//Toa do nguoi duyet
						int iCx = StringUtils.stringToInt((String)hashtable.get("CoordinatesX"));
						int iCy = StringUtils.stringToInt((String)hashtable.get("CoordinatesY"));
						
						//Ten nguoi duyet
						String[] arrayUserName = request.getParameter("hedtUserName").split(" ");
						String strUserName = arrayUserName[0];
						String strUserCode ="";
						if (arrayUserName.length > 1){
							strUserCode = arrayUserName[1];
						}
						
						//Ten viet tat phong ban nguoi duyet
						String strDeptShort = request.getParameter("hedtDeptShort");
						//Ngay duyet don
						String strAppDate = (String)hashtable.get("ApprovalDate");
						//Thiet dat khi phat hanh don
						//Dau ca nhan
						int iSeal = StringUtils.stringToInt((String)request.getParameter("cboSealList"));
						//Phan loai hinh thuc ky
						int iClassify = StringUtils.stringToInt((String)hashtable.get("Classify"));
						//Ky tu trang
						int iPageFrom = StringUtils.stringToInt((String)hashtable.get("PageFrom"));
						//Ky den trang
						int iPageTo = StringUtils.stringToInt((String)hashtable.get("PageTo"));
						//So tu chu
						String strAutonomyCode = (String)hashtable.get("AutonomyCode");
						//Toa do X ma so quan ly 
						int iCoordinatesX_SeqNo = StringUtils.stringToInt((String)hashtable.get("CoordinatesX_SeqNo"));
						//Toa do Y ma so quan ly 
						int iCoordinatesY_SeqNo = StringUtils.stringToInt((String)hashtable.get("CoordinatesY_SeqNo"));
						//Toa do X ma so tu chu
						int iCoordinatesX_AutonomyCode = StringUtils.stringToInt((String)hashtable.get("CoordinatesX_AutonomyCode"));
						//Toa do Y ma so tu 
						int iCoordinatesY_AutonomyCode = StringUtils.stringToInt((String)hashtable.get("CoordinatesY_AutonomyCode"));
						//Toa do X QrCode
						int iCoordinatesX_QrCode = StringUtils.stringToInt((String)hashtable.get("CoordinatesX_QrCode"));
						//Toa do Y QrCode
						int iCoordinatesY_QrCode = StringUtils.stringToInt((String)hashtable.get("CoordinatesY_QrCode"));
						//Rong QrCode
						int iScaleW_QrCode = StringUtils.stringToInt((String)hashtable.get("ScaleW_QrCode"));
						//Cao Y QrCode
						int iScaleH_QrCode = StringUtils.stringToInt((String)hashtable.get("ScaleH_QrCode"));
						//Noi dung QRCode
						String strQRCodeData = strDocSeqNo +","+ strAutonomyCode +"," + 
						StringUtils.converUnicode((String)hashtable.get("Title")) +","+ StringUtils.converUnicode((String)hashtable.get("ApprovedList"));
						//Không cần dấu-Gạch chép ô trống
						String strEmptyList = (String)hashtable.get("EmptyList");
						//Kiểm tra có phải bước đóng đơn
						boolean bClose = false;
						//Kiểm tra error systrem
						boolean bErrorSystem = true;
						
						//Kiểm tra phát hành hoặc tái phát hành
						if(strNodeFrom.equals("edp_eSign_app0")) {
							//Copy văn bản chính từ security -> temp
				        	File f1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
								+ File.separator + "securityfile" + File.separator + iFileId + ".pdf");
				        	
							File f2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
								+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + strNodeFrom);
							
							//Copy văn bản chính
							//Kiểm tra có file thì mới copy
							if(f1.exists()){
								FileUtils.copyFileToDirectory(f1, f2);
								
								//Copy văn bản đính kèm
								for(int i=1; i<6; i++){
									int iAttFileId = StringUtils.stringToInt((String)hashtable.get("AttachedFilesId"+i));
									
						        	File fAtt1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
										+ File.separator + "securityfile" + File.separator + iAttFileId + ".pdf");
						        	
									File fAtt2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
										+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + "attachment");
									
									//Kiểm tra có file thì mới copy
									if(fAtt1.exists()){
										FileUtils.copyFileToDirectory(fAtt1, fAtt2);
									}
								}
							}
							else{
								bErrorSystem = false;
								request.setAttribute("strError", "Error: Apply failed. Please contact administrator!");
							}
						}
						//Duyệt đơn
						else{
							File f1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
								+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + iFileId + ".pdf");
							
							File f2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
								+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + strNodeFrom);
							
							//Kiểm tra có file thì mới copy
							if(f1.exists()){
								FileUtils.copyFileToDirectory(f1, f2);
							}
							else{
								bErrorSystem = false;
								request.setAttribute("strError", "Approval failed. Please contact administrator!");
							}
						}
						//Kiểm tra duyệt bước cuối -> bước hiện tại là đóng đơn
						//Thêm số quản lý, số tự chủ và văn bản chính và văn bản đính kèm
						if(strNodeId.equals("edp_eSign_close")){
							bClose = true;
							
							//Văn bản đính kèm
							for(int i=1; i<6; i++){
								int iAttFileId = StringUtils.stringToInt((String)hashtable.get("AttachedFilesId"+i));
								//Kiểm tra có văn bản đính kèm
								if(iAttFileId > 0){
									//Thêm số quản lý, số tự chủ vào văn bản đính kèm
									vdm_eSign_SealAttached(request, response, strDocSeqNo, strAutonomyCode, "attachment", iAttFileId, 
										iCoordinatesX_SeqNo, iCoordinatesY_SeqNo, iCoordinatesX_AutonomyCode, iCoordinatesY_AutonomyCode, 
										iCoordinatesX_QrCode, iCoordinatesY_QrCode, iScaleW_QrCode, iScaleH_QrCode, strQRCodeData);
								}
							}
						}
						
						if(bErrorSystem){
							//Ky dau moc
							vdm_eSign_SealDocument(strDocSeqNo, strNodeFrom, iCx, iCy, strDeptShort, strAppDate, 
								strUserName, strUserCode, iFileId, iSeal, iClassify, iPageFrom, iPageTo, bClose, strAutonomyCode,
								iCoordinatesX_SeqNo, iCoordinatesY_SeqNo, iCoordinatesX_AutonomyCode, iCoordinatesY_AutonomyCode, 
								iCoordinatesX_QrCode, iCoordinatesY_QrCode, iScaleW_QrCode, iScaleH_QrCode, strQRCodeData, strEmptyList);
						}
					}
				}else{
					request.setAttribute("strError", strErrMsg);
				}
			}*/
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6003
	public void vdm_eSign_ReturnApply(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			String strDocSeqNo = (String)request.getParameter("hedtDocSeqNo");
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			
			//Lấy lên thông tin đơn
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listRecords = new ArrayList();
			iPacket = vdm_eSign_Get(request, response, "S16", "", "", strDocSeqNo, "");
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
				Hashtable hashtable = (Hashtable)listRecords.get(0);
				
				//Kiểm tra có được duyệt hoặc tái phát hành
				int iCheck_Return = StringUtils.stringToInt((String)hashtable.get("CHECK_RETURN"));
				if(iCheck_Return == 1){
					int iFileId = StringUtils.stringToInt((String)hashtable.get("DocFileId"));
					
					String strNodeId = (String)hashtable.get("NodeId");
					
					String strNodeFrom = "edp_eSign_app0";
					
					File fDocSeqOld = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + iFileId + ".pdf");
					
					File fNodeId = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + strNodeId);
					
					File fNodeId_0 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + strNodeFrom + File.separator + iFileId + ".pdf");
					
					File fDocSeqNew = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "temp" + File.separator + strDocSeqNo);
					
					//Copy văn bản từ thư mực chinh vào bước đang trả về
					if(fDocSeqOld.exists() && strNodeId != null){
						FileUtils.copyFileToDirectory(fDocSeqOld, fNodeId);
						//Copy văn bản từ bước phát hành ra thư mục chính
						if(fNodeId_0.exists()){
							FileUtils.copyFileToDirectory(fNodeId_0, fDocSeqNew);
							
							iPacket = vdm_eSign_Save(request, response, "S03");
							//Call BO, get data
							comBO = new SQLStandardDBCaller();
							comBO.setComDAO(iPacket);
							oPacket = (DataPacket) comBO.saveDB();
							int iOut=0;
							String strErrMsg="";
							
							if(oPacket != null){
								iOut = oPacket.getIOut();
								strErrMsg = oPacket.getErrMess();
								if(iOut>0){
									//System.out.println(iOut);
								}else{
									request.setAttribute("strError", strErrMsg);
								}
							}
						} else{
							request.setAttribute("strError", "Return apply failed. Please contact administrator!");
						}
					} else{
						request.setAttribute("strError", "Return apply failed. Please contact administrator!");
					}
				}
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6004
	public void vdm_eSign_Return(HttpServletRequest request, HttpServletResponse response
		) throws ServletException, IOException {
		try{
			String strDocSeqNo = (String)request.getParameter("hedtDocSeqNo");
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			
			//Lấy lên thông tin đơn
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listRecords = new ArrayList();
			iPacket = vdm_eSign_Get(request, response, "S16", "", "", strDocSeqNo, "");
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
				Hashtable hashtable = (Hashtable)listRecords.get(0);
				
				//Kiểm tra có được duyệt hoặc tái phát hành
				int iCheck_Return = StringUtils.stringToInt((String)hashtable.get("CHECK_RETURN"));
				if(iCheck_Return == 1){
					int iFileId = StringUtils.stringToInt((String)hashtable.get("DocFileId"));
					
					String strNodeId = (String)hashtable.get("NodeId");
					
					String strActionId = (String)hashtable.get("ActionId");
					
					File fDocSeq_Old = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + iFileId + ".pdf");
					
					File fNodeId = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + strNodeId);
					
					File fNodeId_Before = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + strActionId + File.separator + iFileId + ".pdf");
					
					File fDocSeq_New = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "temp" + File.separator + strDocSeqNo);
					
					//Copy văn bản từ thư mục chính vào bước trả về
					if(fDocSeq_Old.exists() && strNodeId != null){
						FileUtils.copyFileToDirectory(fDocSeq_Old, fNodeId);
						//Copy văn bản từ thư mục trả về ra thư mục chính
						if(fNodeId_Before.exists()){
							FileUtils.copyFileToDirectory(fNodeId_Before, fDocSeq_New);
							
							iPacket = vdm_eSign_Save(request, response, "S04");
							//Call BO, get data
							comBO = new SQLStandardDBCaller();
							comBO.setComDAO(iPacket);
							oPacket = (DataPacket) comBO.saveDB();
							int iOut=0;
							String strErrMsg="";
							if(oPacket != null){
								iOut = oPacket.getIOut();
								strErrMsg = oPacket.getErrMess();
								if(iOut>0){
									//System.out.println(iOut);
								}else{
									request.setAttribute("strError", strErrMsg);
								}
							}
						}else{
							request.setAttribute("strError", "Return apply failed. Please contact administrator!");
						}
					}
					else{
						request.setAttribute("strError", "Return apply failed. Please contact administrator!");
					}
				}
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6005
	public void vdm_eSign_Close(HttpServletRequest request, HttpServletResponse response
		) throws ServletException, IOException {
		try{
			String strDocSeqNo = (String)request.getParameter("hedtDocSeqNo");
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			
			//Lấy lên thông tin đơn
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listRecords = new ArrayList();
			iPacket = vdm_eSign_Get(request, response, "S18", "", "", strDocSeqNo, "");
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
				Hashtable hashtable = (Hashtable)listRecords.get(0);
				
				//Id file van ban chinh
				int iFileId = StringUtils.stringToInt((String)hashtable.get("DocFileId"));
				
				//Bao luu vao thu muc chinh
				File fDoc1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
					+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + iFileId + ".pdf");
				
				File fDoc2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
					+ File.separator + "document" + File.separator + strDocSeqNo);
				
				//Bao luu van ban dinh dem
				File fAtt1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
					+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator +  "attachment");
	
				File fAtt2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
					+ File.separator + "document" + File.separator + strDocSeqNo + File.separator +  "attachment");
				
				//Kiem tra duong dan ton tai
				if(fDoc1.exists()){
					FileUtils.copyFileToDirectory(fDoc1, fDoc2);
					iPacket = vdm_eSign_Save(request, response, "S05");
					//Call BO, get data
					comBO = new SQLStandardDBCaller();
					comBO.setComDAO(iPacket);
					oPacket = (DataPacket) comBO.saveDB();
					
					int iOut=0;
					String strErrMsg="";
					if(oPacket != null){
						iOut = oPacket.getIOut();
						strErrMsg = oPacket.getErrMess();
						if(iOut>0){
							if(fAtt1.exists())FileUtils.copyDirectory(fAtt1, fAtt2);
							//Xoa file review
							File uploadedFileR = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
								+ File.separator + "review" + File.separator + iFileId + ".pdf");
							if(uploadedFileR.exists())uploadedFileR.delete();
							
							//Xoa file securityfile
							File uploadedFileS = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
								+ File.separator + "securityfile" + File.separator + iFileId + ".pdf");
							if(uploadedFileS.exists())uploadedFileS.delete();
							
							//Xoa file temp
							File uploadedFileT = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
								+ File.separator + "temp" + File.separator + strDocSeqNo);
							if(uploadedFileT.exists())uploadedFileT.delete();
							
						}else{
							request.setAttribute("strError", strErrMsg);
						}
					}
				}else{
					request.setAttribute("strError", "Error: Closing failed. Please contact administrator!");
				}
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6006
	public void vdm_eSign_Cancel(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		try{
			String strDocSeqNo = (String)request.getParameter("hedtDocSeqNo");
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			
			//Lấy lên thông tin đơn
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listRecords = new ArrayList();
			iPacket = vdm_eSign_Get(request, response, "S18", "", "", strDocSeqNo, "");
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
				Hashtable hashtable = (Hashtable)listRecords.get(0);
				
				//Kiểm tra có được duyệt hoặc tái phát hành
				int iCheck_Approval = StringUtils.stringToInt((String)hashtable.get("CHECK_APPROVAL_RETURN"));
				if(iCheck_Approval == 1){
					//Id file van ban chinh
					int iFileId = StringUtils.stringToInt((String)hashtable.get("DocFileId"));
					
					//Bao luu vao thu muc chinh
					File fDoc1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + iFileId + ".pdf");
					
					File fDoc2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "document" + File.separator + strDocSeqNo);
					
					//Bao luu van ban dinh dem
					File fAtt1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator +  "attachment");
					
					File fAtt2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "document" + File.separator + strDocSeqNo + File.separator +  "attachment");
					
					//Kiem tra duong dan ton tai
					if(fDoc1.exists()){
						FileUtils.copyFileToDirectory(fDoc1, fDoc2);
						
						iPacket = vdm_eSign_Save(request, response, "S06");
						//Call BO, get data
						comBO = new SQLStandardDBCaller();
						comBO.setComDAO(iPacket);
						oPacket = (DataPacket) comBO.saveDB();
						
						int iOut=0;
						String strErrMsg="";
						if(oPacket != null){
							iOut = oPacket.getIOut();
							strErrMsg = oPacket.getErrMess();
							if(iOut>0){
								if(fAtt1.exists())FileUtils.copyDirectory(fAtt1, fAtt2);
								//Xoa file review
								File uploadedFileR = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
									+ File.separator + "review" + File.separator + iFileId + ".pdf");
								if(uploadedFileR.exists())uploadedFileR.delete();
								
								//Xoa file securityfile
								File uploadedFileS = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
									+ File.separator + "securityfile" + File.separator + iFileId + ".pdf");
								if(uploadedFileS.exists())uploadedFileS.delete();
								
								//Xoa file temp
								File uploadedFileT = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
									+ File.separator + "temp" + File.separator + strDocSeqNo);
								if(uploadedFileT.exists())uploadedFileT.delete();
								
							}else{
								request.setAttribute("strError", strErrMsg);
							}
						}
					}else{
						request.setAttribute("strError", "Error: Closing failed. Please contact administrator!");
					}
				}
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6007
	public void vdm_downloadDocumentFile(HttpServletRequest request,
			HttpServletResponse response
	) throws ServletException, IOException {
		OutputStream os = null;
		InputStream is  = null;
		try{
			String strDocCode = (String)request.getParameter("sDocCode");
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			
			//Lấy lên thông tin đơn
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listRecords = new ArrayList();
			iPacket = vdm_eSign_Get(request, response, "S14", "", strDocCode, "", "");
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
				Hashtable hashtable = (Hashtable)listRecords.get(0);
				
				response.setContentType((String)hashtable.get("FileType"));
				response.setHeader("Content-Disposition", "attachment; filename="+(String)hashtable.get("FileName"));
				ServletContext ctx = getServletContext();
				is = ctx.getResourceAsStream((String)hashtable.get("FileResource"));
				
				int read =0;
				byte[] bytes = new byte[1024];
				os = response.getOutputStream();
				while((read = is.read(bytes)) != -1) { 
					os.write(bytes, 0, read);
				}      
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
		finally{
			if(is != null){
				is.close();
			}
			if(os != null){
				os.flush();
				os.close();
			} 
		}
	}
	
	public void vdm_eSign_SealAttached(HttpServletRequest request, HttpServletResponse response, 
			String strDocSeqNo, String strAutonomyCode, String strPathTo, int iFileId, int iX_SeqNo, int iY_SeqNo, 
			int iX_AutonomyCode, int iY_AutonomyCode, int X_QrCode, int Y_QrCode, int W_QrCode, int H_QrCode, String strQRCodeData)
		throws ServletException, IOException {
		try {
			File f = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" + 
					File.separator + "temp" + File.separator + strDocSeqNo + File.separator + "attachment");
			
			if(f.exists()){
				String FONT = WFConfiguration.GetKey("VNM_PARAM001") + File.separator 
					+ "esign" + File.separator + "font" + File.separator + "arialbd" + ".ttf";
				BaseFont bf = BaseFont.createFont(FONT, BaseFont.IDENTITY_H, BaseFont.EMBEDDED);
				
				String inputFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" + 
					File.separator + "securityfile" + File.separator + iFileId + ".pdf";
			
				String outputFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" + 
					File.separator + "temp" + File.separator + strDocSeqNo + File.separator + "attachment" + File.separator + iFileId + ".pdf";
				
				OutputStream fos = new FileOutputStream(new File(outputFilePath));
				 
				PdfReader pdfReader = new PdfReader(inputFilePath);
				PdfStamper pdfStamper = new PdfStamper(pdfReader, fos);
				
				for (int i = 1; i <= pdfReader.getNumberOfPages(); i++) {
					PdfContentByte pdfContentByte = pdfStamper.getOverContent(i);
					
					pdfContentByte.beginText();
					pdfContentByte.setFontAndSize(bf, 11);
					//So he thong
					pdfContentByte.setTextMatrix(iX_SeqNo, iY_SeqNo);
					pdfContentByte.showText(strDocSeqNo);
					//So tu chu
					pdfContentByte.setTextMatrix(iX_AutonomyCode, iY_AutonomyCode);
					pdfContentByte.showText(strAutonomyCode);
					
					pdfContentByte.endText();
					pdfContentByte.sanityCheck();
					
					//QrCode
					BarcodeQRCode barcodeQRCode = new BarcodeQRCode(strQRCodeData, 200, 200, null);
			        Image codeQrImage = barcodeQRCode.getImage();
			        codeQrImage.scaleAbsolute(W_QrCode, H_QrCode);
			        codeQrImage.setAbsolutePosition(X_QrCode, Y_QrCode);
			        pdfContentByte.addImage(codeQrImage);
				}
				
				pdfStamper.close();
				pdfReader.close();
				fos.close();
			}
			else{
				request.setAttribute("strError", "Error: Failed to copy file document!");
			}
			
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	public void vdm_eSign_SealDocument(String strDocSeqNo, String strFileFrom, int x, int y, String sDepName, 
			String sAppDate, String sUserName, String sUserCode, int iFileId, int iSeal, int iClassify, int iPageFrom, 
			int iPageTo, boolean bClose, String strAutonomyCode, int iX_SeqNo, int iY_SeqNo, int iX_AutonomyCode, 
			int iY_AutonomyCode, int X_QrCode, int Y_QrCode, int W_QrCode, int H_QrCode, String strQRCodeData, String arrEmpty,
			String strLocaId
	) throws ServletException, IOException {
		try {
			String inputFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
				+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + strFileFrom + File.separator + iFileId + ".pdf";
			
			String outputFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
				+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + iFileId + ".pdf";
			
			OutputStream fos = new FileOutputStream(new File(outputFilePath));
			
			PdfReader pdfReader = new PdfReader(inputFilePath);
			PdfStamper pdfStamper = new PdfStamper(pdfReader, fos);
			
			//Ky trang dau
			if(iClassify == 1){
				PdfContentByte pdfContentByte = pdfStamper.getOverContent(1);
				
				//Gạch chéo ô trống
				//DK: Buoc phat hanh hoac tai phat hanh va co chon gach cheo
				if(arrEmpty != "" && strFileFrom.equals("edp_eSign_app0")){
					String[] arraySlash = arrEmpty.split("@");
					//Số vị trí cần chép
					for(int i=0; i<arraySlash.length; i++){
						String[] arrayCood = arraySlash[i].split(",");
						
						int CooX = StringUtils.stringToInt(arrayCood[0]);
						int CooY = StringUtils.stringToInt(arrayCood[1]);
						
						pdfContentByte.setLineWidth(1); 
						pdfContentByte.moveTo(CooX, CooY);
			            pdfContentByte.lineTo(CooX-20, CooY+20);
			            pdfContentByte.lineTo(CooX+20, CooY-20);
			            pdfContentByte.stroke();
					}
				}
		        
				//Moc thuong
				if (iSeal == 1){
					vdm_createSeal(pdfContentByte, x, y, 18, sUserName, sUserCode);
				}
				//Moc co phong ban va ngay thang
				else if (iSeal == 2){
					vdm_createSeal_Date(pdfContentByte, x, y, 20, sDepName, sAppDate, sUserName, sUserCode, "", strLocaId);
				}
				//Moc ten cong ty va ngay thang
				else if (iSeal == 3){
					vdm_createSeal_Date(pdfContentByte, x, y, 20, "VDM", sAppDate, sUserName, sUserCode, "", strLocaId);
				}
			} 
			//Ky trang cuoi
			else if(iClassify == 2){
				PdfContentByte pdfContentByte = pdfStamper.getOverContent(pdfReader.getNumberOfPages());
				
				//Gạch chéo ô trống
				//DK: Buoc phat hanh hoac tai phat hanh va co chon gach cheo
				if(arrEmpty != "" && strFileFrom.equals("edp_eSign_app0")){
					String[] arraySlash = arrEmpty.split("@");
					//Số vị trí cần chép
					for(int i=0; i<arraySlash.length; i++){
						String[] arrayCood = arraySlash[i].split(",");
						
						int CooX = StringUtils.stringToInt(arrayCood[0]);
						int CooY = StringUtils.stringToInt(arrayCood[1]);
						
						pdfContentByte.setLineWidth(1); 
						pdfContentByte.moveTo(CooX, CooY);
			            pdfContentByte.lineTo(CooX-20, CooY+20);
			            pdfContentByte.lineTo(CooX+20, CooY-20);
			            pdfContentByte.stroke();
					}
				}
				
				//Moc thuong
				if (iSeal == 1){
					vdm_createSeal(pdfContentByte, x, y, 18, sUserName, sUserCode);
				}
				//Moc co phong ban va ngay thang
				else if (iSeal == 2){
					vdm_createSeal_Date(pdfContentByte, x, y, 20, sDepName, sAppDate, sUserName, sUserCode, "", strLocaId);
				}
				//Moc ten cong ty va ngay thang
				else if (iSeal == 3){
					vdm_createSeal_Date(pdfContentByte, x, y, 20, "VDM", sAppDate, sUserName, sUserCode, "", strLocaId);
				}
			} 
			//Ky lap lai moi trang
			else if(iClassify == 3){
				 for (int j = 1; j <= pdfReader.getNumberOfPages(); j++) {
					 PdfContentByte pdfContentByte = pdfStamper.getOverContent(j);
					 
					 //Gạch chéo ô trống
					 //DK: Buoc phat hanh hoac tai phat hanh va co chon gach cheo
					 if(arrEmpty != "" && strFileFrom.equals("edp_eSign_app0")){
						 String[] arraySlash = arrEmpty.split("@");
						 //Số vị trí cần chép
						 for(int i=0; i<arraySlash.length; i++){
							 String[] arrayCood = arraySlash[i].split(",");
							
							 int CooX = StringUtils.stringToInt(arrayCood[0]);
							 int CooY = StringUtils.stringToInt(arrayCood[1]);
							
							 pdfContentByte.setLineWidth(1); 
							 pdfContentByte.moveTo(CooX, CooY);
							 pdfContentByte.lineTo(CooX-20, CooY+20);
							 pdfContentByte.lineTo(CooX+20, CooY-20);
							 pdfContentByte.stroke();
						 }
					 }
					 
					 //Moc thuong
					 if (iSeal == 1){
						 vdm_createSeal(pdfContentByte, x, y, 18, sUserName, sUserCode);
					 }
					 //Moc co phong ban va ngay thang
					 else if (iSeal == 2){
						 vdm_createSeal_Date(pdfContentByte, x, y, 20, sDepName, sAppDate, sUserName, sUserCode, "", strLocaId);
					 }
					 //Moc ten cong ty va ngay thang
					 else if (iSeal == 3){
						 vdm_createSeal_Date(pdfContentByte, x, y, 20, "VDM", sAppDate, sUserName, sUserCode, "", strLocaId);
					 }
				 }
			}
			//Ky trang tu chon (Tu trang - den trang)
			else if(iClassify == 4){
				if(iPageFrom == 0){
					iPageFrom = 1;
				}
				if(iPageTo > pdfReader.getNumberOfPages()){
					iPageTo = pdfReader.getNumberOfPages();
				}
				for (int j = iPageFrom; j <= iPageTo; j++) {
					 PdfContentByte pdfContentByte = pdfStamper.getOverContent(j);
					 
					 //Gạch chéo ô trống
					 //DK: Buoc phat hanh hoac tai phat hanh va co chon gach cheo
					 if(arrEmpty != "" && strFileFrom.equals("edp_eSign_app0")){
						 String[] arraySlash = arrEmpty.split("@");
						 //Số vị trí cần chép
						 for(int i=0; i<arraySlash.length; i++){
							 String[] arrayCood = arraySlash[i].split(",");
								
							 int CooX = StringUtils.stringToInt(arrayCood[0]);
							 int CooY = StringUtils.stringToInt(arrayCood[1]);
								
							 pdfContentByte.setLineWidth(1); 
							 pdfContentByte.moveTo(CooX, CooY);
							 pdfContentByte.lineTo(CooX-20, CooY+20);
							 pdfContentByte.lineTo(CooX+20, CooY-20);
							 pdfContentByte.stroke();
						 }
					 }
						
					 //Moc thuong
					 if (iSeal == 1){
						 vdm_createSeal(pdfContentByte, x, y, 18, sUserName, sUserCode);
					 }
					 //Moc co phong ban va ngay thang
					 else if (iSeal == 2){
						 vdm_createSeal_Date(pdfContentByte, x, y, 20, sDepName, sAppDate, sUserName, sUserCode, "", strLocaId);
					 }
					 //Moc ten cong ty va ngay thang
					 else if (iSeal == 3){
						 vdm_createSeal_Date(pdfContentByte, x, y, 20, "VDM", sAppDate, sUserName, sUserCode, "", strLocaId);
					 }
				 }
			}
			
			//Kiểm tra là bước xác nhận cuối cùng
			if(bClose){
				String FONT = WFConfiguration.GetKey("VNM_PARAM001") + File.separator 
					+ "esign" + File.separator + "font" + File.separator + "arialbd" + ".ttf";
				BaseFont bf = BaseFont.createFont(FONT, BaseFont.IDENTITY_H, BaseFont.EMBEDDED);
				
				for (int i = 1; i <= pdfReader.getNumberOfPages(); i++) {
					PdfContentByte pdfContentByte = pdfStamper.getOverContent(i);
					
					pdfContentByte.beginText();
					pdfContentByte.setRGBColorFill(0x00, 0x00, 0x00);
					pdfContentByte.setFontAndSize(bf, 11);
					//So he thong
					pdfContentByte.setTextMatrix(iX_SeqNo, iY_SeqNo);
					pdfContentByte.showText(strDocSeqNo);
					//So tu chu
					pdfContentByte.setTextMatrix(iX_AutonomyCode, iY_AutonomyCode);
					pdfContentByte.showText(strAutonomyCode);
					
					pdfContentByte.endText();
					pdfContentByte.sanityCheck();
					
					BarcodeQRCode barcodeQRCode = new BarcodeQRCode(strQRCodeData, 200, 200, null);
			        Image codeQrImage = barcodeQRCode.getImage();
			        codeQrImage.scaleAbsolute(W_QrCode, H_QrCode);
			        codeQrImage.setAbsolutePosition(X_QrCode, Y_QrCode);
			        pdfContentByte.addImage(codeQrImage);
				}
			}
			
			pdfStamper.close();
			pdfReader.close();
			fos.close();
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//Tao con dau ca nhan
	public void vdm_createSeal_Date (PdfContentByte pdfContentByte, 
		int x, int y, int r, String depName, String appDate, String userName, 
		String userCode, String nodeSeal, String locaId) throws ServletException, IOException {
		try{
			String FONT;
			BaseFont bf;
			//int FontSize = 6;
			int FontSize = r/3;
			
			//Create circle
            pdfContentByte.setLineWidth(1);
            pdfContentByte.circle(x, y, r);
            pdfContentByte.setRGBColorStroke(0xFF, 0x00, 0x00);
            pdfContentByte.stroke();
            
            //Create line
            pdfContentByte.moveTo(x-(r-1), y+(FontSize));
            pdfContentByte.lineTo(x+(r-1), y+(FontSize));
            pdfContentByte.moveTo(x-r, y-2);
            pdfContentByte.lineTo(x+r, y-2);
            pdfContentByte.stroke();
            
            pdfContentByte.setRGBColorFill(0xFF, 0x00, 0x00);
            pdfContentByte.beginText();
            //Create Department Name
            //Kiem tra ngon ngu
            if(locaId.equals("en")){
            	FONT = WFConfiguration.GetKey("VNM_PARAM001") + File.separator 
					+ "esign" + File.separator + "font" + File.separator + "arialbd" + ".ttf";
            	bf = BaseFont.createFont(FONT, BaseFont.IDENTITY_H, BaseFont.EMBEDDED);
            	
                if(depName.length() == 2 || depName.length() == 3 || depName.length() == 4 || depName.length() == 5){
                	pdfContentByte.setFontAndSize(bf, FontSize);
                	pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, depName, x, y+(r/2), 0);
                } else if(depName.length() == 6 || depName.length() == 7){
                	pdfContentByte.setFontAndSize(bf, FontSize);
                	pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, depName, x, y+(r/2)-1, 0);
                } else {
                	pdfContentByte.setFontAndSize(bf, FontSize-1);
                	pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, depName, x, y+(r/2)-1, 0);
                }
            } else{
            	FONT = WFConfiguration.GetKey("VNM_PARAM001") + File.separator 
    				+ "esign" + File.separator + "font" + File.separator + "msgothic.ttc,1";
            	bf = BaseFont.createFont(FONT, BaseFont.IDENTITY_H, BaseFont.EMBEDDED);
            	
            	if(depName.length() == 2 || depName.length() == 3){
            		pdfContentByte.setFontAndSize(bf, FontSize);
                	pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, depName, x, y+(r/2), 0);
            	} else if(depName.length() == 4){
            		pdfContentByte.setFontAndSize(bf, FontSize);
                	pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, depName, x, y+(r/2)-1, 0);
            	} else{
            		pdfContentByte.setFontAndSize(bf, FontSize-1);
                	pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, depName, x, y+(r/2)-1, 0);
            	}
            }
            
            FONT = WFConfiguration.GetKey("VNM_PARAM001") + File.separator 
				+ "esign" + File.separator + "font" + File.separator + "arialbd" + ".ttf";
            bf = BaseFont.createFont(FONT, BaseFont.IDENTITY_H, BaseFont.EMBEDDED);
            
            //Create Approver Date
            pdfContentByte.setFontAndSize(bf, FontSize);
            pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, appDate, x, y, 0);
            
            //Check User Code
            if(userCode != ""){
                if (userName.length() > 6){
                	pdfContentByte.setFontAndSize(bf, FontSize-1);
                } else{
                	pdfContentByte.setFontAndSize(bf, FontSize);
                }
                //Create User Name
                pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, userName, x, y-(r/2), 0);
                //Create User Code
                pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, userCode, x, y-(r/2)-FontSize, 0);
            } else {
            	//Create User Name
                if (userName.length() > 6){
                	pdfContentByte.setFontAndSize(bf, FontSize-1);
                } else{
                	pdfContentByte.setFontAndSize(bf, FontSize);
                }
                pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, userName, x, y-(r/2)-(FontSize/4), 0);
            }
            pdfContentByte.endText();
            pdfContentByte.fill();
            
//            //Create rectangle
//            pdfContentByte.setRGBColorStroke(0x00, 0x00, 0x00);
//            pdfContentByte.rectangle(x-r-5, y-r-5, r*2+10, r*2+10);
//            pdfContentByte.rectangle(x-r-5, y+r+5, r*2+10, r);
//            pdfContentByte.stroke();
//            
//            
//            //int FontSize = r-17;
//            //Create Node Approver
//            if (nodeSeal.length() > 10){
//            	FontSize = 5;
//            }
//            pdfContentByte.beginText();
//            pdfContentByte.setRGBColorFill(0xFF, 0x00, 0x00);
//            pdfContentByte.setFontAndSize(bf, FontSize);
//            pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, nodeSeal, x, y+r+5+(r/2), 0);
//            pdfContentByte.endText();
//            pdfContentByte.fill();
            
            pdfContentByte.sanityCheck();
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//Tao con dau ca nhan
	public void vdm_createSeal (PdfContentByte pdfContentByte, 
		int x, int y, int r, String userName, String userCode) throws ServletException, IOException {
		try{
			String FONT = WFConfiguration.GetKey("VNM_PARAM001") + File.separator 
				+ "esign" + File.separator + "font" + File.separator + "arialbd" + ".ttf";
			BaseFont bf = BaseFont.createFont(FONT, BaseFont.IDENTITY_H, BaseFont.EMBEDDED);
			
			//Create circle
            pdfContentByte.setLineWidth(1);
            pdfContentByte.circle(x, y, r);
            pdfContentByte.setRGBColorStroke(0xFF, 0x00, 0x00);
            pdfContentByte.stroke();
            
            pdfContentByte.setRGBColorFill(0xFF, 0x00, 0x00);
            pdfContentByte.beginText();
            int FontSize = r/2-1;
            //Check User Code
            if(userCode != ""){
                if (userName.length() > 5){
                	pdfContentByte.setFontAndSize(bf, FontSize-1);
                } else {
                	pdfContentByte.setFontAndSize(bf, FontSize);
                }
                //Create User Name
                pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, userName, x, y, 0);
                //Create User Code
                pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, userCode, x, y-FontSize-1, 0);
            } else {
            	//Create User Name
                if (userName.length() > 5){
                	pdfContentByte.setFontAndSize(bf, FontSize-1);
                } else{
                	pdfContentByte.setFontAndSize(bf, FontSize);
                }
                pdfContentByte.showTextAligned(PdfContentByte.ALIGN_CENTER, userName, x, y-2, 0);
            }
            pdfContentByte.endText();
            pdfContentByte.fill();
            
            pdfContentByte.sanityCheck();
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//Tao QR Code
	public void vdm_createQRCode(String strQRCodeData, String strfilePath) throws ServletException, IOException {
		try{
            String charset = "UTF-8"; // or "ISO-8859-1"
            
            Map < EncodeHintType, ErrorCorrectionLevel > hintMap = new HashMap < EncodeHintType, ErrorCorrectionLevel > ();
            hintMap.put(EncodeHintType.ERROR_CORRECTION, ErrorCorrectionLevel.L);
            
            BitMatrix matrix = new MultiFormatWriter().encode(new String(strQRCodeData.getBytes(charset), charset),BarcodeFormat.QR_CODE, 200, 200, hintMap);
            MatrixToImageWriter.writeToFile(matrix, strfilePath.substring(strfilePath.lastIndexOf('.') + 1), new File(strfilePath));
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6100
	public void vdm_eSign_ShowApproval(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException {
		try{
			request.setAttribute("strUserCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString());
			request.setAttribute("strLocalCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString());
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@iOFFSET", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"),1) + ""));
			
			//Thiet lap cac thong so truyen vao
			iPacket.setProcedure("uspVDM_EDP_ESIGN_ApprovalList");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			request.setAttribute("listApproval", listRecords);
			
			showJSP(request, response, "vdmesignjsp/eSign_ApprovalList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6200
	public void vdm_eSign_ShowApproved(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException {
		try{
			request.setAttribute("strUserCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString());
			request.setAttribute("strLocalCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString());
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@iStatusDoc", "int", StringUtils.stringToInt(request.getParameter("cboStatusDoc"),0) + ""));
			listParam.add(new ObjectParam("@iOFFSET", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"),1) + ""));
			
			//Thiet lap cac thong so truyen vao
			iPacket.setProcedure("uspVDM_EDP_ESIGN_ApprovedList");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			request.setAttribute("listApproved", listRecords);
			
			showJSP(request, response, "vdmesignjsp/eSign_ApprovedList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6201
	public void vdm_eSign_Withdraw(HttpServletRequest request, HttpServletResponse response
		) throws ServletException, IOException {
		try{
			String strDocSeqNo = (String)request.getParameter("hedtDocSeqNo");
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listRecords = new ArrayList();
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			
			//Lấy lên thông tin đơn
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listRecords = new ArrayList();
			iPacket = vdm_eSign_Get(request, response, "S19", "", "", strDocSeqNo, "");
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
				Hashtable hashtable = (Hashtable)listRecords.get(0);
				
				int iCheckWDR = StringUtils.stringToInt((String)hashtable.get("CHECK_WDR"));
				//Kiem tra co duoc rut
				if(iCheckWDR == 1){
					int iFileId = StringUtils.stringToInt((String)hashtable.get("DocFileId"));
					String strActionId = (String)hashtable.get("ActionId");
					
					File f1 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "temp" + File.separator + strDocSeqNo + File.separator + strActionId + File.separator + iFileId + ".pdf");
					
					File f2 = new File(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" 
						+ File.separator + "temp" + File.separator + strDocSeqNo);
					
					//Copy văn bản từ thư mục bước rút về ra thư mục chính
					if(f1.exists()){
						FileUtils.copyFileToDirectory(f1, f2);
						
						iPacket = vdm_eSign_Save(request, response, "S07");
						//Call BO, get data
						comBO = new SQLStandardDBCaller();
						comBO.setComDAO(iPacket);
						oPacket = (DataPacket) comBO.saveDB();
						int iOut=0;
						String strErrMsg="";
						if(oPacket != null){
							iOut = oPacket.getIOut();
							strErrMsg = oPacket.getErrMess();
							if(iOut>0){
								String sDocSeqNo = strErrMsg;
							}else{
								request.setAttribute("strError", strErrMsg);
							}
						}
					}else{
						request.setAttribute("strError", "Return apply failed. Please contact administrator!");
					}
				}
			}
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6300
	public void vdm_eSign_ShowSearch(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException {
		try{
			request.setAttribute("strUserCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString());
			request.setAttribute("strLocalCd", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString());
			
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", "S01"));
			listParam.add(new ObjectParam("@iStatus", "String", request.getParameter("cboStatus")));
			listParam.add(new ObjectParam("@sDocCode", "String", request.getParameter("cboDocList")));
			listParam.add(new ObjectParam("@sDocSeqNo", "String", request.getParameter("edtDocSeq")));
			listParam.add(new ObjectParam("@sAutonomyCode", "String", request.getParameter("edtAutonomyCode")));
			listParam.add(new ObjectParam("@sApplyUserName", "String", request.getParameter("edtApplyUserName")));	
			listParam.add(new ObjectParam("@sApplyFromDate", "String", request.getParameter("edtApplyFromDate")));	
			listParam.add(new ObjectParam("@sApplyToDate", "String", request.getParameter("edtApplyToDate")));
			listParam.add(new ObjectParam("@sPersonInCharge", "String", request.getParameter("edtPersonInCharge")));
			listParam.add(new ObjectParam("@iOFFSET", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"),1) + ""));
			
			//Thiet lap cac thong so truyen vao
			iPacket.setProcedure("uspVDM_EDP_ESIGN_Search");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			request.setAttribute("listSearch", listRecords);
			
			showJSP(request, response, "vdmesignjsp/eSign_SearchList");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6301
	public void vdm_eSign_Search(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			ArrayList listRecords = new ArrayList();
			
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sActionType", "String", "S01"));
			listParam.add(new ObjectParam("@iStatus", "String", request.getParameter("cboStatus")));
			listParam.add(new ObjectParam("@sDocCode", "int", request.getParameter("cboDocList")));
			listParam.add(new ObjectParam("@sDocSeqNo", "String", request.getParameter("edtDocSeq")));
			listParam.add(new ObjectParam("@sAutonomyCode", "String", request.getParameter("edtAutonomyCode")));
			listParam.add(new ObjectParam("@sApplyUserName", "int", request.getParameter("edtApplyUserName")));	
			listParam.add(new ObjectParam("@sApplyFromDate", "int", request.getParameter("edtApplyFromDate")));	
			listParam.add(new ObjectParam("@sApplyToDate", "String", request.getParameter("edtApplyToDate")));
			listParam.add(new ObjectParam("@sPersonInCharge", "String", request.getParameter("edtPersonInCharge")));
			listParam.add(new ObjectParam("@iOFFSET", "int", StringUtils.stringToInt(request.getParameter("edtPageNumber"),1) + ""));	
			
			//Thiet lap cac thong so truyen vao
			iPacket.setProcedure("uspVDM_EDP_ESIGN_Search");
			iPacket.setInputParam(listParam);
			//Call BO, get data
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			if (oPacket.size() > 0) {
				listRecords = (ArrayList) oPacket.get("RESULT_SET");
			}
			
			request.setAttribute("listSearch", listRecords);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6400
	public void vdm_IMW_ViewAttachmentsFile(HttpServletRequest request,
			HttpServletResponse response) throws ServletException, IOException {
		try{
			DataPacket iPacket = new DataPacket();
			ArrayList listParam = new ArrayList();
			
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sUSERID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString()));
			listParam.add(new ObjectParam("@sLOCALID", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sAction", "String", "SVLOG"));
			listParam.add(new ObjectParam("@iFileCode", "int", request.getParameter("iFileCode")));
			listParam.add(new ObjectParam("@sFileName", "String", ""));
			listParam.add(new ObjectParam("@sSubFloder", "String", ""));
			listParam.add(new ObjectParam("@sUserDataId", "String", ""));
			//Store name
			iPacket.setProcedure("WF72.uspVNM_EDP_CM_AttFile_Exc");
			iPacket.setInputParam(listParam);
			
			DataPacket oPacket = new DataPacket();
			
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.saveDB();
			
			//showJSP(request, response, "vnmwfjsp/EDP_CommonFileOpener");
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
	
	//post: 6500
	private void vdm_EC_HangThuongDung_Export(HttpServletRequest request,
			HttpServletResponse response) throws
			ServletException, IOException {
		try {
			Hashtable hashtable = new Hashtable();
			DataPacket iPacket = new DataPacket();
			DataPacket oPacket = new DataPacket();
			SQLStandardDBCaller comBO = new SQLStandardDBCaller();
			
			ArrayList listParam = new ArrayList();
			ArrayList listDataExport = new ArrayList();
			
			//Danh sach nhan vien
			iPacket = new DataPacket();
			oPacket = new DataPacket();
			listParam = new ArrayList();
			//Thiet lap cac thong so truyen vao
			listParam.add(new ObjectParam("@sActionType", "String", "S03"));
			listParam.add(new ObjectParam("@sUserCode", "String", ""));
			listParam.add(new ObjectParam("@sNodeId", "String", ""));
			listParam.add(new ObjectParam("@sLocalId", "String", AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString()));
			listParam.add(new ObjectParam("@sUserDataId", "String", request.getParameter("userDataId")));
			listParam.add(new ObjectParam("@sSystemMatterId", "String", ""));
			iPacket.setProcedure("WF72.uspIMW_ECS_RE_FCP_Get");
			iPacket.setInputParam(listParam);
			
			//Call BO, get data
			comBO = new SQLStandardDBCaller();
			comBO.setComDAO(iPacket);
			oPacket = (DataPacket) comBO.getListFromDB();
			
			//Dua ra thong so tra ve
			if (oPacket.size() > 0) {
				listDataExport = (ArrayList) oPacket.get("RESULT_SET");
				hashtable = new Hashtable();
				VNMServlet obj = new VNMServlet();
				Hashtable hashtableHeading = new Hashtable();
				Hashtable hashtableEnding = new Hashtable();
				
				if(listDataExport!=null && listDataExport.size()>0){
					hashtable = (Hashtable)listDataExport.get(0);
				}
				
				obj.exportExcel_HaveGroup(sReportFullPath,
					"EC_HangThuongDung_Export.xml",
					listDataExport, request,
					response, hashtableHeading,
					hashtableEnding);
			}
			
			System.out.println(listDataExport);
		} catch (Exception ex) {
			ex.printStackTrace();
		}
	}
}
