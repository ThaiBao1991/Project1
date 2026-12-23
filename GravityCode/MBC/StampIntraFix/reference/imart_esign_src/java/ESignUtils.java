package vnm.imart.wf.addon.edp.com;
 
import java.awt.Color;
import java.awt.FontMetrics;
import java.awt.Graphics;
import java.awt.Graphics2D;
import java.awt.image.BufferedImage;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.net.URL;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Date;
import java.util.HashMap;
import java.util.Hashtable;
import java.util.Map;

import javax.imageio.ImageIO;

import vn.com.nttdata.imart.wf.addon.WFConfiguration;
import vnm.imart.wf.addon.edp.com.MyLocationTextExtractionStrategy;

import java.awt.Font;
 
import com.itextpdf.text.Annotation;
import com.itextpdf.text.BaseColor;
import com.itextpdf.text.Chunk;
import com.itextpdf.text.Document;
import com.itextpdf.text.DocumentException;
import com.itextpdf.text.Element;
import com.itextpdf.text.Image;
import com.itextpdf.text.Paragraph;
import com.itextpdf.text.Phrase;
import com.itextpdf.text.Rectangle;
import com.itextpdf.text.Font.FontFamily;
import com.itextpdf.text.pdf.BarcodeQRCode;
import com.itextpdf.text.pdf.BaseFont;
import com.itextpdf.text.pdf.ColumnText;
import com.itextpdf.text.pdf.PdfAction;
import com.itextpdf.text.pdf.PdfAnnotation;
import com.itextpdf.text.pdf.PdfContentByte;
import com.itextpdf.text.pdf.PdfReader;
import com.itextpdf.text.pdf.PdfStamper;
import com.itextpdf.text.pdf.PdfWriter;
import com.itextpdf.text.pdf.parser.Line;
import com.itextpdf.text.pdf.parser.PdfTextExtractor;
import com.itextpdf.text.pdf.qrcode.CharacterSetECI;
import com.itextpdf.text.pdf.qrcode.EncodeHintType;
import com.itextpdf.text.pdf.qrcode.ErrorCorrectionLevel;
 

 
public class ESignUtils {  
    public static boolean createSign(String sEmpName, String sEmpCd, String sDate, String sRootNewFilePath, String sNewFileName){
    	boolean isSign = false;;
    	try{
    		String strFrameFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" + File.separator + "frame" + File.separator + "SignFrame.png";
    		String strNewFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + sRootNewFilePath;
    		
    		File fNewPath = new File(strNewFilePath);
    		if(!fNewPath.exists()){
    			fNewPath.mkdirs();
    		}
    		
    		BufferedImage image = ImageIO.read(new File(strFrameFilePath));
    		
		    Graphics g = image.getGraphics();
		    
		    //Line 1: Name
		    Font font1;
		    int y1;
		    if(!sEmpCd.equals("")){
		    	font1 = new Font("Times New Roman", Font.PLAIN, 10);
		    	y1 = 21;
		    }
		    else{
		    	font1 = new Font("MS Gothic Regular", Font.PLAIN, 13);
		    	y1 = 23;
		    }
		    // Get the FontMetrics
		    FontMetrics metrics1 = g.getFontMetrics(font1);
		    // Determine the X coordinate for the text
		    int x1 = (image.getWidth() - metrics1.stringWidth(sEmpName)) / 2;
		    // Determine the Y coordinate for the text (note we add the ascent, as in java 2d 0 is top of the screen)
		    //int y = ((image.getHeight() - metrics.getHeight()) / 2) + metrics.getAscent();		    
		    
		    g.setFont(font1);
		    g.setColor(Color.RED);
		    g.drawString(sEmpName, x1, y1);
		    
		    //Line 2: Employee Code
		    if(!sEmpCd.equals("")){
			    Font font2 = new Font("Times New Roman", Font.PLAIN, 9);
			    FontMetrics metrics2 = g.getFontMetrics(font2);
			    int y2=32;
			    int x2 = (image.getWidth() - metrics2.stringWidth(sEmpCd)) / 2;
			    
			    g.setFont(font2);
			    g.setColor(Color.RED);
			    g.drawString(sEmpCd, x2, y2);
		    }
		    
		    //Line 3: Sign date
		    //Font font3 = new Font("Arial", Font.PLAIN, 9);
		    Font font3 = new Font("Arial", Font.PLAIN, 8);
		    FontMetrics metrics3 = g.getFontMetrics(font3);
		    int y3=49;
		    int x3 = (image.getWidth() - metrics3.stringWidth(sDate)) / 2;
		    
		    g.setFont(font3);
		    g.drawString(sDate, x3, y3);
		    g.dispose();
		    
		    //System.out.println("UtilsstrNewFilePath: " + strNewFilePath + File.separator + sNewFileName);
		    
		    ImageIO.write(image, "png", new File(strNewFilePath + File.separator + sNewFileName));
		    
		    isSign = true;
    	}
    	catch(Exception ex){
    		ex.printStackTrace();
    	}
    	return isSign;
    }
    
    //Stamp for manager
    public static boolean createSignLevel01(String sStampText1, String sStampText2, int iStampType, String sDate, String sRootNewFilePath, String sNewFileName){
    	boolean isSign = false;;
    	try{
    		String strFrameFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" + File.separator + "frame" + File.separator + "SignFrame_01.png";
    		String strNewFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + sRootNewFilePath;
    		
    		File fNewPath = new File(strNewFilePath);
    		if(!fNewPath.exists()){
    			fNewPath.mkdirs();
    		}
    		
    		BufferedImage image = ImageIO.read(new File(strFrameFilePath));
    		
		    Graphics g = image.getGraphics();
		    
		    //Line 1: Name
		    Font font1;
		    int y1;
		    if(iStampType == 1){
		    	font1 = new Font("Arial", Font.PLAIN, 14);
		    	y1 = 83;
		    }
		    else{
		    	font1 = new Font("MS Gothic Regular", Font.PLAIN, 14);
		    	y1 = 83;
		    }
		    // Get the FontMetrics
		    FontMetrics metrics1 = g.getFontMetrics(font1);
		    // Determine the X coordinate for the text
		    int x1 = (image.getWidth() - metrics1.stringWidth(sStampText1)) / 2;
		    // Determine the Y coordinate for the text (note we add the ascent, as in java 2d 0 is top of the screen)
		    //int y = ((image.getHeight() - metrics.getHeight()) / 2) + metrics.getAscent();		    
		    
		    g.setFont(font1);
		    g.setColor(Color.RED);
		    g.drawString(sStampText1, x1, y1);
		    
		    //Line 2: Date
		    Font font2 = new Font("Arial", Font.PLAIN, 12);
		    FontMetrics metrics2 = g.getFontMetrics(font2);
		    int y2=55;
		    int x2 = (image.getWidth() - metrics2.stringWidth(sDate)) / 2;
		    
		    g.setFont(font2);
		    g.setColor(Color.RED);
		    g.drawString(sDate, x2, y2);
		    
		    //Line 3: Dept/Position
		    if(sStampText2.length()<=5){
		    	Font font3 = new Font("MS Gothic Regular", Font.PLAIN, 12);
			    FontMetrics metrics3 = g.getFontMetrics(font3);
			    int y3=25;
			    int x3 = (image.getWidth() - metrics3.stringWidth(sStampText2)) / 2;
			    
			    g.setFont(font3);
			    g.drawString(sStampText2, x3, y3);
		    }
		    //Lon hon 5 ky tu thi ngat lam 2 dong
		    else{
		    	String sStampText2_1 = sStampText2.substring(0, 2);
		    	Font font3 = new Font("MS Gothic Regular", Font.PLAIN, 12);
			    FontMetrics metrics3 = g.getFontMetrics(font3);
			    int y3=16;
			    int x3 = (image.getWidth() - metrics3.stringWidth(sStampText2_1)) / 2;
			    
			    g.setFont(font3);
			    g.drawString(sStampText2_1, x3, y3);
			    
			    String sStampText2_2 = sStampText2.substring(2, sStampText2.length());
		    	Font font4 = new Font("MS Gothic Regular", Font.PLAIN, 12);
			    FontMetrics metrics4 = g.getFontMetrics(font4);
			    int y4=29;
			    int x4 = (image.getWidth() - metrics4.stringWidth(sStampText2_2)) / 2;
			    
			    g.setFont(font4);
			    g.drawString(sStampText2_2, x4, y4);
		    }
		    
		    g.dispose();
		    
		    ImageIO.write(image, "png", new File(strNewFilePath + File.separator + sNewFileName));
		    
		    isSign = true;
    	}
    	catch(Exception ex){
    		ex.printStackTrace();
    	}
    	return isSign;
    }
    
    //Stamp for leader
    public static boolean createSignLevel03(String sStampText1, String sStampText2, int iStampType, String sDate, String sRootNewFilePath, String sNewFileName){
    	boolean isSign = false;;
    	try{
    		String strFrameFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" + File.separator + "frame" + File.separator + "SignFrame_03.png";
    		String strNewFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + sRootNewFilePath;
    		
    		File fNewPath = new File(strNewFilePath);
    		if(!fNewPath.exists()){
    			fNewPath.mkdirs();
    		}
    		
    		BufferedImage image = ImageIO.read(new File(strFrameFilePath));
    		
		    Graphics g = image.getGraphics();
		    
		    String[] sArrUserName = sStampText1.split(" ");
		    
		    //Line 1: Name 
		    Font font1 = new Font("Arial", Font.PLAIN, 14);
		    int y1 = 63;
		   
		    // Get the FontMetrics
		    FontMetrics metrics1 = g.getFontMetrics(font1);
		    // Determine the X coordinate for the text
		    int x1 = (image.getWidth() - metrics1.stringWidth(sArrUserName[0])) / 2;
		    // Determine the Y coordinate for the text (note we add the ascent, as in java 2d 0 is top of the screen)
		    //int y = ((image.getHeight() - metrics.getHeight()) / 2) + metrics.getAscent();		    
		    
		    g.setFont(font1);
		    g.setColor(Color.RED);
		    g.drawString(sArrUserName[0], x1, y1);
		  
		    //MSNV
		    if(sArrUserName.length == 2){
		    	Font font2 = new Font("Arial", Font.PLAIN, 14);
			    int y2 = 80;
			   
			    // Get the FontMetrics
			    FontMetrics metrics2 = g.getFontMetrics(font2);
			    // Determine the X coordinate for the text
			    int x2 = (image.getWidth() - (metrics2.stringWidth(sArrUserName[1]) - 1)) / 2;
//			    System.out.println("x2: " + x2);
//			    System.out.println("image.getWidth(): " + image.getWidth());
//			    System.out.println("metrics2.stringWidth(sArrUserName[1]):" + metrics2.stringWidth(sArrUserName[1]));
			    // Determine the Y coordinate for the text (note we add the ascent, as in java 2d 0 is top of the screen)
			    //int y = ((image.getHeight() - metrics.getHeight()) / 2) + metrics.getAscent();		    
			    
			    g.setFont(font2);
			    g.setColor(Color.RED);
			    g.drawString(sArrUserName[1], x2, y2);
		    }
		    
		    //Line 3: Dept/Position
		    if(sStampText2.length()<=5){
		    	Font font3 = new Font("MS Gothic Regular", Font.PLAIN, 12);
			    FontMetrics metrics3 = g.getFontMetrics(font3);
			    int y3=40;
			    int x3 = (image.getWidth() - metrics3.stringWidth(sStampText2)) / 2;
			    
			    g.setFont(font3);
			    g.drawString(sStampText2, x3, y3);
		    }
		    //Lon hon 5 ky tu thi ngat lam 2 dong
		    else{
		    	String sStampText2_1 = sStampText2.substring(0, 2);
		    	Font font3 = new Font("MS Gothic Regular", Font.PLAIN, 12);
			    FontMetrics metrics3 = g.getFontMetrics(font3);
			    int y3=28;
			    int x3 = (image.getWidth() - metrics3.stringWidth(sStampText2_1)) / 2;
			    
			    g.setFont(font3);
			    g.drawString(sStampText2_1, x3, y3);
			    
			    String sStampText2_2 = sStampText2.substring(2, sStampText2.length());
		    	Font font4 = new Font("MS Gothic Regular", Font.PLAIN, 12);
			    FontMetrics metrics4 = g.getFontMetrics(font4);
			    int y4=44;
			    int x4 = (image.getWidth() - metrics4.stringWidth(sStampText2_2)) / 2;
			    
			    g.setFont(font4);
			    g.drawString(sStampText2_2, x4, y4);
		    }
		    
		    g.dispose();
		    
		    ImageIO.write(image, "png", new File(strNewFilePath + File.separator + sNewFileName));
		    
		    isSign = true;
    	}
    	catch(Exception ex){
    		ex.printStackTrace();
    	}
    	return isSign;
    }
    
    //Stamp for normal employee
    public static boolean createSignLevel00(String sStampText1, String sStampText2, int iStampType, String sDate, String sRootNewFilePath, String sNewFileName){
    	boolean isSign = false;;
    	try{
    		String strFrameFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" + File.separator + "frame" + File.separator + "SignFrame_00.png";
    		String strNewFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + sRootNewFilePath;
    		
    		File fNewPath = new File(strNewFilePath);
    		if(!fNewPath.exists()){
    			fNewPath.mkdirs();
    		}
    		
    		BufferedImage image = ImageIO.read(new File(strFrameFilePath));
    		
		    Graphics g = image.getGraphics();
		    
		    String[] sArrUserName = sStampText1.split(" ");
		    
		    //Line 1: Name 
		    Font font1 = new Font("Arial", Font.PLAIN, 14);
		    int y1 = 40;
		   
		    // Get the FontMetrics
		    FontMetrics metrics1 = g.getFontMetrics(font1);
		    // Determine the X coordinate for the text
		    int x1 = (image.getWidth() - metrics1.stringWidth(sArrUserName[0])) / 2;
		    // Determine the Y coordinate for the text (note we add the ascent, as in java 2d 0 is top of the screen)
		    //int y = ((image.getHeight() - metrics.getHeight()) / 2) + metrics.getAscent();		    
		    
		    g.setFont(font1);
		    g.setColor(Color.RED);
		    g.drawString(sArrUserName[0], x1, y1);
		  
		    //MSNV
		    if(sArrUserName.length == 2){
		    	Font font2 = new Font("Arial", Font.PLAIN, 14);
			    int y2 = 65;
			   
			    // Get the FontMetrics
			    FontMetrics metrics2 = g.getFontMetrics(font2);
			    // Determine the X coordinate for the text
			    int x2 = (image.getWidth() - (metrics1.stringWidth(sArrUserName[1])-1)) / 2;
			    // Determine the Y coordinate for the text (note we add the ascent, as in java 2d 0 is top of the screen)
			    //int y = ((image.getHeight() - metrics.getHeight()) / 2) + metrics.getAscent();		    
			    
			    g.setFont(font2);
			    g.setColor(Color.RED);
			    g.drawString(sArrUserName[1], x2, y2);
		    }
		    
		    g.dispose();
		    
		    ImageIO.write(image, "png", new File(strNewFilePath + File.separator + sNewFileName));
		    
		    isSign = true;
    	}
    	catch(Exception ex){
    		ex.printStackTrace();
    	}
    	return isSign;
    }
    
    public static boolean createSignLevel00_Sample(String sStampText1, String sStampText2, int iStampType, String sDate, String sRootNewFilePath, String sNewFileName){
    	boolean isSign = false;;
    	try{
    		String strFrameFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" + File.separator + "frame" + File.separator + "FrameSignSample.png";
    		String strNewFilePath = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + sRootNewFilePath;
    		
    		File fNewPath = new File(strNewFilePath);
    		if(!fNewPath.exists()){
    			fNewPath.mkdirs();
    		}
    		
    		BufferedImage image = ImageIO.read(new File(strFrameFilePath));
    		
		    Graphics g = image.getGraphics();
		     
		    String[] sArrUserName = sStampText1.split(" ");
		    
		    //Line 1: Name 
		    Font font1 = new Font("Arial", Font.PLAIN, 14);
		    int y1 = 63;
		   
		    // Get the FontMetrics
		    FontMetrics metrics1 = g.getFontMetrics(font1);
		    // Determine the X coordinate for the text
		    int x1 = (image.getWidth() - metrics1.stringWidth(sArrUserName[0])) / 2;
		    // Determine the Y coordinate for the text (note we add the ascent, as in java 2d 0 is top of the screen)
		    //int y = ((image.getHeight() - metrics.getHeight()) / 2) + metrics.getAscent();		    
		    
		    g.setFont(font1);
		    g.setColor(Color.RED);
		    g.drawString(sArrUserName[0], x1, y1);
		  
		    //MSNV
		    if(sArrUserName.length == 2){
		    	Font font2 = new Font("Arial", Font.PLAIN, 14);
			    int y2 = 80;
			   
			    // Get the FontMetrics
			    FontMetrics metrics2 = g.getFontMetrics(font2);
			    // Determine the X coordinate for the text
			    int x2 = (image.getWidth() - (metrics2.stringWidth(sArrUserName[1]) - 1)) / 2;
//			    System.out.println("x2: " + x2);
//			    System.out.println("image.getWidth(): " + image.getWidth());
//			    System.out.println("metrics2.stringWidth(sArrUserName[1]):" + metrics2.stringWidth(sArrUserName[1]));
			    // Determine the Y coordinate for the text (note we add the ascent, as in java 2d 0 is top of the screen)
			    //int y = ((image.getHeight() - metrics.getHeight()) / 2) + metrics.getAscent();		    
			    
			    g.setFont(font2);
			    g.setColor(Color.RED);
			    g.drawString(sArrUserName[1], x2, y2);
		    }
		    
		    //Sample
		    sStampText2 = "(Sample)";
		    Font font3 = new Font("Arial", Font.PLAIN, 12);
		    FontMetrics metrics3 = g.getFontMetrics(font3);
		    int y3=40;
		    int x3 = (image.getWidth() - metrics3.stringWidth(sStampText2)) / 2;
		    
		    g.setFont(font3);
		    g.drawString(sStampText2, x3, y3);
		    
		    g.dispose();
		    
		    ImageIO.write(image, "png", new File(strNewFilePath + File.separator + sNewFileName));
		    
		    isSign = true;
    	}
    	catch(Exception ex){
    		ex.printStackTrace();
    	}
    	return isSign;
    }
    
    /**
     * Manipulates a PDF file src with the file dest as result
     * @param src the original PDF
     * @param dest the resulting PDF
     * @iSignType 1: sign first page, 2: sign last page, 3: sign all page
     * @throws IOException
     * @throws DocumentException
     */
    public static boolean stampEsign(String src, String dest, int MainFileCode, String sFileName, int iEDocKey, String sSysNo, String sCusNo, int iScaleNo, int iSignType, int iSignFromPage, int iSignToPage, String sSpecifedPage, String sTitle, ArrayList<Hashtable<String, String>> listSignDetail, String sEsignString)
        throws IOException, DocumentException {
    	boolean iStamp = false;
    	try{
    			PdfReader.unethicalreading = true; //bo qua password
		    	PdfReader reader = new PdfReader(WFConfiguration.GetKey("VNM_PARAM001") + src + File.separator + MainFileCode + ".pdf");
		        PdfStamper stamper = new PdfStamper(reader, new FileOutputStream(WFConfiguration.GetKey("VNM_PARAM001") + src + File.separator + "F" + MainFileCode + ".pdf"));
		        
		        int iTotalPages = reader.getNumberOfPages();
		        /*Rectangle pageSize = reader.getPageSizeWithRotation(1);
		        float iPageHeight = pageSize.getHeight();
	    		float iPageWidth = pageSize.getWidth();*/
		        
		        String[] sArrFileSign = new String[listSignDetail.size()];
		       
		        //Tao file chu ky 
		        for(int x=0; x<listSignDetail.size(); x++){
	        		Hashtable hashtable = (Hashtable)listSignDetail.get(x);
	        		
	        		String sRealSignPath = "temp_folder" + File.separator + "esign" + File.separator + "realsign";
	        		String sRealFileName = sSysNo.replaceAll("-", "") + "f" + (String)hashtable.get("StepCd") + ".png";
	        		
	        		/*String sUserName = (String)hashtable.get("RealApproveName");
	        		String[] sArrUserName = sUserName.split(" ");
					String sSignName = "", sSignEmpCode = "";
					if(sArrUserName.length == 2){
						sSignName = sArrUserName[0].trim();
						sSignEmpCode = sArrUserName[1].trim();
					}
					else{
						sSignName = sUserName;
						sSignEmpCode = "";
					}
	        		
	        		createSign(sSignName, sSignEmpCode, 
	        						(String)hashtable.get("ApproveDate"), sRealSignPath, sRealFileName);*/
	        		
	        		int iStampType = StringUtils.stringToInt((String)hashtable.get("StampType"));
	        		String sStampText1 = (String)hashtable.get("RealApproveText1");
	        		String sStampText2 = (String)hashtable.get("RealApproveText2");
	        		String sDate = (String)hashtable.get("ApproveDate");
	        		Date dDate = new SimpleDateFormat("yyyy/MM/dd").parse(sDate);  
	        		sDate = new SimpleDateFormat("dd-MMM-yyyy").format(dDate).toString().toUpperCase();
	        		
	        		//Cap quan ly
					if(iStampType == 1 || iStampType == 2){
						createSignLevel01(sStampText1, sStampText2, iStampType, sDate, sRealSignPath, sRealFileName);
					}
					//GL, TC
					else if(iStampType == 3){
						createSignLevel03(sStampText1, sStampText2, iStampType, sDate, sRealSignPath, sRealFileName);
					}
					//NV
					else{
						createSignLevel00(sStampText1, sStampText2, iStampType, sDate, sRealSignPath, sRealFileName); 
					}
					sArrFileSign[x] = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + sRealSignPath + File.separator + sRealFileName;
	        	}
		        
		        BaseFont bf_times = BaseFont.createFont("C:\\Windows\\Fonts\\arialbd.ttf", BaseFont.IDENTITY_H, BaseFont.EMBEDDED);
		        
		    	//Barcode xac nhan
				Map<EncodeHintType, Object> paramQR = new HashMap<EncodeHintType, Object>();
				paramQR.put(EncodeHintType.CHARACTER_SET, CharacterSetECI.getCharacterSetECIByName("UTF-8"));
				paramQR.put(EncodeHintType.ERROR_CORRECTION, ErrorCorrectionLevel.M);
				BarcodeQRCode qrCodigo = new BarcodeQRCode("[" + sSysNo + "] [" + sCusNo + "] [" + iEDocKey + "] [" + sTitle + "] [PrimaryFile_" + MainFileCode + "_" + sFileName + "] [" + new SimpleDateFormat("yyyyMMdd").format(new Date()) + "]" + " [" + sEsignString + "]", 30, 30, paramQR);
	
				Image imgBarCode = qrCodigo.getImage();
				imgBarCode.scaleAbsolute(25, 25);
		        
		        //Dua chu ky vo trang pdf
		        for(int i=0; i<iTotalPages; i++){
		        	PdfContentByte canvas = stamper.getOverContent(i+1);
		        	
		        	Rectangle pageSize = reader.getPageSizeWithRotation(i+1);
			        float iPageHeight = pageSize.getHeight();
		    		float iPageWidth = pageSize.getWidth();
		    		
		    		imgBarCode.setAbsolutePosition(iPageWidth- 28, iPageHeight- 28);
		        	
		    		if( 		(iSignType == 1 && (i+1)==1) //Ky trang dau
	        				|| (iSignType == 2 && (i+1) == iTotalPages) //Ky trang cuoi
	        				|| iSignType == 3 //Ky tat ca cac trang
	        				|| (iSignType == 4 && (i+1)>=iSignFromPage && (i+1) <= iSignToPage) //Ky tu trang den trang
	        				|| (iSignType == 5 && ("," + sSpecifedPage + ",").indexOf("," + String.valueOf(i+1) + ",")>-1) //Ky trang chi dinh
	        		){
			        	for(int x=0; x<listSignDetail.size(); x++){
			        		Hashtable hashtable = (Hashtable)listSignDetail.get(x);
			        		
			        		int iPointX = StringUtils.stringToInt((String)hashtable.get("PointX"), 0);
			        		int iPointY = StringUtils.stringToInt((String)hashtable.get("PointY"), 0);
			        		
			        		Image imgStamp = Image.getInstance(sArrFileSign[x]);
			        		imgStamp.scaleAbsolute(iScaleNo,iScaleNo);
			        		imgStamp.setAbsolutePosition(iPointX, iPointY);
			    			canvas.addImage(imgStamp);
			        	}
		        	}
		    		/***
		        	 * 2022/02/24
		        	 * Them TH ky dua tren ky tu dac biet
		        	 */
		        	else if(iSignType == 6 || iSignType == 7){
		        		for(int x=0; x<listSignDetail.size(); x++){
		        			Hashtable hashtable = (Hashtable)listSignDetail.get(x);
		        			
		        			String sStepCd = (String)hashtable.get("StepCd");
		        			String sSearchText = "";
		        			if(sStepCd.equals("01")){
		        				sSearchText = "Ⅰ";
		        			}
		        			else if(sStepCd.equals("02")){
		        				sSearchText = "Ⅱ";
		        			}
		        			else if(sStepCd.equals("03")){
		        				sSearchText = "Ⅲ";
		        			}
		        			else if(sStepCd.equals("04")){
		        				sSearchText = "Ⅸ";
		        			}
		        			else if(sStepCd.equals("05")){
		        				sSearchText = "Ⅴ";
		        			}
		        			else if(sStepCd.equals("06")){
		        				sSearchText = "Ⅵ";
		        			}
		        			else if(sStepCd.equals("07")){
		        				sSearchText = "Ⅶ";
		        			}
		        			else if(sStepCd.equals("08")){
		        				sSearchText = "Ⅷ";
		        			}
		        			else if(sStepCd.equals("09")){
		        				sSearchText = "Ⅸ";
		        			}
		        			else if(sStepCd.equals("10")){
		        				sSearchText = "Ⅹ";
		        			}
		        			else if(sStepCd.equals("99")){
		        				sSearchText = "Ë";
		        			}
		        			
		        	        //Create an instance of our strategy
		        	    	MyLocationTextExtractionStrategy t = new MyLocationTextExtractionStrategy(sSearchText);
		        	    	
		        	        //Parse page 1 of the document above
		        	    	PdfTextExtractor.getTextFromPage(reader, i+1, t);
		        	    	
		        	        //Loop through each chunk found
		        	    	for(int y=0; y < t.objPixels.size(); y++){
		        	    		Hashtable<String,String> myHash = new Hashtable<String,String>();
		        	    		myHash = t.objPixels.get(y);
		        	    		
		        	    		/*System.out.println(String.format("Found text {%s} at {%s}x{%s}x{%s}x{%s}", (String)myHash.get("TEXT"), (String)myHash.get("X1"), (String)myHash.get("Y1"), 
		        	    																					(String)myHash.get("X2"), (String)myHash.get("Y2")));*/
		        	    		
		        	    		int iPointX = (int)StringUtils.stringToFloat((String)myHash.get("X1"),0);
		        	    		int iPointY = (int)StringUtils.stringToFloat((String)myHash.get("Y1"),0);
		        	    		
		        	    		if(iPointX>0 && iPointY>0){
		        	    			Image imgStamp = Image.getInstance(sArrFileSign[x]);
					        		imgStamp.scaleAbsolute(iScaleNo,iScaleNo);
					        		imgStamp.setAbsolutePosition(iPointX, iPointY);
					    			canvas.addImage(imgStamp);
		        	    		}
		        	    		if(iSignType == 6){
		        	    			break;
		        	    		}
		        	    	}
			        		
			        		//int iPointX = StringUtils.stringToInt((String)hashtable.get("PointX"), 0);
			        		//int iPointY = StringUtils.stringToInt((String)hashtable.get("PointY"), 0);
			        	}
		        	}
		    		
		    		//Ma so don goc phai man hinh
		        	String sCode = sSysNo + " " + sCusNo;
		        	
		        	int iBlankWidth = 130;
		        	
		        	if(!sCusNo.trim().equals("")){
		        		iBlankWidth = 200;
		        	}
		        	
		        	canvas.rectangle(10, iPageHeight - 20, iBlankWidth, 10);
		        	canvas.setColorFill(BaseColor.WHITE);
		        	canvas.fill();
		        	
		        	canvas.beginText();
	    			canvas.setFontAndSize(bf_times, 10);
	    			canvas.setColorFill(new BaseColor(0,0,0));
	    			canvas.showTextAligned(PdfContentByte.ALIGN_LEFT, sCode, 10, iPageHeight - 18, 0);
	    			canvas.endText();
	    			
					canvas.addImage(imgBarCode);
		        }
		         
		        stamper.close();
		        reader.close();
		        iStamp = true;
	    	}
		    catch(Exception ex){
		    	ex.printStackTrace();
		    }
		    return iStamp;
	    }
    
    public static boolean stampUnfinishEsign(String src, String dest, int MainFileCode, String sFileName, int iEDocKey, String sSysNo, String sCusNo, int iScaleNo, int iSignType, int iSignFromPage, int iSignToPage, String sSpecifedPage, ArrayList<Hashtable<String, String>> listSignDetail)
    throws IOException, DocumentException {
	boolean iStamp = false;
	try{
			PdfReader.unethicalreading = true; //bo qua password
	    	PdfReader reader = new PdfReader(WFConfiguration.GetKey("VNM_PARAM001") + src + File.separator + MainFileCode + ".pdf");
	        PdfStamper stamper = new PdfStamper(reader, new FileOutputStream(WFConfiguration.GetKey("VNM_PARAM001") + src + File.separator + "T" + MainFileCode + ".pdf"));
	        
	        int iTotalPages = reader.getNumberOfPages();
	        //Rectangle pageSize = reader.getPageSizeWithRotation(1);
	        
	        String[] sArrFileSign = new String[listSignDetail.size()];
	       
	        //Tao file chu ky 
	        for(int x=0; x<listSignDetail.size(); x++){
        		Hashtable hashtable = (Hashtable)listSignDetail.get(x);
        		
        		String sRealSignPath = "temp_folder" + File.separator + "esign" + File.separator + "realsign";
        		String sRealFileName = sSysNo.replaceAll("-", "") + "f" + (String)hashtable.get("StepCd") + ".png";
        		
        		int iStampType = StringUtils.stringToInt((String)hashtable.get("StampType"));
        		String sStampText1 = (String)hashtable.get("RealApproveText1");
        		String sStampText2 = (String)hashtable.get("RealApproveText2");
        		String sDate = (String)hashtable.get("ApproveDate");
        		if(!sDate.equals("")){
        			Date dDate = new SimpleDateFormat("yyyy/MM/dd").parse(sDate);  
        			sDate = new SimpleDateFormat("dd-MMM-yyyy").format(dDate).toString().toUpperCase();
        			
        			//Cap quan ly
					if(iStampType == 1 || iStampType == 2){
						createSignLevel01(sStampText1, sStampText2, iStampType, sDate, sRealSignPath, sRealFileName);
					}
					//GL, TC
					else if(iStampType == 3){
						createSignLevel03(sStampText1, sStampText2, iStampType, sDate, sRealSignPath, sRealFileName);
					}
					//NV
					else{
						createSignLevel00(sStampText1, sStampText2, iStampType, sDate, sRealSignPath, sRealFileName); 
					}
					sArrFileSign[x] = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + sRealSignPath + File.separator + sRealFileName;
	        	}
        		else{
        			sArrFileSign[x] = WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" + File.separator + "frame" + File.separator + "FrameSigHere.png";
        		}
        	}
	        
	        //Dua chu ky vo trang pdf
	        for(int i=0; i<iTotalPages; i++){
	        	PdfContentByte canvas = stamper.getOverContent(i+1);
	        	
	        	if( 		(iSignType == 1 && (i+1)==1) //Ky trang dau
        				|| (iSignType == 2 && (i+1) == iTotalPages) //Ky trang cuoi
        				|| iSignType == 3 //Ky tat ca cac trang
        				|| (iSignType == 4 && (i+1)>=iSignFromPage && (i+1) <= iSignToPage) //Ky tu trang den trang
        				|| (iSignType == 5 && ("," + sSpecifedPage + ",").indexOf("," + String.valueOf(i+1) + ",")>-1) //Ky trang chi dinh
        		){
		        	for(int x=0; x<listSignDetail.size(); x++){
		        		Hashtable hashtable = (Hashtable)listSignDetail.get(x);
		        		
		        		int iPointX = StringUtils.stringToInt((String)hashtable.get("PointX"), 0);
		        		int iPointY = StringUtils.stringToInt((String)hashtable.get("PointY"), 0);
		        		
		        		Image imgStamp = Image.getInstance(sArrFileSign[x]);
		        		imgStamp.scaleAbsolute(iScaleNo,iScaleNo);
		        		imgStamp.setAbsolutePosition(iPointX, iPointY);
		    			canvas.addImage(imgStamp);
		        	}
	        	}
	        	/***
	        	 * 2022/02/24
	        	 * Them TH ky dua tren ky tu dac biet
	        	 */
	        	else if(iSignType == 6 || iSignType == 7){
	        		for(int x=0; x<listSignDetail.size(); x++){
	        			Hashtable hashtable = (Hashtable)listSignDetail.get(x);
	        			
	        			String sStepCd = (String)hashtable.get("StepCd");
	        			String sSearchText = "";
	        			if(sStepCd.equals("01")){
	        				sSearchText = "Ⅰ";
	        			}
	        			else if(sStepCd.equals("02")){
	        				sSearchText = "Ⅱ";
	        			}
	        			else if(sStepCd.equals("03")){
	        				sSearchText = "Ⅲ";
	        			}
	        			else if(sStepCd.equals("04")){
	        				sSearchText = "Ⅸ";
	        			}
	        			else if(sStepCd.equals("05")){
	        				sSearchText = "Ⅴ";
	        			}
	        			else if(sStepCd.equals("06")){
	        				sSearchText = "Ⅵ";
	        			}
	        			else if(sStepCd.equals("07")){
	        				sSearchText = "Ⅶ";
	        			}
	        			else if(sStepCd.equals("08")){
	        				sSearchText = "Ⅷ";
	        			}
	        			else if(sStepCd.equals("09")){
	        				sSearchText = "Ⅸ";
	        			}
	        			else if(sStepCd.equals("10")){
	        				sSearchText = "Ⅹ";
	        			}
	        			else if(sStepCd.equals("99")){
	        				sSearchText = "Ë";
	        			}
	        			
	        	        //Create an instance of our strategy
	        	    	MyLocationTextExtractionStrategy t = new MyLocationTextExtractionStrategy(sSearchText);
	        	    	
	        	        //Parse page 1 of the document above
	        	    	PdfTextExtractor.getTextFromPage(reader, i+1, t);
	        	    	
	        	        //Loop through each chunk found
	        	    	for(int y=0; y < t.objPixels.size(); y++){
	        	    		Hashtable<String,String> myHash = new Hashtable<String,String>();
	        	    		myHash = t.objPixels.get(y);
	        	    		
	        	    		/*System.out.println(String.format("Found text {%s} at {%s}x{%s}x{%s}x{%s}", (String)myHash.get("TEXT"), (String)myHash.get("X1"), (String)myHash.get("Y1"), 
	        	    																					(String)myHash.get("X2"), (String)myHash.get("Y2")));*/
	        	    		
	        	    		int iPointX = (int)StringUtils.stringToFloat((String)myHash.get("X1"),0);
	        	    		int iPointY = (int)StringUtils.stringToFloat((String)myHash.get("Y1"),0);
	        	    		
	        	    		if(iPointX>0 && iPointY>0){
	        	    			Image imgStamp = Image.getInstance(sArrFileSign[x]);
	    		        		imgStamp.scaleAbsolute(iScaleNo,iScaleNo);
	    		        		imgStamp.setAbsolutePosition(iPointX, iPointY);
	    		    			canvas.addImage(imgStamp);
	        	    		}
	        	    		
	        	    		if(iSignType == 6){
	        	    			break;
	        	    		}
	        	    	}
		        		
		        		//int iPointX = StringUtils.stringToInt((String)hashtable.get("PointX"), 0);
		        		//int iPointY = StringUtils.stringToInt((String)hashtable.get("PointY"), 0);
		        	}
	        	}
	        }
	         
	        stamper.close();
	        reader.close();
	        iStamp = true;
    	}
	    catch(Exception ex){
	    	ex.printStackTrace();
	    }
	    return iStamp;
    }
    
    /**
     * Manipulates a PDF file src with the file dest as result
     * @param src the original PDF
     * @param dest the resulting PDF
     * @iSignType 1: sign first page, 2: sign last page, 3: sign all page
     * @throws IOException
     * @throws DocumentException
     */
    public static void referenceEsign(String src, String dest, int iAttachFileCode, String sFileName,int iEDocKey, String sSysNo, String sCusNo, String sTitle)
        throws IOException, DocumentException {
    	try{
    		    PdfReader.unethicalreading = true; //bo qua password
		    	PdfReader reader = new PdfReader(WFConfiguration.GetKey("VNM_PARAM001") + src + File.separator + iAttachFileCode + ".pdf");
		        PdfStamper stamper = new PdfStamper(reader, new FileOutputStream(WFConfiguration.GetKey("VNM_PARAM001") + src + File.separator + "F" + iAttachFileCode + ".pdf"));
		        
		        int iTotalPages = reader.getNumberOfPages();
		        /*Rectangle pageSize = reader.getPageSizeWithRotation(1);
		        float iPageHeight = pageSize.getHeight();
	    		float iPageWidth = pageSize.getWidth();*/
		        
		        sSysNo = sSysNo + "-REF";
		        
	    		BaseFont bf_times = BaseFont.createFont("C:\\Windows\\Fonts\\arialbd.ttf", BaseFont.IDENTITY_H, BaseFont.EMBEDDED);
	    		
	    		//Barcode xac nhan
				Map<EncodeHintType, Object> paramQR = new HashMap<EncodeHintType, Object>();
				paramQR.put(EncodeHintType.CHARACTER_SET, CharacterSetECI.getCharacterSetECIByName("UTF-8"));
				paramQR.put(EncodeHintType.ERROR_CORRECTION, ErrorCorrectionLevel.M);
				BarcodeQRCode qrCodigo = new BarcodeQRCode("[" + sSysNo + "] [" + sCusNo + "] [" + iEDocKey + "] [" + sTitle + "] [SubFile_"+ iAttachFileCode + "_ " + sFileName + "] [" + new SimpleDateFormat("yyyyMMdd").format(new Date()) + "]", 30, 30, paramQR);
	
				Image imgBarCode = qrCodigo.getImage();
				imgBarCode.scaleAbsolute(25, 25);
	    		
		        for(int i=0; i<iTotalPages; i++){
		        	Rectangle pageSize = reader.getPageSizeWithRotation(i+1);
			        float iPageHeight = pageSize.getHeight();
		    		float iPageWidth = pageSize.getWidth();
		    		
		    		imgBarCode.setAbsolutePosition(iPageWidth- 28, iPageHeight- 28);
		        	
		        	PdfContentByte canvas = stamper.getOverContent(i+1);
		        		
		        	//Ma so don goc phai man hinh
		        	String sCode = sSysNo + "     " + sCusNo;
		        	
		        	canvas.rectangle(10, iPageHeight - 20, 250, 10);
		        	canvas.setColorFill(BaseColor.WHITE);
		        	canvas.fill();
		        	
		        	canvas.beginText();
	    			canvas.setFontAndSize(bf_times, 10);
	    			canvas.setColorFill(new BaseColor(0,0,0));
	    			canvas.showTextAligned(PdfContentByte.ALIGN_LEFT, sCode, 10, iPageHeight - 18, 0);
	    			canvas.endText();
	    		
					canvas.addImage(imgBarCode);
		        }
		         
		        stamper.close();
		        reader.close();
	    	}
		    catch(Exception ex){
		    	ex.printStackTrace();
		    }
	    }
    
    public static boolean stampEmptyEsign(String src, String dest, int MainFileCode, int iSignType, int iSignFromPage, int iSignToPage, String sSpecifedPage, int iScaleNo, ArrayList<Hashtable<String, String>> listSignDetail)
    throws IOException, DocumentException {
	boolean iStamp = false;
	try{
			PdfReader.unethicalreading = true; //bo qua password
	    	PdfReader reader = new PdfReader(WFConfiguration.GetKey("VNM_PARAM001") + src + File.separator + MainFileCode + ".pdf");
	        PdfStamper stamper = new PdfStamper(reader, new FileOutputStream(WFConfiguration.GetKey("VNM_PARAM001") + src + File.separator + "T" + MainFileCode + ".pdf"));
	        
	        int iTotalPages = reader.getNumberOfPages();
	        
    		BaseFont bf_times = BaseFont.createFont("C:\\Windows\\Fonts\\arialbd.ttf", BaseFont.IDENTITY_H, BaseFont.EMBEDDED);
    		
    		//Barcode xac nhan
			Map<EncodeHintType, Object> paramQR = new HashMap<EncodeHintType, Object>();
			paramQR.put(EncodeHintType.CHARACTER_SET, CharacterSetECI.getCharacterSetECIByName("UTF-8"));
			paramQR.put(EncodeHintType.ERROR_CORRECTION, ErrorCorrectionLevel.M);
			BarcodeQRCode qrCodigo = new BarcodeQRCode("PREVIEW MODE", 30, 30, paramQR);
			
			Image imgBarCode = qrCodigo.getImage();
			imgBarCode.scaleAbsolute(25, 25);
    		
	        //Dua chu ky vo trang pdf
	        for(int i=0; i<iTotalPages; i++){
	        	Rectangle pageSize = reader.getPageSizeWithRotation(i+1);
	 	        float iPageHeight = pageSize.getHeight();
	     		float iPageWidth = pageSize.getWidth();
	        	
	        	PdfContentByte canvas = stamper.getOverContent(i+1);
	        
	        	if( 		(iSignType == 1 && (i+1)==1) //Ky trang dau
	        				|| (iSignType == 2 && (i+1) == iTotalPages) //Ky trang cuoi
	        				|| iSignType == 3 //Ky tat ca cac trang
	        				|| (iSignType == 4 && (i+1)>=iSignFromPage && (i+1) <= iSignToPage) //Ky tu trang den trang
	        				|| (iSignType == 5 && ("," + sSpecifedPage + ",").indexOf("," + String.valueOf(i+1) + ",")>-1) //Ky trang chi dinh
	        		){
		        	for(int x=0; x<listSignDetail.size(); x++){
		        		Hashtable hashtable = (Hashtable)listSignDetail.get(x);
		        		
		        		int iPointX = StringUtils.stringToInt((String)hashtable.get("PointX"), 0);
		        		int iPointY = StringUtils.stringToInt((String)hashtable.get("PointY"), 0);
		        		
		        		String sName = (String)hashtable.get("ApproveUserName");
    	    			
    	    			String sRealSignPath = "temp_folder" + File.separator + "esign" + File.separator + "realsign";
    	        		String sRealFileName = MainFileCode + "temp" + (String)hashtable.get("StepCd") + ".png";
    	        		
    	        		createSignLevel00_Sample(sName, "", 0, "", sRealSignPath, sRealFileName);
		        		
		        		//Image imgStamp = Image.getInstance(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" + File.separator + "frame" + File.separator + "FrameSigHere.png");
    	    			Image imgStamp = Image.getInstance(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + sRealSignPath + File.separator + sRealFileName);
		        		imgStamp.scaleAbsolute(iScaleNo, iScaleNo);
		        		imgStamp.setAbsolutePosition(iPointX, iPointY);
		    			canvas.addImage(imgStamp);
		        	}
	        	}
	        	
	        	/***
	        	 * 2022/02/24
	        	 * Them TH ky dua tren ky tu dac biet
	        	 */
	        	else if(iSignType == 6 || iSignType == 7){
	        		for(int x=0; x<listSignDetail.size(); x++){
	        			Hashtable hashtable = (Hashtable)listSignDetail.get(x);
	        			
	        			String sStepCd = (String)hashtable.get("StepCd");
	        			String sSearchText = "";
	        			if(sStepCd.equals("01")){
	        				sSearchText = "Ⅰ";
	        			}
	        			else if(sStepCd.equals("02")){
	        				sSearchText = "Ⅱ";
	        			}
	        			else if(sStepCd.equals("03")){
	        				sSearchText = "Ⅲ";
	        			}
	        			else if(sStepCd.equals("04")){
	        				sSearchText = "Ⅸ";
	        			}
	        			else if(sStepCd.equals("05")){
	        				sSearchText = "Ⅴ";
	        			}
	        			else if(sStepCd.equals("06")){
	        				sSearchText = "Ⅵ";
	        			}
	        			else if(sStepCd.equals("07")){
	        				sSearchText = "Ⅶ";
	        			}
	        			else if(sStepCd.equals("08")){
	        				sSearchText = "Ⅷ";
	        			}
	        			else if(sStepCd.equals("09")){
	        				sSearchText = "Ⅸ";
	        			}
	        			else if(sStepCd.equals("10")){
	        				sSearchText = "Ⅹ";
	        			}
	        			else if(sStepCd.equals("99")){
	        				sSearchText = "Ë";
	        			}
	        			
	        	        //Create an instance of our strategy
	        	    	MyLocationTextExtractionStrategy t = new MyLocationTextExtractionStrategy(sSearchText);
	        	    	
	        	        //Parse page 1 of the document above
	        	    	PdfTextExtractor.getTextFromPage(reader, i+1, t);
	        	    	
	        	        //Loop through each chunk found
	        	    	for(int y=0; y < t.objPixels.size(); y++){
	        	    		Hashtable<String,String> myHash = new Hashtable<String,String>();
	        	    		myHash = t.objPixels.get(y);
	        	    		
	        	    		/*System.out.println(String.format("Found text {%s} at {%s}x{%s}x{%s}x{%s}", (String)myHash.get("TEXT"), (String)myHash.get("X1"), (String)myHash.get("Y1"), 
	        	    																					(String)myHash.get("X2"), (String)myHash.get("Y2")));*/
	        	    		
	        	    		int iPointX = (int)StringUtils.stringToFloat((String)myHash.get("X1"),0);
	        	    		int iPointY = (int)StringUtils.stringToFloat((String)myHash.get("Y1"),0);
	        	    		
	        	    		if(iPointX>0 && iPointY>0){
	        	    			String sName = (String)hashtable.get("ApproveUserName");
	        	    			
	        	    			String sRealSignPath = "temp_folder" + File.separator + "esign" + File.separator + "realsign";
	        	        		String sRealFileName = MainFileCode + "temp" + (String)hashtable.get("StepCd") + ".png";
	        	        		
	        	        		createSignLevel00_Sample(sName, "", 0, "", sRealSignPath, sRealFileName);
	        	    			
	        	    			//Image imgStamp = Image.getInstance(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + "esign" + File.separator + "frame" + File.separator + "FrameSigHere.png");
		        	    		Image imgStamp = Image.getInstance(WFConfiguration.GetKey("VNM_PARAM001") + File.separator + sRealSignPath + File.separator + sRealFileName);
				        		imgStamp.scaleAbsolute(iScaleNo, iScaleNo);
				        		imgStamp.setAbsolutePosition(iPointX, iPointY);
				    			canvas.addImage(imgStamp);
	        	    		}
	        	    		
	        	    		if(i==6){
	        	    			break;
	        	    		}
	        	    	}
		        		
		        		//int iPointX = StringUtils.stringToInt((String)hashtable.get("PointX"), 0);
		        		//int iPointY = StringUtils.stringToInt((String)hashtable.get("PointY"), 0);
		        	}
	        	}
	        	
	        	canvas.rectangle(10, iPageHeight - 20, 130, 10);
	        	canvas.setColorFill(BaseColor.GREEN);
	        	canvas.fill();
	        	
	        	canvas.beginText();
    			canvas.setFontAndSize(bf_times, 10);
    			canvas.setColorFill(new BaseColor(0,0,0));
    			canvas.showTextAligned(PdfContentByte.ALIGN_LEFT, "SAMPLE CODE", 10, iPageHeight - 18, 0);
    			canvas.endText();
    			
    			imgBarCode.setAbsolutePosition(iPageWidth- 28, iPageHeight- 28);
				canvas.addImage(imgBarCode);
	        }
	         
	        stamper.close();
	        reader.close();
	        iStamp = true;
    	}
	    catch(Exception ex){
	    	ex.printStackTrace();
	    }
	    return iStamp;
    }
    
    public static boolean isSpecialMark(String sFilePath)throws IOException, DocumentException {
    	boolean isMarked = false;
    	try{
	    	PdfReader reader = new PdfReader(sFilePath);
	    	String sPDFContent = PdfTextExtractor.getTextFromPage(reader, 1);
	    	if(sPDFContent.indexOf("Ï")>-1){
	    		isMarked = true;
	    	}
	    	reader.close();
    	}
	    catch(Exception ex){
	    	ex.printStackTrace();
	    }
	    return isMarked;
    }
}