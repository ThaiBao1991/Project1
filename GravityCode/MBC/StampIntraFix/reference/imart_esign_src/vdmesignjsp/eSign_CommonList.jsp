<%@ page contentType="text/html; charset=UTF-8" pageEncoding="UTF-8" %>
<%@ page import="jp.co.intra_mart.foundation.security.AccessSecurityManager"%>
<%@ page import="java.util.*,
	vnm.imart.wf.addon.edp.com.DataPacket,
	vnm.imart.wf.addon.edp.com.ObjectParam,
	vnm.imart.wf.addon.edp.com.PoiUtils,vnm.imart.wf.addon.edp.com.StringUtils,
	vnm.imart.wf.addon.edp.dao.SQLStandardDBCaller,
	vnm.imart.wf.addon.edp.com.FormatStyles,
	jp.co.intra_mart.im_workflow.vnm.plugin.utility.ListAccess"
%>
<%
	String strLocalCd = AccessSecurityManager.getInstance().getSessionInfo(request, response).getLocale().toString();
    String strUserCd = AccessSecurityManager.getInstance().getSessionInfo(request, response).getUser().toString();

	DataPacket iPacket;
	DataPacket oPacket;
	ArrayList listParam;
	SQLStandardDBCaller comBO;
	Hashtable hashtable;

	/*** Danh sach van ban ***/	
	iPacket = new DataPacket();
	oPacket = new DataPacket();
	listParam = new ArrayList();
	//Thiet lap cac thong so truyen vao
	listParam.add(new ObjectParam("@sUSERID", "String", strUserCd));
	listParam.add(new ObjectParam("@sLOCALID", "String", strLocalCd));
	listParam.add(new ObjectParam("@sAction", "String", "S01"));
	listParam.add(new ObjectParam("@sDepCode", "String", ""));
	listParam.add(new ObjectParam("@sDocCode", "String", ""));
	listParam.add(new ObjectParam("@sDocSeqNo", "String", ""));
	iPacket.setProcedure("uspVDM_EDP_ESIGN_Get");
	iPacket.setInputParam(listParam);
	//Call BO, get data
	comBO = new SQLStandardDBCaller();
	comBO.setComDAO(iPacket);
	oPacket = (DataPacket) comBO.getListFromDB();
	
	ArrayList listDoc = new ArrayList();
	if (oPacket.size() > 0) {
		listDoc = (ArrayList) oPacket.get("RESULT_SET");
	}
	/*** Danh sach van ban end ***/
	
	/*** Danh sach ky duyet DT-TT ***/	
	iPacket = new DataPacket();
	oPacket = new DataPacket();
	listParam = new ArrayList();
	//Thiet lap cac thong so truyen vao
	listParam.add(new ObjectParam("@sUSERID", "String", strUserCd));
	listParam.add(new ObjectParam("@sLOCALID", "String", strLocalCd));
	listParam.add(new ObjectParam("@sAction", "String", "S02"));
	listParam.add(new ObjectParam("@sDepCode", "String", ""));
	listParam.add(new ObjectParam("@sDocCode", "String", ""));
	listParam.add(new ObjectParam("@sDocSeqNo", "String", ""));
	iPacket.setProcedure("uspVDM_EDP_ESIGN_Get");
	iPacket.setInputParam(listParam);
	//Call BO, get data
	comBO = new SQLStandardDBCaller();
	comBO.setComDAO(iPacket);
	oPacket = (DataPacket) comBO.getListFromDB();
	
	ArrayList generateGLComboList = new ArrayList();
	if (oPacket.size() > 0) {
		generateGLComboList = (ArrayList) oPacket.get("RESULT_SET");
	}
	/*** Danh sach ky duyet DT-TT end ***/
	
	/*** Danh sach ky duyet PP-TP ***/
	iPacket = new DataPacket();
	oPacket = new DataPacket();
	listParam = new ArrayList();
	//Thiet lap cac thong so truyen vao
	listParam.add(new ObjectParam("@sUSERID", "String", strUserCd));
	listParam.add(new ObjectParam("@sLOCALID", "String", strLocalCd));
	listParam.add(new ObjectParam("@sAction", "String", "S03"));
	listParam.add(new ObjectParam("@sDepCode", "String", ""));
	listParam.add(new ObjectParam("@sDocCode", "String", ""));
	listParam.add(new ObjectParam("@sDocSeqNo", "String", ""));
	iPacket.setProcedure("uspVDM_EDP_ESIGN_Get");
	iPacket.setInputParam(listParam);
	//Call BO, get data
	comBO = new SQLStandardDBCaller();
	comBO.setComDAO(iPacket);
	oPacket = (DataPacket) comBO.getListFromDB();
	
	ArrayList generateGRComboList = new ArrayList();
	if (oPacket.size() > 0) {
		generateGRComboList = (ArrayList) oPacket.get("RESULT_SET");
	}
	/*** Danh sach ky duyet PP-TP end ***/
	
	/*** Danh sach ky duyet GD ***/
	iPacket = new DataPacket();
	oPacket = new DataPacket();
	listParam = new ArrayList();
	//Thiet lap cac thong so truyen vao
	listParam.add(new ObjectParam("@sUSERID", "String", strUserCd));
	listParam.add(new ObjectParam("@sLOCALID", "String", strLocalCd));
	listParam.add(new ObjectParam("@sAction", "String", "S04"));
	listParam.add(new ObjectParam("@sDepCode", "String", ""));
	listParam.add(new ObjectParam("@sDocCode", "String", ""));
	listParam.add(new ObjectParam("@sDocSeqNo", "String", ""));
	iPacket.setProcedure("uspVDM_EDP_ESIGN_Get");
	iPacket.setInputParam(listParam);
	//Call BO, get data
	comBO = new SQLStandardDBCaller();
	comBO.setComDAO(iPacket);
	oPacket = (DataPacket) comBO.getListFromDB();
	
	ArrayList generateDEPComboList = new ArrayList();
	if (oPacket.size() > 0) {
		generateDEPComboList = (ArrayList) oPacket.get("RESULT_SET");
	}
	/*** Danh sach ky duyet GD end ***/
	
	/*** Danh sach ky duyet GDNM ***/
	iPacket = new DataPacket();
	oPacket = new DataPacket();
	listParam = new ArrayList();
	//Thiet lap cac thong so truyen vao
	listParam.add(new ObjectParam("@sUSERID", "String", strUserCd));
	listParam.add(new ObjectParam("@sLOCALID", "String", strLocalCd));
	listParam.add(new ObjectParam("@sAction", "String", "S05"));
	listParam.add(new ObjectParam("@sDepCode", "String", ""));
	listParam.add(new ObjectParam("@sDocCode", "String", ""));
	listParam.add(new ObjectParam("@sDocSeqNo", "String", ""));
	iPacket.setProcedure("uspVDM_EDP_ESIGN_Get");
	iPacket.setInputParam(listParam);
	//Call BO, get data
	comBO = new SQLStandardDBCaller();
	comBO.setComDAO(iPacket);
	oPacket = (DataPacket) comBO.getListFromDB();
	
	ArrayList generateHEAComboList = new ArrayList();
	if (oPacket.size() > 0) {
		generateHEAComboList = (ArrayList) oPacket.get("RESULT_SET");
	}
	/*** Danh sach ky duyet GDNM end ***/
	
	/*** Danh sach ky duyet TGD ***/
	iPacket = new DataPacket();
	oPacket = new DataPacket();
	listParam = new ArrayList();
	//Thiet lap cac thong so truyen vao
	listParam.add(new ObjectParam("@sUSERID", "String", strUserCd));
	listParam.add(new ObjectParam("@sLOCALID", "String", strLocalCd));
	listParam.add(new ObjectParam("@sAction", "String", "S06"));
	listParam.add(new ObjectParam("@sDepCode", "String", ""));
	listParam.add(new ObjectParam("@sDocCode", "String", ""));
	listParam.add(new ObjectParam("@sDocSeqNo", "String", ""));
	iPacket.setProcedure("uspVDM_EDP_ESIGN_Get");
	iPacket.setInputParam(listParam);
	//Call BO, get data
	comBO = new SQLStandardDBCaller();
	comBO.setComDAO(iPacket);
	oPacket = (DataPacket) comBO.getListFromDB();
	
	ArrayList generateCOMComboList = new ArrayList();
	if (oPacket.size() > 0) {
		generateCOMComboList = (ArrayList) oPacket.get("RESULT_SET");
	}
	/*** Danh sach ky duyet TGD end ***/
	
	/*** Thong tin nguoi dang nhap ***/
	iPacket = new DataPacket();
	oPacket = new DataPacket();
	listParam = new ArrayList();
	//Thiet lap cac thong so truyen vao
	listParam.add(new ObjectParam("@sUSERID", "String", strUserCd));
	listParam.add(new ObjectParam("@sLOCALID", "String", strLocalCd));
	listParam.add(new ObjectParam("@sAction", "String", "S07"));
	listParam.add(new ObjectParam("@sDepCode", "String", ""));
	listParam.add(new ObjectParam("@sDocCode", "String", ""));
	listParam.add(new ObjectParam("@sDocSeqNo", "String", ""));
	iPacket.setProcedure("uspVDM_EDP_ESIGN_Get");
	iPacket.setInputParam(listParam);
	//Call BO, get data
	comBO = new SQLStandardDBCaller();
	comBO.setComDAO(iPacket);
	oPacket = (DataPacket) comBO.getListFromDB();
	
	ArrayList strLoginInf = new ArrayList();
	String user_cd="", user_name="", department_short_name="";
	if (oPacket.size() > 0) {
		strLoginInf = (ArrayList) oPacket.get("RESULT_SET");
		if(strLoginInf != null && strLoginInf.size()>0){
			hashtable = (Hashtable) strLoginInf.get(0);
			user_cd = (String)hashtable.get("user_cd");
			user_name = (String)hashtable.get("user_name");
			department_short_name = (String)hashtable.get("department_short_name");
		}
	}
	/*** Thong tin nguoi dang nhap end ***/
	
	/*** Danh sach ky duyet ***/
	iPacket = new DataPacket();
	oPacket = new DataPacket();
	listParam = new ArrayList();
	//Thiet lap cac thong so truyen vao
	listParam.add(new ObjectParam("@sUSERID", "String", strUserCd));
	listParam.add(new ObjectParam("@sLOCALID", "String", strLocalCd));
	listParam.add(new ObjectParam("@sAction", "String", "S12"));
	listParam.add(new ObjectParam("@sDepCode", "String", ""));
	listParam.add(new ObjectParam("@sDocCode", "String", ""));
	listParam.add(new ObjectParam("@sDocSeqNo", "String", (String)request.getParameter("DocSeqNo")));
	iPacket.setProcedure("uspVDM_EDP_ESIGN_Get");
	iPacket.setInputParam(listParam);
	//Call BO, get data
	comBO = new SQLStandardDBCaller();
	comBO.setComDAO(iPacket);
	oPacket = (DataPacket) comBO.getListFromDB();
	
	ArrayList listArrUserCode = new ArrayList();
	String[] strArrUserCode = {"","","","","","","","","","","","",""};
	String[] strArrUserName = {"","","","","","","","","","","","",""};
	if (oPacket.size() > 0) {
		listArrUserCode = (ArrayList) oPacket.get("RESULT_SET");
		for(int i=0; i< listArrUserCode.size(); i++){
			hashtable = (Hashtable)listArrUserCode.get(i);
			strArrUserCode[i] = (String)hashtable.get("UserCd");
			strArrUserName[i] = (String)hashtable.get("UserName");
		}
	}
	/*** Danh sach ky duyet end ***/
	
	/*** Danh sach phong ban ***/
	iPacket = new DataPacket();
	oPacket = new DataPacket();
	listParam = new ArrayList();
	//Thiet lap cac thong so truyen vao
	listParam.add(new ObjectParam("@sUSERID", "String", strUserCd));
	listParam.add(new ObjectParam("@sLOCALID", "String", strLocalCd));
	listParam.add(new ObjectParam("@sAction", "String", "S13"));
	listParam.add(new ObjectParam("@sDepCode", "String", ""));
	listParam.add(new ObjectParam("@sDocCode", "String", ""));
	listParam.add(new ObjectParam("@sDocSeqNo", "String", ""));
	iPacket.setProcedure("uspVDM_EDP_ESIGN_Get");
	iPacket.setInputParam(listParam);
	//Call BO, get data
	comBO = new SQLStandardDBCaller();
	comBO.setComDAO(iPacket);
	oPacket = (DataPacket) comBO.getListFromDB();
	
	ArrayList listDept = new ArrayList();
	if (oPacket.size() > 0) {
		listDept = (ArrayList) oPacket.get("RESULT_SET");
	}
	/*** Danh sach phong ban end ***/
	
	/***Noi dung don begin***/
   	String DocCode="", DocName="", DocSeqNo="", AutonomyCode="", CreateUser="", NodeId="", ActionId="",
		DocFileName="", CreateDate="", CreateDeptCode="", Title="", NumberSeal="", EndFlag="", DeleteFlag="",
		Classify="", PageFrom="", PageTo="", SearchScope="", Prioprity="",
		DesiredDate="", CreateDeptName="", AttachedFilesName1="", AttachedFilesName2="", 
		AttachedFilesName3="", AttachedFilesName4="", AttachedFilesName5="";
		
	int DocFileId=0, AttachedFilesId1=0, AttachedFilesId2=0, AttachedFilesId3=0, AttachedFilesId4=0, AttachedFilesId5=0;
	
	iPacket = new DataPacket();
	oPacket = new DataPacket();
	listParam = new ArrayList();
	//Thiet lap cac thong so truyen vao
	listParam.add(new ObjectParam("@sUSERID", "String", strUserCd));
	listParam.add(new ObjectParam("@sLOCALID", "String", strLocalCd));
	listParam.add(new ObjectParam("@sAction", "String", "S09"));
	listParam.add(new ObjectParam("@sDepCode", "String", ""));
	listParam.add(new ObjectParam("@sDocCode", "String", ""));
	listParam.add(new ObjectParam("@sDocSeqNo", "String", (String)request.getParameter("DocSeqNo")));
	iPacket.setProcedure("uspVDM_EDP_ESIGN_Get");
	iPacket.setInputParam(listParam);
	//Call BO, get data
	comBO = new SQLStandardDBCaller();
	comBO.setComDAO(iPacket);
	oPacket = (DataPacket) comBO.getListFromDB();
	
	ArrayList listContent = new ArrayList();
	
	if (oPacket.size() > 0) {
		listContent = (ArrayList) oPacket.get("RESULT_SET");
		if(listContent.size()>0){
			hashtable = (Hashtable) listContent.get(0);
			DocCode = (String)hashtable.get("DocCode");
			DocName = (String)hashtable.get("DocName");
			DocSeqNo = (String)hashtable.get("DocSeqNo");
			EndFlag = (String)hashtable.get("EndFlag");
			DeleteFlag = (String)hashtable.get("DeleteFlag");
			AutonomyCode = (String)hashtable.get("AutonomyCode");
			CreateUser = (String)hashtable.get("CreateUser");
			CreateDeptName = (String)hashtable.get("CreateDeptName");
			CreateDate = (String)hashtable.get("CreateDate");
			DesiredDate = (String)hashtable.get("DesiredDate");
			Title = (String)hashtable.get("Title");
			NumberSeal = (String)hashtable.get("NumberSeal");
			Classify = (String)hashtable.get("Classify");
			PageFrom = (String)hashtable.get("PageFrom");
			PageTo = (String)hashtable.get("PageTo");
			SearchScope = (String)hashtable.get("SearchScope");
			Prioprity = (String)hashtable.get("Prioprity");
			ActionId = (String)hashtable.get("ActionId");
			DocFileId = StringUtils.stringToInt((String)hashtable.get("DocFileId"));
			DocFileName = (String)hashtable.get("DocFileName");
			AttachedFilesId1 = StringUtils.stringToInt((String)hashtable.get("AttachedFilesId1"));
			AttachedFilesName1 = (String)hashtable.get("AttachedFilesName1");
			AttachedFilesId2 = StringUtils.stringToInt((String)hashtable.get("AttachedFilesId2"));
			AttachedFilesName2 = (String)hashtable.get("AttachedFilesName2");
			AttachedFilesId3 = StringUtils.stringToInt((String)hashtable.get("AttachedFilesId3"));
			AttachedFilesName3 = (String)hashtable.get("AttachedFilesName3");
			AttachedFilesId4 = StringUtils.stringToInt((String)hashtable.get("AttachedFilesId4"));
			AttachedFilesName4 = (String)hashtable.get("AttachedFilesName4");
			AttachedFilesId5 = StringUtils.stringToInt((String)hashtable.get("AttachedFilesId5"));
			AttachedFilesName5 = (String)hashtable.get("AttachedFilesName5");
			NodeId = (String)hashtable.get("NodeId");
		}
	}
	
    //Thiet dinh da ngon ngu
    String[] strArrLabel = new String[100];
    if(strLocalCd.equals("en")){
		strArrLabel[0]="PHÁT HÀNH VĂN BẢN KÝ ĐIỆN TỬ";
		
		strArrLabel[1]="Bộ môn chủ quản";
		strArrLabel[2]="Loại văn bản";
		strArrLabel[3]="Số quản lý hệ thống";
		strArrLabel[4]="Bộ môn phát hành";
		strArrLabel[5]="Ngày phát hành";
		strArrLabel[6]="Người phát hành";
		strArrLabel[7]="Tiêu đề";
		strArrLabel[8]="Số quản lý tự chủ";
		strArrLabel[9]="Ngày mong muốn";
		strArrLabel[10]="Hình thức ký điện tử";
	
		strArrLabel[11]="Trang ký tự chọn";
		strArrLabel[12]="Phạm vi tra cứu";
		strArrLabel[13]="Mức độ ưu tiên";
		strArrLabel[14]="Dấu cá nhân";
		strArrLabel[15]="Ghi chú/Chỉ thị";
		strArrLabel[16]="Văn bản chính";
		strArrLabel[17]="(Dung lượng không quá 3MB)";
		strArrLabel[18]="Văn bản đính kèm";
		strArrLabel[19]="(Dung lượng không quá 5MB)";
		strArrLabel[20]="Thiết định các bước phê duyệt";

		strArrLabel[21]="Bước duyệt";
		strArrLabel[22]="Người duyệt";
		strArrLabel[23]="Tọa độ";
		strArrLabel[24]="Người duyệt (TT/TN)";
		strArrLabel[25]="Người duyệt (PP/TP)";
		strArrLabel[26]="Người duyệt (GĐ)";
		strArrLabel[27]="Người duyệt (GĐNM)";
		strArrLabel[28]="Người duyệt (TGĐ)";
		strArrLabel[29]="---Tất cả---";
		strArrLabel[30]="---Chọn---";
		
		strArrLabel[31]="Tải văn bản mẫu";
		strArrLabel[32]="Ký trang đầu";
		strArrLabel[33]="Ký trang cuối";
		strArrLabel[34]="Ký lập lại mỗi trang";
		strArrLabel[35]="Ký trang tự chọn";
		strArrLabel[36]="BM chủ quản/BM phát hành/User duyệt đơn";
		strArrLabel[37]="BM phát hành/User duyệt đơn";
		strArrLabel[38]="User duyệt đơn";
		strArrLabel[39]="Bình thường";
		strArrLabel[40]="Khẩn cấp";
		
		strArrLabel[41]="Dấu thường (Tên-Mã số nhân viên)";
		strArrLabel[42]="Dấu có ngày tháng (Tên phòng ban)";
		strArrLabel[43]="Dấu có ngày tháng (Tên công ty)";
		strArrLabel[44]="Lưu ý:";
		strArrLabel[45]="1. Quy trình ký điện tử duyệt theo thứ tự đã chọn";
		strArrLabel[46]="2. Dấu mộc của người duyệt sẽ đóng từ bên phải qua trái của văn bản chính dựa vào thứ tự đã chọn";
		
		strArrLabel[47]="TRA CỨU VĂN BẢN KÝ ĐIỆN TỬ";
		strArrLabel[48]="Trạng thái xử lý";
		strArrLabel[49]="Người đang xử lý";
		strArrLabel[50]="Văn bản";
		strArrLabel[51]="Độ ưu tiên";
		strArrLabel[52]="Số quản lý";
		strArrLabel[53]="Số tự chủ";
		strArrLabel[54]="Bộ môn PH";
		strArrLabel[55]="Người PH";
		strArrLabel[56]="Ngày PH";
		strArrLabel[57]="Người đang XL";
		strArrLabel[58]="Bước đang XL";
		strArrLabel[59]="Ngày nhận XL";
		strArrLabel[60]="Đang xử lý";
		strArrLabel[61]="Hoàn tất";
		strArrLabel[62]="Hủy/Xóa";
		strArrLabel[63]="Tìm kiếm";
		strArrLabel[64]="Xuất Excel";
		strArrLabel[65]="XỬ LÝ VĂN BẢN KÝ ĐIỆN TỬ";
		strArrLabel[66]="Phát hành";
		strArrLabel[67]="Tái phát hành";
		strArrLabel[68]="Đóng đơn";
		strArrLabel[69]="Duyệt";
		strArrLabel[70]="Hủy";
		strArrLabel[71]="Trả bước phát hành";
		strArrLabel[72]="Trả bước trước";
		strArrLabel[73]="Quy trình và ký lục xử lý";
		strArrLabel[74]="VĂN BẢN KÝ ĐIỆN TỬ";
		strArrLabel[75]="Cài đặt để phát hành. Tiếp tục?";
		strArrLabel[76]="Cài đặt để tái phát hành. Tiếp tục?";
		strArrLabel[77]="Cài đặt để duyệt. Tiếp tục?";
		strArrLabel[78]="Cài đặt để trả về bước phát hành. Tiếp tục?";
		strArrLabel[79]="Cài đặt để trả về bước trước. Tiếp tục?";
		strArrLabel[80]="Cài đặt để đóng đơn. Tiếp tục?";
		strArrLabel[81]="Cài đặt để hủy đơn. Tiếp tục?";
	}
	else{
		strArrLabel[0]="電子文書発行";
		
		strArrLabel[1]="主管部門";
		strArrLabel[2]="文書類";
		strArrLabel[3]="システム管理No.";
		strArrLabel[4]="発行部門";
		strArrLabel[5]="発行日";
		strArrLabel[6]="発行者";
		strArrLabel[7]="案件名";
		strArrLabel[8]="部門管理No．";
		strArrLabel[9]="承認希望日";
		strArrLabel[10]="ページNo.承認選定";
	
		strArrLabel[11]="ページNo.承認別選定";
		strArrLabel[12]="範囲確認";
		strArrLabel[13]="優先度";
		strArrLabel[14]="判子種";
		strArrLabel[15]="備考／指示";
		strArrLabel[16]="本文書";
		strArrLabel[17]="(容量が３Mb以下)";
		strArrLabel[18]="添付文書";
		strArrLabel[19]="(容量は５Mb以下";
		strArrLabel[20]="承認者設定";

		strArrLabel[21]="職位";
		strArrLabel[22]="承認氏名";
		strArrLabel[23]="承認場所";
		strArrLabel[24]="承認（組長／シフト長）";
		strArrLabel[25]="承認（副課長／課長）";
		strArrLabel[26]="承認（部長）";
		strArrLabel[27]="承認（工場長）";
		strArrLabel[28]="承認（社長）";
		strArrLabel[29]="---全部---";
		strArrLabel[30]="---選択---";
		
		strArrLabel[31]="フォームドンロード";
		strArrLabel[32]="初ページ承認";
		strArrLabel[33]="最後べーじ承認";
		strArrLabel[34]="毎ページ承認";
		strArrLabel[35]="別ページ承認";
		strArrLabel[36]="主管部門／発行部門／承認者";
		strArrLabel[37]="発行部門／承認者";
		strArrLabel[38]="承認者";
		strArrLabel[39]="普通";
		strArrLabel[40]="緊急";
		
		strArrLabel[41]="普通判子（氏名／社員No.）";
		strArrLabel[42]="別１判子（部門名含む）";
		strArrLabel[43]="別２判子（VDM含む）";
		strArrLabel[44]="注意";
		strArrLabel[45]="1. 承認者を選択より、承認プロ―になる。";
		strArrLabel[46]="2. 承認者の判子位置が右側から左側に表示される。";
		
		strArrLabel[47]="電子文書確認";
		strArrLabel[48]="状況処理";
		strArrLabel[49]="処理中の承認者";
		strArrLabel[50]="文書";
		strArrLabel[51]="優先度";
		strArrLabel[52]="管理No.";
		strArrLabel[53]="部門管理No.";
		strArrLabel[54]="発行部門";
		strArrLabel[55]="発行者";
		strArrLabel[56]="発行日";
		strArrLabel[57]="処理中承認者";
		strArrLabel[58]="処理中ステップ";
		strArrLabel[59]="処理中日";
		strArrLabel[60]="処理中";
		strArrLabel[61]="完了";
		strArrLabel[62]="キャンセル／削除";
		strArrLabel[63]="検索";
		strArrLabel[64]="Excelドンロード";
		strArrLabel[65]="電子文書処理";
		strArrLabel[66]="申請";
		strArrLabel[67]="再発行";
		strArrLabel[68]="完了";
		strArrLabel[69]="承認";
		strArrLabel[70]="キャンセル";
		strArrLabel[71]="指定者に差し戻し";
		strArrLabel[72]="前承認者に差し戻し";
		strArrLabel[73]="承認履歴検索";
		strArrLabel[74]="電子文書";
		strArrLabel[75]="申請します。よろしいですか？";
		strArrLabel[76]="再申請します。よろしいですか？";
		strArrLabel[77]="承認します。よろしいですか？";
		strArrLabel[78]="差戻しします。よろしいですか？";
		strArrLabel[79]="差戻しします。よろしいですか？";
		strArrLabel[80]="差戻しします。よろしいですか？";
		strArrLabel[81]="取止めします。よろしいですか？";
	}
%>
<html>
<head>
<meta http-equiv='Content-Type' content='text/html; charset=UTF-8'>
</head>
<body>
</body>
</html>