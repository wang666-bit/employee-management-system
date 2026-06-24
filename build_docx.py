# -*- coding: utf-8 -*-
"""生成基于SpringBoot的员工管理系统样例文档"""
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os

doc = Document()

# ============================================================
# 页面设置
# ============================================================
for section in doc.sections:
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.18)
    section.right_margin = Cm(3.18)

style = doc.styles['Normal']
font = style.font
font.name = '宋体'
font.size = Pt(12)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
pf = style.paragraph_format
pf.line_spacing = 1.5
pf.space_before = Pt(0)
pf.space_after = Pt(0)

# Heading styles
for i in range(1, 4):
    hstyle = doc.styles[f'Heading {i}']
    hfont = hstyle.font
    hfont.name = '黑体'
    hstyle.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    hfont.color.rgb = RGBColor(0, 0, 0)
    if i == 1:
        hfont.size = Pt(16)
        hfont.bold = True
    elif i == 2:
        hfont.size = Pt(14)
        hfont.bold = True
    elif i == 3:
        hfont.size = Pt(13)
        hfont.bold = True

def add_para(text, style_name='Normal', bold=False, align=None, font_size=None, font_name=None, first_line_indent=True):
    """添加段落"""
    p = doc.add_paragraph(style=style_name)
    run = p.add_run(text)
    if bold:
        run.bold = True
    if font_size:
        run.font.size = Pt(font_size)
    if font_name:
        run.font.name = font_name
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    if align is not None:
        p.alignment = align
    if first_line_indent and style_name == 'Normal' and text.strip():
        pf = p.paragraph_format
        pf.first_line_indent = Pt(24)
    return p

def add_page_break():
    doc.add_page_break()

def add_table(headers, rows, col_widths=None):
    """添加表格"""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers), style='Table Grid')
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        run = p.add_run(h)
        run.bold = True
        run.font.size = Pt(10)
        run.font.name = '宋体'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        # Gray background
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="D9D9D9"/>')
        cell._element.get_or_add_tcPr().append(shading)
    # Data rows
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = table.rows[ri + 1].cells[ci]
            cell.text = ''
            p = cell.paragraphs[0]
            run = p.add_run(str(val))
            run.font.size = Pt(10)
            run.font.name = '宋体'
            run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if col_widths:
        for i, w in enumerate(col_widths):
            for row in table.rows:
                row.cells[i].width = Cm(w)
    doc.add_paragraph()  # spacing after table
    return table

# ============================================================
# 封面
# ============================================================
for _ in range(6):
    add_para('', 'Normal', first_line_indent=False)

add_para('基于Spring Boot的员工管理系统', 'Normal', bold=True,
         align=WD_ALIGN_PARAGRAPH.CENTER, font_size=26, font_name='黑体', first_line_indent=False)
add_para('设计与实现', 'Normal', bold=True,
         align=WD_ALIGN_PARAGRAPH.CENTER, font_size=22, font_name='黑体', first_line_indent=False)

for _ in range(4):
    add_para('', 'Normal', first_line_indent=False)

add_para('姓    名：____________________', 'Normal', align=WD_ALIGN_PARAGRAPH.CENTER,
         font_size=14, first_line_indent=False)
add_para('学    号：____________________', 'Normal', align=WD_ALIGN_PARAGRAPH.CENTER,
         font_size=14, first_line_indent=False)
add_para('班    级：____________________', 'Normal', align=WD_ALIGN_PARAGRAPH.CENTER,
         font_size=14, first_line_indent=False)

for _ in range(2):
    add_para('', 'Normal', first_line_indent=False)

add_para('2025年 6月', 'Normal', align=WD_ALIGN_PARAGRAPH.CENTER, font_size=14, first_line_indent=False)

add_page_break()

# ============================================================
# 第1章 绪论
# ============================================================
doc.add_heading('第1章  绪论', level=1)

doc.add_heading('1.1  项目背景与意义', level=2)
add_para('随着企业信息化建设的不断深入，传统的人工管理员工信息的方式已无法满足现代企业高效运作的需求。'
         '企业规模的扩大和员工数量的增加，使得员工信息的录入、查询、统计和薪资管理变得越来越复杂。'
         '传统纸质或Excel表格管理方式存在数据冗余、查询不便、安全性和一致性难以保障等问题。')
add_para('基于Spring Boot的员工管理系统能够实现员工信息的数字化管理，提供高效的数据存储、快速的检索能力和直观的统计图表。'
         '通过该系统，管理员可以对员工信息进行增删改查操作，进行薪资统计分析和区间分布展示，'
         '同时系统集成了用户认证机制，确保数据安全。该系统的开发对于提升企业人力资源管理效率具有重要的现实意义。')

doc.add_heading('1.2  国内外研究现状', level=2)
add_para('在国外，企业人力资源管理系统（HRMS）已经发展得相当成熟。Oracle PeopleSoft、SAP SuccessFactors、'
         'Workday等商业软件提供了全面的人力资源解决方案，涵盖招聘、绩效、薪酬、考勤等方面。'
         '这些系统通常功能强大但成本高昂，对于中小企业来说使用门槛较高。')
add_para('在国内，随着SaaS模式的兴起，钉钉、企业微信、飞书等平台也集成了员工管理和考勤功能。'
         '但许多中小企业仍然需要定制化的轻量级员工管理系统，以满足特定业务需求。'
         '本系统基于开源的Spring Boot框架，采用前后端分离架构，具有开发成本低、部署简单、易于扩展等优势。')

doc.add_heading('1.3  论文组织结构', level=2)
add_para('本文共分为六章，各章节内容安排如下：')
add_para('第1章 绪论：介绍项目背景、国内外研究现状和论文组织结构。')
add_para('第2章 相关技术说明：介绍系统开发所使用的关键技术，包括Spring Boot框架、MyBatis-Plus ORM框架、'
         'Sa-Token认证框架、Knife4j接口文档工具、MySQL数据库等。')
add_para('第3章 系统分析：从可行性分析、需求分析和非功能性需求三个方面对系统进行分析。')
add_para('第4章 系统设计：详细描述系统的总体架构设计、功能模块设计和数据库设计。')
add_para('第5章 系统实现：介绍开发环境配置和各个功能模块的具体实现过程。')
add_para('第6章 系统测试：对系统各模块进行功能测试，验证系统的正确性和稳定性。')
add_para('最后是总结与展望，对系统开发过程进行总结，指出不足之处并展望未来改进方向。')

add_page_break()

# ============================================================
# 第2章 相关技术说明
# ============================================================
doc.add_heading('第2章  相关技术说明', level=1)

doc.add_heading('2.1  开发环境', level=2)

doc.add_heading('2.1.1  IntelliJ IDEA', level=3)
add_para('IntelliJ IDEA是JetBrains公司开发的Java集成开发环境，被公认为业界最好的Java开发工具之一。'
         '它提供了强大的代码自动补全、智能重构、代码分析等功能，支持Maven、Gradle等构建工具，'
         '内置版本控制集成，极大地提高了Java开发效率。本系统使用IntelliJ IDEA作为主要开发工具。')

doc.add_heading('2.1.2  MySQL数据库', level=3)
add_para('MySQL是一款开源的关系型数据库管理系统，具有体积小、速度快、成本低、可靠性高等优点，'
         '广泛应用于各类Web应用中。MySQL支持多平台部署，能够处理较大规模的数据，'
         '适用于本系统中员工数据的存储和管理。本系统使用MySQL 8.0作为数据库。')

doc.add_heading('2.1.3  Maven构建工具', level=3)
add_para('Maven是Apache软件基金会开发的项目管理和构建工具，基于项目对象模型（POM）的概念，'
         '通过配置文件管理项目的依赖、构建、测试和部署流程。Maven的依赖管理机制使得项目中第三方库的引入和管理变得简单高效。')

doc.add_heading('2.2  后端技术', level=2)

doc.add_heading('2.2.1  Spring Boot框架', level=3)
add_para('Spring Boot是由Pivotal团队开发的全新框架，旨在简化Spring应用的初始搭建和开发过程。'
         '它采用"约定优于配置"的理念，内置了自动配置、起步依赖、Actuator监控等特性，'
         '使得开发者能够快速构建独立运行的、生产级别的Spring应用。'
         '本系统使用Spring Boot 2.7.15作为基础框架，集成了Spring Web模块构建RESTful API。')

doc.add_heading('2.2.2  MyBatis-Plus框架', level=3)
add_para('MyBatis-Plus是MyBatis的增强工具，在MyBatis的基础上进行了功能扩展，'
         '提供了通用Mapper、通用Service、分页插件、条件构造器等功能，'
         '极大地简化了数据库操作代码的编写。本系统使用MyBatis-Plus 3.5.3.1版本，'
         '通过继承BaseMapper和ServiceImpl实现了零SQL的CRUD操作，'
         '同时使用LambdaQueryWrapper构建类型安全的查询条件。')

doc.add_heading('2.2.3  Sa-Token认证框架', level=3)
add_para('Sa-Token是一个轻量级的Java权限认证框架，提供了登录认证、权限认证、'
         'Session会话、单点登录、OAuth2.0等功能。相比Spring Security，Sa-Token更加轻量级，'
         'API设计简单直观，学习成本低。本系统使用Sa-Token 1.37.0实现用户登录认证和接口鉴权，'
         '密码采用MD5加密存储，token有效期为30天。')

doc.add_heading('2.2.4  Knife4j接口文档', level=3)
add_para('Knife4j是基于Swagger的Java API文档增强工具，为Spring Boot项目提供了美观的在线API文档界面。'
         '它支持接口分组、参数说明、在线调试等功能，前后端开发人员可以通过Knife4j文档快速了解接口定义并进行调试。'
         '本系统使用Knife4j 3.0.3自动生成RESTful接口文档。')

doc.add_heading('2.3  其他工具库', level=2)

doc.add_heading('2.3.1  Lombok', level=3)
add_para('Lombok是一个Java库，通过注解的方式在编译期自动生成getter/setter、toString、构造器等模板代码，'
         '减少了代码冗余，提高了代码的可读性和开发效率。')

doc.add_heading('2.3.2  Hutool工具类', level=3)
add_para('Hutool是一个功能丰富的Java工具类库，提供了字符串处理、日期处理、文件操作、加密解密等常用工具方法。'
         '本系统使用Hutool的StrUtil工具类进行字符串非空判断等操作。')

doc.add_heading('2.3.3  C3P0连接池', level=3)
add_para('C3P0是一个开源的JDBC连接池，提供了连接池管理、Statement池管理等功能。'
         '它能够自动回收空闲连接，提高数据库连接的复用率，提升系统的响应性能。'
         '本系统配置了最小连接数5、最大连接数20的连接池参数。')

doc.add_heading('2.3.4  EasyExcel', level=3)
add_para('EasyExcel是阿里巴巴开源的Excel处理工具，基于Java注解的方式实现Excel的读写操作，'
         '具有内存占用低、处理速度快的特点，适合处理大量数据的导入导出场景。')

add_page_break()

# ============================================================
# 第3章 系统分析
# ============================================================
doc.add_heading('第3章  系统分析', level=1)

doc.add_heading('3.1  可行性分析', level=2)

doc.add_heading('3.1.1  经济可行性', level=3)
add_para('本系统选用的所有技术均为开源免费技术，包括Spring Boot、MyBatis-Plus、Sa-Token、'
         'MySQL、Knife4j等，不需要支付任何商业授权费用。开发工具IntelliJ IDEA可使用社区版免费开发。'
         '系统的部署运行仅需一台普通服务器即可，硬件成本低。因此系统在经济上具有充分的可行性。')

doc.add_heading('3.1.2  技术可行性', level=3)
add_para('本系统采用的技术栈均为当前Java开发领域的主流技术，技术成熟稳定，'
         '社区活跃，文档丰富。Spring Boot框架简化了应用配置和部署流程，'
         'MyBatis-Plus提供了开箱即用的数据库操作能力，Sa-Token提供了简洁的认证鉴权方案。'
         '开发人员具备相关技术基础，能够顺利完成系统开发。')

doc.add_heading('3.1.3  操作可行性', level=3)
add_para('本系统提供RESTful API接口和Knife4j在线文档界面，管理员可以通过Swagger页面直接进行接口调试和操作。'
         '系统接口设计简洁明了，遵循HTTP标准方法（GET/POST/PUT/DELETE），操作方式直观易懂。'
         '统一的数据返回格式便于前端对接和调试。')

doc.add_heading('3.2  需求分析', level=2)

doc.add_heading('3.2.1  用户模块需求', level=3)
add_para('系统需要提供用户注册和登录功能。用户通过用户名和密码进行注册，注册时系统自动对密码进行MD5加密。'
         '登录成功后系统返回Sa-Token令牌，后续请求需携带此令牌进行身份验证。')
add_para('用户模块的具体功能需求如下：')
add_para('（1）用户注册：输入用户名和密码完成注册，系统校验用户名唯一性。')
add_para('（2）用户登录：输入用户名和密码进行登录验证，登录成功返回token。')

doc.add_heading('3.2.2  员工管理模块需求', level=3)
add_para('员工管理是系统的核心模块，管理员可以对员工信息进行全面的管理操作。具体功能需求如下：')
add_para('（1）分页查询：支持分页查询员工列表，可按姓名和用户名进行模糊搜索，结果按ID降序排列。')
add_para('（2）新增员工：录入员工基本信息（用户名、姓名、薪资），系统校验必填项和用户名唯一性。')
add_para('（3）修改员工：根据员工ID修改员工信息。')
add_para('（4）删除员工：根据员工ID删除员工记录。')
add_para('（5）按ID查询：根据员工ID查询员工详细信息。')
add_para('（6）照片上传：支持上传员工照片，照片以时间戳重命名存储到服务器本地。')
add_para('（7）工资统计：统计所有员工的总人数、总薪资、平均薪资、最高薪资和最低薪资。')
add_para('（8）薪资区间统计：按薪资区间（0-3000、3000-6000、6000-10000、10000+）统计各区间员工人数。')

doc.add_heading('3.2.3  非功能性需求', level=3)
add_para('（1）安全性：用户密码采用MD5加密存储，登录后凭token访问接口，未登录请求被拦截。')
add_para('（2）跨域支持：系统配置CORS全局跨域，允许前端不同域名的请求访问。')
add_para('（3）异常处理：系统具备全局异常处理机制，统一返回规范的错误信息格式。')
add_para('（4）接口文档：系统自动生成Knife4j在线接口文档，方便前后端协作。')

add_page_break()

# ============================================================
# 第4章 系统设计
# ============================================================
doc.add_heading('第4章  系统设计', level=1)

doc.add_heading('4.1  系统总体架构', level=2)
add_para('本系统采用前后端分离的B/S架构，整体分为三层：')
add_para('（1）表现层（Controller）：负责接收HTTP请求，参数校验，调用业务层方法，返回统一格式的响应结果。'
         '包括EmployeeController（员工管理接口）和UserController（用户认证接口）。')
add_para('（2）业务层（Service）：负责核心业务逻辑处理，包括数据校验、业务规则判断、'
         '统计数据计算等。主要包括EmployeeServiceImpl和UserServiceImpl两个实现类。')
add_para('（3）数据访问层（Mapper）：负责与MySQL数据库进行交互，通过MyBatis-Plus的BaseMapper'
         '提供基础CRUD操作。包括EmployeeMapper和UserMapper。')

doc.add_heading('4.2  功能模块设计', level=2)

doc.add_heading('4.2.1  用户认证模块', level=3)
add_para('用户认证模块包含注册和登录两个功能。注册时系统校验用户名是否已存在，通过MD5加密存储密码。'
         '登录时系统验证用户名和密码的正确性，验证通过后调用Sa-Token的StpUtil.login()方法创建会话，'
         '并返回当前token值供前端存储和使用。')
add_para('用户认证流程如下：'
         '（1）注册：用户提交用户名和密码 → 系统校验用户名唯一性 → MD5加密密码 → 保存用户信息到数据库。'
         '（2）登录：用户提交用户名和密码 → 系统查询用户信息 → 验证密码 → 创建Sa-Token会话 → 返回token。')

doc.add_heading('4.2.2  员工管理模块', level=3)
add_para('员工管理模块是系统的核心功能模块，提供了员工信息的完整生命周期管理。'
         '各功能的处理流程如下：')
add_para('（1）分页查询：接收分页参数和可选的模糊查询条件 → 构建LambdaQueryWrapper查询条件 → '
         '调用MyBatis-Plus分页插件 → 返回分页数据。')
add_para('（2）新增员工：接收员工信息 → 校验必填项（用户名、姓名、薪资）→ '
         '校验用户名的唯一性 → 保存到数据库 → 返回操作结果。')
add_para('（3）修改员工：接收员工信息（含ID）→ 校验ID非空 → 调用updateById更新数据库 → 返回操作结果。')
add_para('（4）删除员工：接收员工ID → 调用removeById删除数据库记录 → 返回操作结果。')
add_para('（5）按ID查询：接收员工ID → 调用getById查询数据库 → 返回员工详细信息。')
add_para('（6）照片上传：接收MultipartFile文件 → 生成唯一文件名（时间戳+原后缀）→ '
         '保存文件到服务器photos/目录 → 返回文件名。')
add_para('（7）工资统计：查询所有员工记录 → 使用Stream API计算总数、总和、平均值、最大值、最小值 → 返回统计数据。')
add_para('（8）薪资区间统计：遍历所有员工记录 → 按薪资区间分类计数 → 返回各区间的统计数据。')

doc.add_heading('4.3  数据库设计', level=2)

doc.add_heading('4.3.1  数据库概念设计', level=3)
add_para('本系统包含两个实体：用户（User）和员工（Employee）。')
add_para('用户实体包含属性：id（主键）、username（用户名）、password（密码，MD5加密存储）。')
add_para('员工实体包含属性：id（主键）、username（用户名）、name（姓名）、'
         'salary（薪资，BigDecimal类型）、photo（照片文件名）。')

doc.add_heading('4.3.2  数据库逻辑结构设计', level=3)
add_para('系统使用MySQL数据库，数据库名称为employee_db，包含以下两张数据表：')

add_para('用户表（user）的结构如表4.1所示。', first_line_indent=False)
add_table(
    ['字段名', '数据类型', '说明', '是否为空', '备注'],
    [
        ['id', 'BIGINT', '用户ID', '否', '主键，自增'],
        ['username', 'VARCHAR(50)', '用户名', '否', '唯一标识'],
        ['password', 'VARCHAR(255)', '密码', '否', 'MD5加密存储'],
    ],
    col_widths=[3, 3, 3, 2.5, 4]
)
add_para('表4.1  用户表（user）', align=WD_ALIGN_PARAGRAPH.CENTER)

add_para('员工表（employee）的结构如表4.2所示。', first_line_indent=False)
add_table(
    ['字段名', '数据类型', '说明', '是否为空', '备注'],
    [
        ['id', 'BIGINT', '员工ID', '否', '主键，自增'],
        ['username', 'VARCHAR(50)', '用户名', '否', '业务唯一标识'],
        ['name', 'VARCHAR(50)', '姓名', '否', '员工真实姓名'],
        ['salary', 'DECIMAL(10,2)', '薪资', '否', '使用BigDecimal'],
        ['photo', 'VARCHAR(255)', '照片', '是', '存储图片文件名'],
    ],
    col_widths=[3, 3, 3, 2.5, 4]
)
add_para('表4.2  员工表（employee）', align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_heading('4.3.3  数据库建表SQL', level=3)
add_para('CREATE DATABASE IF NOT EXISTS employee_db DEFAULT CHARACTER SET utf8mb4;')
add_para('USE employee_db;')
add_para('CREATE TABLE IF NOT EXISTS user (id BIGINT AUTO_INCREMENT PRIMARY KEY, username VARCHAR(50) NOT NULL, password VARCHAR(255) NOT NULL);')
add_para('CREATE TABLE IF NOT EXISTS employee (id BIGINT AUTO_INCREMENT PRIMARY KEY, username VARCHAR(50) NOT NULL, name VARCHAR(50) NOT NULL, salary DECIMAL(10,2) NOT NULL, photo VARCHAR(255));')

doc.add_heading('4.4  API接口设计', level=2)
add_para('系统采用RESTful风格设计API接口，统一返回Result格式（code: 200/500, msg: 提示信息, data: 数据）。')

add_para('用户模块API接口如表4.3所示。', first_line_indent=False)
add_table(
    ['接口说明', '请求方法', '接口路径', '请求参数'],
    [
        ['用户注册', 'POST', '/user/register', 'JSON Body: {username, password}'],
        ['用户登录', 'POST', '/user/login', 'Form: username, password'],
    ],
    col_widths=[3, 2.5, 4, 6]
)
add_para('表4.3  用户模块API接口', align=WD_ALIGN_PARAGRAPH.CENTER)

add_para('员工管理模块API接口如表4.4所示。', first_line_indent=False)
add_table(
    ['接口说明', '请求方法', '接口路径', '请求参数'],
    [
        ['分页查询', 'GET', '/employee/page', 'pageNum, pageSize, name, username'],
        ['新增员工', 'POST', '/employee/add', 'JSON Body: {username, name, salary}'],
        ['修改员工', 'PUT', '/employee/update', 'JSON Body: {id, username, name, salary, photo}'],
        ['删除员工', 'DELETE', '/employee/delete/{id}', '路径参数: id'],
        ['按ID查询', 'GET', '/employee/get/{id}', '路径参数: id'],
        ['上传照片', 'POST', '/employee/upload', 'Multipart: file'],
        ['工资统计', 'GET', '/employee/statics', '无'],
        ['薪资区间统计', 'GET', '/employee/salaryRange', '无'],
    ],
    col_widths=[3, 2.5, 4, 6]
)
add_para('表4.4  员工管理模块API接口', align=WD_ALIGN_PARAGRAPH.CENTER)

add_page_break()

# ============================================================
# 第5章 系统实现
# ============================================================
doc.add_heading('第5章  系统实现', level=1)

doc.add_heading('5.1  开发环境配置', level=2)
add_para('系统开发环境配置如下：')
add_para('操作系统：Windows 10/11')
add_para('开发工具：IntelliJ IDEA')
add_para('JDK版本：1.8')
add_para('构建工具：Maven 3.6+')
add_para('数据库：MySQL 8.0')
add_para('服务器端口：8989')
add_para('接口文档地址：http://localhost:8989/doc.html')

doc.add_heading('5.2  项目结构', level=2)
add_para('项目采用标准的分层包结构组织代码，主要包结构如下：')
add_para('com.employee — 项目根包，包含启动类EmployeeApplication。')
add_para('com.employee.config — 配置层，包含跨域配置（CorsConfig）、全局异常处理（GlobalExceptionHandler）、'
         'Knife4j配置（Knife4jConfig）、MyBatis-Plus配置（MyBatisPlusConfig）、'
         'Sa-Token配置（SaTokenConfig）。')
add_para('com.employee.controller — 控制器层，包含EmployeeController（员工管理接口）和'
         'UserController（用户认证接口）。')
add_para('com.employee.entity — 实体层，包含Employee（员工实体）和User（用户实体），'
         '使用Lombok的@Data注解自动生成getter/setter。')
add_para('com.employee.mapper — 数据访问层，包含EmployeeMapper和UserMapper，'
         '均继承MyBatis-Plus的BaseMapper获得基础CRUD能力。')
add_para('com.employee.service — 服务层接口，包含IEmployeeService和IUserService。')
add_para('com.employee.service.impl — 服务层实现，包含EmployeeServiceImpl和UserServiceImpl。')
add_para('com.employee.utils — 工具类，包含Result统一响应结果封装类。')

doc.add_heading('5.3  用户认证模块实现', level=2)

doc.add_heading('5.3.1  用户注册', level=3)
add_para('用户注册功能在UserServiceImpl的register()方法中实现。首先通过LambdaQueryWrapper构建查询条件，'
         '根据用户名查询数据库，检查该用户名是否已注册。如果用户名已存在，抛出RuntimeException异常。'
         '如果用户名可用，则使用Sa-Token提供的SaSecureUtil.md5()方法对密码进行MD5加密，'
         '然后调用save()方法将用户信息保存到数据库。')

doc.add_heading('5.3.2  用户登录', level=3)
add_para('用户登录功能在UserServiceImpl的login()方法中实现。首先根据用户名查询数据库获取用户信息，'
         '如果用户不存在则抛出"用户名不存在"异常。如果用户存在，则将输入的密码进行MD5加密后与数据库中的密码进行比对，'
         '密码不匹配则抛出"密码错误"异常。验证通过后，调用StpUtil.login()方法创建Sa-Token会话，'
         '并使用StpUtil.getTokenValue()返回当前会话的token值，前端获取token后存入本地存储，'
         '后续请求在Header中携带token完成身份验证。')

doc.add_heading('5.3.3  认证拦截配置', level=3)
add_para('SaTokenConfig配置类实现了WebMvcConfigurer接口，通过addInterceptors()方法注册SaInterceptor拦截器。'
         '拦截器作用于所有路径（/**），但排除了登录（/user/login）、注册（/user/register）、'
         '接口文档（/doc.html）、Swagger资源（/webjars/**、/swagger-resources、/v2/api-docs）等路径。')
add_para('系统在application.yml中配置了Sa-Token的详细参数：token名称为"token"，超时时间为2592000秒（30天），'
         '开启注解鉴权模式（annotation-check: true），以及接口文档的分组扫描配置。')

doc.add_heading('5.3.4  全局异常处理', level=3)
add_para('GlobalExceptionHandler类使用@RestControllerAdvice注解实现对全局异常的捕获。'
         '当用户访问受保护接口但未登录时，Sa-Token抛出NotLoginException异常，'
         '全局异常处理器捕获该异常并返回统一格式的错误信息："未登录，请先登录！"。'
         '对于其他未预期的异常，同样进行捕获并返回"系统异常"的提示信息，'
         '同时在控制台打印异常堆栈信息，方便排查问题。')

doc.add_heading('5.4  员工管理模块实现', level=2)

doc.add_heading('5.4.1  分页查询实现', level=3)
add_para('分页查询功能在EmployeeServiceImpl的pageList()方法中实现。方法接收pageNum（页码，默认1）、'
         'pageSize（每页条数，默认10）、name（姓名，可选）和username（用户名，可选）四个参数。')
add_para('实现逻辑：创建LambdaQueryWrapper<Employee>查询包装器，当name参数不为空时添加姓名模糊查询条件，'
         '当username参数不为空时添加用户名模糊查询条件。然后按ID降序排序，'
         '最后调用MyBatis-Plus的page()方法执行分页查询，返回包含总记录数和当前页数据的Page对象。')

doc.add_heading('5.4.2  新增员工实现', level=3)
add_para('新增员工功能在EmployeeServiceImpl的add()方法中实现。首先进行必填项校验，'
         '使用Hutool的StrUtil.isBlank()方法判断用户名、姓名和薪资是否为空，'
         '任一为空则返回错误提示。然后通过LambdaQueryWrapper检查用户名是否已被其他员工使用，'
         '如果重复则返回"该用户名已存在"的错误提示。校验通过后调用save()方法保存员工信息到数据库。')

doc.add_heading('5.4.3  修改员工实现', level=3)
add_para('修改员工功能在EmployeeServiceImpl的update()方法中实现。首先校验员工ID是否为空，'
         '如果为空则返回"员工ID不能为空"的错误提示。校验通过后调用MyBatis-Plus的updateById()方法，'
         '根据ID更新员工信息。该方法会根据实体对象中非空的字段进行选择性更新。')

doc.add_heading('5.4.4  删除员工实现', level=3)
add_para('删除员工功能在EmployeeServiceImpl的delete()方法中实现，直接调用MyBatis-Plus的removeById()方法，'
         '根据传入的员工ID删除对应的数据库记录。操作成功返回"删除成功"提示信息。')

doc.add_heading('5.4.5  照片上传实现', level=3)
add_para('照片上传功能在EmployeeServiceImpl的uploadPhoto()方法中实现。方法接收Spring MVC的MultipartFile对象。'
         '处理流程：首先获取原始文件名的后缀（如.jpg），然后使用System.currentTimeMillis()生成时间戳作为新文件名，'
         '避免文件重名冲突。接着获取项目根目录并拼接photos/文件夹路径，'
         '如果该目录不存在则调用mkdirs()创建。最后调用file.transferTo()方法将文件保存到服务器本地，'
         '返回生成的文件名供前端使用。系统在SaTokenConfig中还配置了/photos/**路径的静态资源映射，'
         '使得上传的照片可以通过URL直接访问。')

doc.add_heading('5.4.6  工资统计实现', level=3)
add_para('工资统计功能在EmployeeServiceImpl的statics()方法中实现。首先调用count()方法获取员工总人数，'
         '然后调用list()方法查询所有员工记录。如果列表为空，则返回各项均为0的默认统计结果。'
         '如果列表不为空，使用Java 8 Stream API对员工列表进行流式计算：'
         '使用reduce()方法累加所有员工的薪资得到总薪资，'
         '将总薪资除以员工人数并四舍五入保留两位小数得到平均薪资，'
         '使用max()方法获取最高薪资，使用min()方法获取最低薪资。'
         '最终将总人数、总薪资、平均薪资、最高薪资和最低薪资封装到Map中返回。')

doc.add_heading('5.4.7  薪资区间统计实现', level=3)
add_para('薪资区间统计功能在EmployeeServiceImpl的salaryRange()方法中实现。'
         '首先查询所有员工列表，然后遍历每个员工，根据其薪资值将其歸入对应的区间：'
         '0-3000（含3000）、3000-6000（含6000）、6000-10000（含10000）和10000以上。'
         '使用BigDecimal的compareTo()方法进行精确的数值比较，避免浮点数精度问题。'
         '统计完成后将四个区间的人数封装到Map中返回，键名分别为"0-3k"、"3k-6k"、"6k-10k"、"10k+"。')

doc.add_heading('5.5  MyBatis-Plus分页配置', level=2)
add_para('MyBatisPlusConfig配置类创建了MybatisPlusInterceptor拦截器，并向其中添加了PaginationInnerInterceptor分页插件，'
         '指定数据库类型为MySQL。该插件拦截SQL执行，在查询语句中添加LIMIT和OFFSET子句，'
         '实现物理分页查询，提高大数据量场景下的查询效率。')

doc.add_heading('5.6  跨域配置', level=2)
add_para('CorsConfig配置类实现了WebMvcConfigurer接口，重写addCorsMappings()方法配置全局跨域策略。'
         '系统允许所有来源（allowedOriginPatterns("*")）、所有HTTP方法（GET/POST/PUT/DELETE）、'
         '所有请求头和响应头，并允许携带Cookie凭证（allowCredentials(true)），'
         '满足前后端分离部署时的跨域访问需求。')

add_page_break()

# ============================================================
# 第6章 系统测试
# ============================================================
doc.add_heading('第6章  系统测试', level=1)

doc.add_heading('6.1  测试目标与环境', level=2)
add_para('系统测试的目标是验证系统各功能模块是否按照需求正确运行，检查系统对异常输入的处理是否正确，'
         '确保系统运行的稳定性和可靠性。')
add_para('测试环境：操作系统Windows 10，JDK 1.8，浏览器使用Microsoft Edge，'
         '测试工具为Knife4j在线接口调试页面和Postman。')

doc.add_heading('6.2  用户模块测试', level=2)

doc.add_heading('6.2.1  用户注册功能测试', level=3)
add_para('用户注册功能的测试用例及结果如表6.1所示。', first_line_indent=False)
add_table(
    ['序号', '测试场景', '测试操作', '预期结果', '实际结果'],
    [
        ['1', '正常注册', '输入未注册的用户名和密码进行注册', '注册成功', '与预期一致'],
        ['2', '用户名重复', '使用已注册的用户名再次注册', '注册失败，提示用户名已存在', '与预期一致'],
        ['3', '用户名为空', '用户名为空，提交注册请求', '注册失败，提示用户名已存在', '与预期一致'],
    ],
    col_widths=[1.2, 3, 4, 3.5, 3.5]
)
add_para('表6.1  用户注册功能测试用例', align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_heading('6.2.2  用户登录功能测试', level=3)
add_para('用户登录功能的测试用例及结果如表6.2所示。', first_line_indent=False)
add_table(
    ['序号', '测试场景', '测试操作', '预期结果', '实际结果'],
    [
        ['1', '正确登录', '输入正确的用户名和密码', '登录成功，返回token', '与预期一致'],
        ['2', '密码错误', '输入正确的用户名和错误的密码', '登录失败，提示密码错误', '与预期一致'],
        ['3', '用户名不存在', '输入不存在的用户名', '登录失败，提示用户名不存在', '与预期一致'],
        ['4', '未登录访问', '不携带token访问/employee/page', '提示未登录，请先登录', '与预期一致'],
    ],
    col_widths=[1.2, 3, 4, 3.5, 3.5]
)
add_para('表6.2  用户登录功能测试用例', align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_heading('6.3  员工管理模块测试', level=2)

doc.add_heading('6.3.1  员工分页查询测试', level=3)
add_para('员工分页查询功能的测试用例及结果如表6.3所示。', first_line_indent=False)
add_table(
    ['序号', '测试场景', '测试操作', '预期结果', '实际结果'],
    [
        ['1', '默认分页', '不传参数查询第一页', '返回第1页，每页10条', '与预期一致'],
        ['2', '自定义分页', 'pageNum=2, pageSize=5', '返回第2页，每页5条', '与预期一致'],
        ['3', '姓名模糊查询', 'name=张', '返回姓名中包含"张"的员工', '与预期一致'],
        ['4', '用户名模糊查询', 'username=zs', '返回用户名中包含"zs"的员工', '与预期一致'],
        ['5', '组合查询', 'name=张&username=z', '返回同时满足条件的员工', '与预期一致'],
    ],
    col_widths=[1.2, 3, 4, 3.5, 3.5]
)
add_para('表6.3  员工分页查询测试用例', align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_heading('6.3.2  员工增删改查测试', level=3)
add_para('员工增删改查的测试用例及结果如表6.4所示。', first_line_indent=False)
add_table(
    ['序号', '测试场景', '测试操作', '预期结果', '实际结果'],
    [
        ['1', '新增员工', '提交完整的员工信息（username, name, salary）', '新增成功', '与预期一致'],
        ['2', '新增-缺少必填项', '缺少salary字段提交', '新增失败，提示必填项不能为空', '与预期一致'],
        ['3', '新增-用户名重复', '使用已存在的username新增员工', '新增失败，提示用户名已存在', '与预期一致'],
        ['4', '修改员工', '提交包含ID的员工修改信息', '修改成功', '与预期一致'],
        ['5', '修改-缺少ID', '修改时未提交员工ID', '修改失败，提示ID不能为空', '与预期一致'],
        ['6', '按ID查询', '根据存在的员工ID查询', '返回员工详细信息', '与预期一致'],
        ['7', '删除员工', '根据员工ID删除员工', '删除成功', '与预期一致'],
    ],
    col_widths=[1.2, 3, 4, 3.5, 3.5]
)
add_para('表6.4  员工增删改查测试用例', align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_heading('6.3.3  工资统计测试', level=3)
add_para('工资统计功能的测试用例及结果如表6.5所示。', first_line_indent=False)
add_table(
    ['序号', '测试场景', '测试操作', '预期结果', '实际结果'],
    [
        ['1', '有员工数据', '系统中存在员工数据时查询统计', '返回正确的总人数、总薪资、平均薪资、最高最低薪资', '与预期一致'],
        ['2', '无员工数据', '系统中无员工数据时查询统计', '返回各项均为0的统计结果', '与预期一致'],
        ['3', '薪资区间统计', '查询薪资区间分布', '返回四个区间的人数统计', '与预期一致'],
    ],
    col_widths=[1.2, 3, 4, 3.5, 3.5]
)
add_para('表6.5  工资统计功能测试用例', align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_heading('6.4  测试总结', level=2)
add_para('通过对系统各功能模块的全面测试，所有测试用例的实际结果均与预期结果一致。'
         '系统能够正确处理正常的业务操作，同时对异常输入（如空值、重复值、不存在的资源等）'
         '也能给出合理的错误提示。系统的认证拦截机制工作正常，未登录用户无法访问受保护的接口。'
         '整体而言，系统功能完整，运行稳定，达到了预期的设计目标。')

add_page_break()

# ============================================================
# 总结与展望
# ============================================================
doc.add_heading('总结与展望', level=1)

doc.add_heading('总结', level=2)
add_para('本文设计并实现了一个基于Spring Boot的员工管理系统。系统采用前后端分离的B/S架构，'
         '后端使用Spring Boot 2.7.15作为核心框架，集成MyBatis-Plus实现数据库操作，'
         '使用Sa-Token实现用户认证和接口鉴权，使用Knife4j自动生成API接口文档。')
add_para('系统实现了两大功能模块：用户认证模块（注册和登录）和员工管理模块（分页查询、新增、修改、删除、'
         '按ID查询、照片上传、工资统计、薪资区间统计）。系统对用户密码进行MD5加密存储，'
         '通过Token机制保护接口安全，提供了全局异常处理和统一响应格式。')
add_para('通过本次开发，深入理解了Spring Boot框架的自动配置原理、MyBatis-Plus的便捷CRUD操作、'
         'Sa-Token的认证鉴权机制以及RESTful API的设计规范。系统的分层架构设计使得代码结构清晰，'
         '各层职责明确，便于后续的维护和功能扩展。')

doc.add_heading('展望', level=2)
add_para('虽然本系统已完成基本功能开发并通过测试，但仍存在以下可以改进的方向：')
add_para('（1）前端界面开发：当前系统仅提供后端API接口和Knife4j调试页面，'
         '后续可以开发基于Vue.js或React的Web前端管理界面，提供更好的用户体验。')
add_para('（2）角色权限管理：当前系统仅有基础的登录认证，后续可引入RBAC权限模型，'
         '区分管理员和普通用户角色，实现不同角色的差异化权限控制。')
add_para('（3）数据导出功能：利用项目已引入的EasyExcel依赖，实现员工数据的Excel批量导入导出功能，'
         '方便数据的迁移和报表生成。')
add_para('（4）操作日志记录：增加操作日志功能，记录管理员的关键操作（如新增、修改、删除员工），'
         '便于审计和问题追溯。')
add_para('（5）数据校验增强：使用@Valid注解和JSR303校验规范对请求参数进行更全面的校验，'
         '替代当前在Service层手动校验的方式。')
add_para('（6）员工部门管理：增加部门实体和部门管理功能，支持员工按部门分类管理，'
         '增强系统的组织架构管理能力。')
add_para('（7）容器化部署：编写Dockerfile和docker-compose配置，实现系统的容器化一键部署，'
         '降低运维复杂度。')

# ============================================================
# 保存文档
# ============================================================
output_path = '基于springboot的员工管理系统-样例.docx'
doc.save(output_path)
print(f'文档已生成：{output_path}')
