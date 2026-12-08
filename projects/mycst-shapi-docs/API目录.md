# 数电开放平台接口目录

整理自公开文档站：https://mycst.cn/shapi/index.html
归档日期：2026-12-08

## 分类概览

| 分类 | 接口数 | 目录 |
| --- | --- | --- |
| 开发指南 | 50 | [docs/type-0-开发指南/](docs/type-0-开发指南/) |
| 公共 | 19 | [docs/type-1-公共/](docs/type-1-公共/) |
| 开票（数电） | 34 | [docs/type-3-开票（数电）/](docs/type-3-开票（数电）/) |
| 开票（乐企） | 17 | [docs/type-4-开票（乐企）/](docs/type-4-开票（乐企）/) |
| OCR及查验 | 9 | [docs/type-5-OCR及查验/](docs/type-5-OCR及查验/) |
| 进项勾选 | 24 | [docs/type-6-进项勾选/](docs/type-6-进项勾选/) |
| 纳税申报 | 25 | [docs/type-7-纳税申报/](docs/type-7-纳税申报/) |

## 正式分类接口清单

| 分类 | 排序 | 接口 | 路径 |
| --- | --- | --- | --- |
| 公共 | 1 | [获取token](docs/type-1-公共/0001_获取token.md) | `/NEWKP/LOGIN/GetToken` |
| 公共 | 2 | [创建票帮手平台的新账号](docs/type-1-公共/0002_创建票帮手平台的新账号.md) | `/NEWKP/YHXX/Registry` |
| 公共 | 3 | [修改票帮手平台的账号的状态、角色、名称等](docs/type-1-公共/0003_修改票帮手平台的账号的状态、角色、名称等.md) | `/NEWKP/YHXX/YHXG` |
| 公共 | 4 | [查询终端列表](docs/type-1-公共/0004_查询终端列表.md) | `/NEWKP/TERM/LIST` |
| 公共 | 5 | [注册终端](docs/type-1-公共/0005_注册终端.md) | `/NEWKP/TERM/REGISTRY` |
| 公共 | 6 | [修改终端信息](docs/type-1-公共/0006_修改终端信息.md) | `/NEWKP/TERM/UpdateJBXX` |
| 公共 | 7 | [查询税控终端信息](docs/type-1-公共/0007_查询税控终端信息.md) | `/NEWKP/TERM/INFO` |
| 公共 | 8 | [获取终端ID](docs/type-1-公共/0008_获取终端ID.md) | `/NEWKP/TERM/SPINFO` |
| 公共 | 9 | [按名称查税号(额外付费)1](docs/type-1-公共/0009_按名称查税号(额外付费)1.md) | `/NEWKP/JCZL/QYJBXXCX` |
| 公共 | 11 | [智能编码(额外付费)](docs/type-1-公共/0011_智能编码(额外付费).md) | `/NEWKP/JCZL/ZNBM` |
| 公共 | 16 | [电商回传(注意，不含淘系）](docs/type-1-公共/0016_电商回传(注意，不含淘系）.md) | `/NEWKP/DSKP/ERPHX` |
| 公共 | 17 | [企业税务信息查询](docs/type-1-公共/0017_企业税务信息查询.md) | `/NEWKP/term/JBXX` |
| 公共 | 18 | [文件临时存储](docs/type-1-公共/0018_文件临时存储.md) | `/NEWKP/OTHER/SetOssData` |
| 公共 | 19 | [获取企业性质](docs/type-1-公共/0019_获取企业性质.md) | `/NEWKP/OTHER/QYXZ` |
| 公共 | 20 | [获取手机(虚拟号)短信](docs/type-1-公共/0020_获取手机(虚拟号)短信.md) | `/NEWKP/OTHER/NEWSMS` |
| 公共 | 21 | [检查人员是否可以进行实名1](docs/type-1-公共/0021_检查人员是否可以进行实名1.md) | `/NEWKP/SJGL/IdCheck` |
| 公共 | 22 | [扫脸认证实名手机号2](docs/type-1-公共/0022_扫脸认证实名手机号2.md) | `/NEWKP/SJGL/home` |
| 公共 | 23 | [注销虚拟号](docs/type-1-公共/0023_注销虚拟号.md) | `NEWKP/SJGL/terminateApply` |
| 公共 | 24 | [查询实名状态](docs/type-1-公共/0024_查询实名状态.md) | `/NEWKP/SJGL/CertCheck` |
| 开票（数电） | 1 | [专普电发票开具（含蓝字和红字发票）](docs/type-3-开票（数电）/0001_专普电发票开具（含蓝字和红字发票）.md) | `/NEWKP/KPGL/FPKJ` |
| 开票（数电） | 2 | [异步开票获取开票结果](docs/type-3-开票（数电）/0002_异步开票获取开票结果.md) | `/NEWKP/KPGL/KPJG` |
| 开票（数电） | 3 | [电子税务局登陆调用](docs/type-3-开票（数电）/0003_电子税务局登陆调用.md) | `/NEWKP/TERM/LOGIN` |
| 开票（数电） | 4 | [登陆时设置验证码](docs/type-3-开票（数电）/0004_登陆时设置验证码.md) | `/NEWKP/OTHER/SetSMS` |
| 开票（数电） | 5 | [获取列表或信息（已开发票、未开发票、进行中的）](docs/type-3-开票（数电）/0005_获取列表或信息（已开发票、未开发票、进行中的）.md) | `/NEWKP/KPGL/FPLIST` |
| 开票（数电） | 6 | [获取人脸二维码](docs/type-3-开票（数电）/0006_获取人脸二维码.md) | `/NEWKP/TERM/QRCODE` |
| 开票（数电） | 7 | [开票额度查询](docs/type-3-开票（数电）/0007_开票额度查询.md) | `/NEWKP/term/KPED` |
| 开票（数电） | 8 | [税局交互状态查询](docs/type-3-开票（数电）/0008_税局交互状态查询.md) | `/NEWKP/TERM/RPAZTCX` |
| 开票（数电） | 9 | [发票修复](docs/type-3-开票（数电）/0009_发票修复.md) | `/NEWKP/KPGL/FPXF` |
| 开票（数电） | 10 | [红字信息表查询](docs/type-3-开票（数电）/0010_红字信息表查询.md) | `/NEWKP/HZFP/FPCX` |
| 开票（数电） | 11 | [红字信息表新增](docs/type-3-开票（数电）/0011_红字信息表新增.md) | `/NEWKP/HZFP/FPSQ` |
| 开票（数电） | 12 | [红字确认信息明细查询](docs/type-3-开票（数电）/0012_红字确认信息明细查询.md) | `/NEWKP/HZFP/HZMXCX` |
| 开票（数电） | 13 | [查询红字信息表开具前基本信息](docs/type-3-开票（数电）/0013_查询红字信息表开具前基本信息.md) | `/NEWKP/HZFP/HZKPCX` |
| 开票（数电） | 14 | [红字信息表确认、否认、撤消（数电）](docs/type-3-开票（数电）/0014_红字信息表确认、否认、撤消（数电）.md) | `/NEWKP/HZFP/HZXXBCL` |
| 开票（数电） | 15 | [ 审核单据（将待开票的数据重新提交开票）](docs/type-3-开票（数电）/0015__审核单据（将待开票的数据重新提交开票）.md) | `/NEWKP/KPGL/SHKP` |
| 开票（数电） | 16 | [删除发票待审核的数据](docs/type-3-开票（数电）/0016_删除发票待审核的数据.md) | `/NEWKP/KPGL/FPSC` |
| 开票（数电） | 17 | [邮件重新发送](docs/type-3-开票（数电）/0017_邮件重新发送.md) | `/NEWKP/KPGL/FPYJJH` |
| 开票（数电） | 18 | [同步电局的客户资料和产品资料](docs/type-3-开票（数电）/0018_同步电局的客户资料和产品资料.md) | `/NEWKP/JCZL/TBSJJCZL` |
| 开票（数电） | 19 | [获取企业基本信息和扫脸信息](docs/type-3-开票（数电）/0019_获取企业基本信息和扫脸信息.md) | `/NEWKP/TERM/FACEINFO` |
| 开票（数电） | 20 | [二维码登陆等待](docs/type-3-开票（数电）/0020_二维码登陆等待.md) | `/NEWKP/TERM/EWMDD` |
| 开票（数电） | 21 | [更新电局信息](docs/type-3-开票（数电）/0021_更新电局信息.md) | `/NEWKP/TERM/SJMMGX` |
| 开票（数电） | 22 | [发票快速复制或红冲](docs/type-3-开票（数电）/0022_发票快速复制或红冲.md) | `/NEWKP/KPGL/FPFZ` |
| 开票（数电） | 26 | [发送到微信卡包](docs/type-3-开票（数电）/0026_发送到微信卡包.md) | `/NEWKP/WX/SetInvoiceAUTHURL` |
| 开票（数电） | 29 | [检查电局账号和密码信息是否正确](docs/type-3-开票（数电）/0029_检查电局账号和密码信息是否正确.md) | `/NEWKP/OTHER/CHECKPASSWORD` |
| 开票（数电） | 30 | [根据车架号查询车辆信息](docs/type-3-开票（数电）/0030_根据车架号查询车辆信息.md) | `/NEWKP/KPGL/CJHCX` |
| 开票（数电） | 31 | [根据跨区域涉税事项报验管理编号获取相关信息](docs/type-3-开票（数电）/0031_根据跨区域涉税事项报验管理编号获取相关信息.md) | `/NEWKP/KPGL/KQYSSXX` |
| 开票（数电） | 40 | [非票帮手开票的发票数据产生版式文件](docs/type-3-开票（数电）/0040_非票帮手开票的发票数据产生版式文件.md) | `/NEWKP/KPGL/CreatePDF` |
| 开票（数电） | 90 | [代开发票获取是否需要扫脸](docs/type-3-开票（数电）/0090_代开发票获取是否需要扫脸.md) | `/NEWKP/GRDK/GETDQDLDJ` |
| 开票（数电） | 91 | [代开发票 获取扫脸二维码](docs/type-3-开票（数电）/0091_代开发票_获取扫脸二维码.md) | `/NEWKP/GRDK/DKSM` |
| 开票（数电） | 92 | [代开发票 等待用户扫脸完成](docs/type-3-开票（数电）/0092_代开发票_等待用户扫脸完成.md) | `/NEWKP/GRDK/DKSMWAIT` |
| 开票（数电） | 93 | [代开发票 应税发生地查询](docs/type-3-开票（数电）/0093_代开发票_应税发生地查询.md) | `/NEWKP/GRDK/DQCX` |
| 开票（数电） | 94 | [代开发票 获取支付二维码](docs/type-3-开票（数电）/0094_代开发票_获取支付二维码.md) | `/NEWKP/GRDK/JKEWM` |
| 开票（数电） | 95 | [代开发票 支付等待](docs/type-3-开票（数电）/0095_代开发票_支付等待.md) | `/NEWKP/GRDK/EWMDD` |
| 开票（数电） | 96 | [代开发票 缴款凭证下载](docs/type-3-开票（数电）/0096_代开发票_缴款凭证下载.md) | `/NEWKP/GRDK/DZPZ` |
| 开票（乐企） | 1 | [专普电发票开具（含蓝字和红字发票）](docs/type-4-开票（乐企）/0001_专普电发票开具（含蓝字和红字发票）.md) | `/NEWKP/KPGL/FPKJ` |
| 开票（乐企） | 2 | [异步开票获取开票结果](docs/type-4-开票（乐企）/0002_异步开票获取开票结果.md) | `/NEWKP/KPGL/KPJG` |
| 开票（乐企） | 5 | [获取列表或信息（已开发票、未开发票、进行中的）](docs/type-4-开票（乐企）/0005_获取列表或信息（已开发票、未开发票、进行中的）.md) | `/NEWKP/KPGL/FPLIST` |
| 开票（乐企） | 7 | [开票额度查询](docs/type-4-开票（乐企）/0007_开票额度查询.md) | `/NEWKP/term/KPED` |
| 开票（乐企） | 9 | [发票修复](docs/type-4-开票（乐企）/0009_发票修复.md) | `/NEWKP/KPGL/FPXF` |
| 开票（乐企） | 10 | [开票额度下载](docs/type-4-开票（乐企）/0010_开票额度下载.md) | `/NEWKP/term/EDXZ` |
| 开票（乐企） | 11 | [开票额度回退](docs/type-4-开票（乐企）/0011_开票额度回退.md) | `` |
| 开票（乐企） | 11 | [红字信息表新增](docs/type-4-开票（乐企）/0011_红字信息表新增.md) | `/NEWKP/HZFP/FPSQ` |
| 开票（乐企） | 13 | [查询红字信息表开具前基本信息](docs/type-4-开票（乐企）/0013_查询红字信息表开具前基本信息.md) | `/NEWKP/HZFP/HZKPCX` |
| 开票（乐企） | 14 | [红字信息表确认、否认、撤消（数电）](docs/type-4-开票（乐企）/0014_红字信息表确认、否认、撤消（数电）.md) | `/NEWKP/HZFP/HZXXBCL` |
| 开票（乐企） | 15 | [ 审核单据（将待开票的数据重新提交开票）](docs/type-4-开票（乐企）/0015__审核单据（将待开票的数据重新提交开票）.md) | `/NEWKP/KPGL/SHKP` |
| 开票（乐企） | 16 | [删除发票待审核的数据](docs/type-4-开票（乐企）/0016_删除发票待审核的数据.md) | `/NEWKP/KPGL/FPSC` |
| 开票（乐企） | 17 | [邮件重新发送](docs/type-4-开票（乐企）/0017_邮件重新发送.md) | `/NEWKP/KPGL/FPYJJH` |
| 开票（乐企） | 20 | [发票库存查询](docs/type-4-开票（乐企）/0020_发票库存查询.md) | `/NEWKP/FPKC/KCCX` |
| 开票（乐企） | 22 | [发票快速复制或红冲](docs/type-4-开票（乐企）/0022_发票快速复制或红冲.md) | `/NEWKP/KPGL/FPFZ` |
| 开票（乐企） | 23 | [获取下一张发票票号](docs/type-4-开票（乐企）/0023_获取下一张发票票号.md) | `/NEWKP/KPGL/NEXTINFO` |
| 开票（乐企） | 26 | [发送到微信卡包](docs/type-4-开票（乐企）/0026_发送到微信卡包.md) | `/NEWKP/WX/SetInvoiceAUTHURL` |
| OCR及查验 | 1 | [发票查验](docs/type-5-OCR及查验/0001_发票查验.md) | `/NEWKP/JXFPAPI/FPCY` |
| OCR及查验 | 2 | [纸质卷票查验](docs/type-5-OCR及查验/0002_纸质卷票查验.md) | `/NEWKP/JXFPAPI/FPCY` |
| OCR及查验 | 5 | [二手车发票查验](docs/type-5-OCR及查验/0005_二手车发票查验.md) | `/NEWKP/JXFPAPI/FPCY` |
| OCR及查验 | 6 | [数电票（通行费发票）查验](docs/type-5-OCR及查验/0006_数电票（通行费发票）查验.md) | `/NEWKP/JXFPAPI/FPCY` |
| OCR及查验 | 7 | [电子发票（铁路电子客票）查验](docs/type-5-OCR及查验/0007_电子发票（铁路电子客票）查验.md) | `/NEWKP/JXFPAPI/FPCY` |
| OCR及查验 | 8 | [电子发票（航空运输电子客票行程单）查验](docs/type-5-OCR及查验/0008_电子发票（航空运输电子客票行程单）查验.md) | `/NEWKP/JXFPAPI/FPCY` |
| OCR及查验 | 10 | [电子发票（机动车销售统一发票）查验](docs/type-5-OCR及查验/0010_电子发票（机动车销售统一发票）查验.md) | `/NEWKP/JXFPAPI/FPCY` |
| OCR及查验 | 11 | [发票OCR及查验](docs/type-5-OCR及查验/0011_发票OCR及查验.md) | `/NEWKP/JXFPAPI/Recognize` |
| OCR及查验 | 12 | [解析PDF或OFD获取关键要素](docs/type-5-OCR及查验/0012_解析PDF或OFD获取关键要素.md) | `/NEWKP/JXFPAPI/ReadInvoice` |
| 进项勾选 | 1 | [获取发票夹发票](docs/type-6-进项勾选/0001_获取发票夹发票.md) | `/NEWKP/JXFPAPI/JXMX` |
| 进项勾选 | 2 | [发票预勾选（只提交到勾选中）](docs/type-6-进项勾选/0002_发票预勾选（只提交到勾选中）.md) | `/NEWKP/JXFP/FPRZ` |
| 进项勾选 | 3 | [发票勾选](docs/type-6-进项勾选/0003_发票勾选.md) | `/NEWKP/JXFP/SJRZ` |
| 进项勾选 | 3 | [电子税务局登陆调用](docs/type-6-进项勾选/0003_电子税务局登陆调用.md) | `/NEWKP/TERM/LOGIN` |
| 进项勾选 | 4 | [同步全量发票](docs/type-6-进项勾选/0004_同步全量发票.md) | `/NEWKP/JXFP/QLFP` |
| 进项勾选 | 4 | [登陆时设置验证码](docs/type-6-进项勾选/0004_登陆时设置验证码.md) | `/NEWKP/OTHER/SetSMS` |
| 进项勾选 | 5 | [同步勾选发票列表](docs/type-6-进项勾选/0005_同步勾选发票列表.md) | `/NEWKP/JXFP/DKFPLB` |
| 进项勾选 | 6 | [发票入账](docs/type-6-进项勾选/0006_发票入账.md) | `/NEWKP/JXFP/CWRZ` |
| 进项勾选 | 7 | [发票入账调整](docs/type-6-进项勾选/0007_发票入账调整.md) | `/NEWKP/JXFP/CWRZTZ` |
| 进项勾选 | 8 | [获取所属期](docs/type-6-进项勾选/0008_获取所属期.md) | `/NEWKP/JXFPAPI/SSQ` |
| 进项勾选 | 9 | [统计申请](docs/type-6-进项勾选/0009_统计申请.md) | `/NEWKP/JXFP/SQTJ` |
| 进项勾选 | 10 | [撤消申请](docs/type-6-进项勾选/0010_撤消申请.md) | `/NEWKP/JXFP/SQQX` |
| 进项勾选 | 10 | [确认”申请统计“](docs/type-6-进项勾选/0010_确认”申请统计“.md) | `/NEWKP/JXFP/QRSQTJ` |
| 进项勾选 | 11 | [申请查询](docs/type-6-进项勾选/0011_申请查询.md) | `/NEWKP/JXFP/SQCX` |
| 进项勾选 | 12 | [入账查询](docs/type-6-进项勾选/0012_入账查询.md) | `/NEWKP/JXFP/RZCX` |
| 进项勾选 | 13 | [发票状态查询](docs/type-6-进项勾选/0013_发票状态查询.md) | `/NEWKP/JXFP/FPZTCX` |
| 进项勾选 | 16 | ["统计确认"取消](docs/type-6-进项勾选/0016__统计确认_取消.md) | `/NEWKP/JXFP/QRSQTJQX` |
| 进项勾选 | 18 | [(抽取平台)发票认证](docs/type-6-进项勾选/0018_(抽取平台)发票认证.md) | `/api/jcsk` |
| 进项勾选 | 19 | [(抽取平台)发票认证结果](docs/type-6-进项勾选/0019_(抽取平台)发票认证结果.md) | `/api/jcsk` |
| 进项勾选 | 20 | [二维码登陆等待](docs/type-6-进项勾选/0020_二维码登陆等待.md) | `/NEWKP/TERM/EWMDD` |
| 进项勾选 | 20 | [(抽取平台)全量发票数据](docs/type-6-进项勾选/0020_(抽取平台)全量发票数据.md) | `/api/jcsk` |
| 进项勾选 | 21 | [(抽取平台)获取抽取平台token](docs/type-6-进项勾选/0021_(抽取平台)获取抽取平台token.md) | `/api/jcsk` |
| 进项勾选 | 22 | [出口用途确认](docs/type-6-进项勾选/0022_出口用途确认.md) | `/NEWKP/JXFP/CKYTQR` |
| 进项勾选 | 23 | [(抽取平台)同步记录查询](docs/type-6-进项勾选/0023_(抽取平台)同步记录查询.md) | `/api/jcsk` |
| 纳税申报 | 2 | [（企税）设置申报税种](docs/type-7-纳税申报/0002_（企税）设置申报税种.md) | `/NEWKP/NSSB/QYSBXZ` |
| 纳税申报 | 3 | [（企税）纳税申报初始化](docs/type-7-纳税申报/0003_（企税）纳税申报初始化.md) | `/NEWKP/NSSB/NSSBINIT` |
| 纳税申报 | 4 | [（企税）获取申报底稿（总结构）](docs/type-7-纳税申报/0004_（企税）获取申报底稿（总结构）.md) | `/NEWKP/NSSB/NSSBMXXX` |
| 纳税申报 | 5 | [（企税）申报数据报送（总结构）](docs/type-7-纳税申报/0005_（企税）申报数据报送（总结构）.md) | `/NEWKP/NSSB/SBBBC` |
| 纳税申报 | 6 | [（企税）（获取 增值税主表）申报底稿（小规模）](docs/type-7-纳税申报/0006_（企税）（获取_增值税主表）申报底稿（小规模）.md) | `/NEWKP/NSSB/NSSBMXXX` |
| 纳税申报 | 7 | [（企税）（获取 财务报表季报）申报底稿（小规模）](docs/type-7-纳税申报/0007_（企税）（获取_财务报表季报）申报底稿（小规模）.md) | `/NEWKP/NSSB/NSSBMXXX` |
| 纳税申报 | 8 | [（企税）（获取 财务报表年报）申报底稿（小规模）](docs/type-7-纳税申报/0008_（企税）（获取_财务报表年报）申报底稿（小规模）.md) | `/NEWKP/NSSB/NSSBMXXX` |
| 纳税申报 | 9 | [（企税）居民企业（查账征收）企业所得税季报申报底稿](docs/type-7-纳税申报/0009_（企税）居民企业（查账征收）企业所得税季报申报底稿.md) | `/NEWKP/NSSB/NSSBMXXX` |
| 纳税申报 | 15 | [（企税）漏报检查](docs/type-7-纳税申报/0015_（企税）漏报检查.md) | `/NEWKP/NSSB/SJSBJC` |
| 纳税申报 | 100 | [（个税）下载企业基本信息](docs/type-7-纳税申报/0100_（个税）下载企业基本信息.md) | `/NEWKP/GSSB/QYZLXZ` |
| 纳税申报 | 101 | [（个税）确认企业基本信息](docs/type-7-纳税申报/0101_（个税）确认企业基本信息.md) | `/NEWKP/GSSB/QYZLBS` |
| 纳税申报 | 102 | [（个税）增加人员信息](docs/type-7-纳税申报/0102_（个税）增加人员信息.md) | `/NEWKP/GSSB/AddYGXX` |
| 纳税申报 | 103 | [（个税）经营所得申报](docs/type-7-纳税申报/0103_（个税）经营所得申报.md) | `/NEWKP/GSSB/SCJYSC` |
| 纳税申报 | 2000 | [（出口业务）报关单查询](docs/type-7-纳税申报/2000_（出口业务）报关单查询.md) | `/NEWKP/CKFP/BGDCX` |
| 纳税申报 | 2001 | [（出口业务）出口退税勾选](docs/type-7-纳税申报/2001_（出口业务）出口退税勾选.md) | `/NEWKP/JXFP/SJRZ` |
| 纳税申报 | 2002 | [（出口业务）用途确认查询](docs/type-7-纳税申报/2002_（出口业务）用途确认查询.md) | `/NEWKP/JXFP/CKYTCX` |
| 纳税申报 | 2003 | [（出口业务）用途确认](docs/type-7-纳税申报/2003_（出口业务）用途确认.md) | `/NEWKP/JXFP/CKYTQR` |
| 纳税申报 | 2004 | [（出口业务）历史勾选查询](docs/type-7-纳税申报/2004_（出口业务）历史勾选查询.md) | `/NEWKP/JXFP/DKFPLB` |
| 纳税申报 | 2005 | [（出口业务）发票匹配结果](docs/type-7-纳税申报/2005_（出口业务）发票匹配结果.md) | `/NEWKP/CKFP/FPPPJG` |
| 纳税申报 | 2006 | [（出口业务）退税明细列表](docs/type-7-纳税申报/2006_（出口业务）退税明细列表.md) | `/NEWKP/CKFP/TSMXLB` |
| 纳税申报 | 2007 | [（出口业务）报关单所属期](docs/type-7-纳税申报/2007_（出口业务）报关单所属期.md) | `/NEWKP/CKFP/BGDSSQ` |
| 纳税申报 | 2008 | [（出口业务）检查申报金额](docs/type-7-纳税申报/2008_（出口业务）检查申报金额.md) | `/NEWKP/CKFP/CHECK` |
| 纳税申报 | 2009 | [（出口业务）报关单上传](docs/type-7-纳税申报/2009_（出口业务）报关单上传.md) | `/NEWKP/CKFP/BGDSC` |
| 纳税申报 | 2010 | [（出口业务）报关单申报结果](docs/type-7-纳税申报/2010_（出口业务）报关单申报结果.md) | `/NEWKP/CKFP/BGDSBJG` |
| 纳税申报 | 2011 | [（出口业务）报关单申报自检](docs/type-7-纳税申报/2011_（出口业务）报关单申报自检.md) | `/NEWKP/ckfp/BGDSBZJ` |
