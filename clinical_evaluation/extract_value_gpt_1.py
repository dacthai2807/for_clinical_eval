import openai
import os
from dotenv import load_dotenv
import json

load_dotenv()
openai.api_key = 'OPENAI_API_KEY'


# =========================
# NORMALIZATION MAPPINGS
# =========================
hinh_dang_ton_thuong = {
    "hạch": [
        'hạch', 'hạch bạch huyết', 'hạch nhỏ', 'hạch hạ đòn', 'hạch lympho',
        'hạch lympho cạnh bên phải của khí quản', 'hạch lớn nhất', 'hạch nách',
        'hạch nách nhỏ', 'hạch thượng đòn', 'hạch trung thất', 'hạch trung thất nhỏ',
        'hạch ở vùng nách', "Hình ảnh nhiều hạch", "Hình ảnh nhiều hạch nhỏ", "Nhiều hạch",
        "Hình ảnh vài hạch", "Hình ảnh vài hạch nhỏ", "Vài hạch", "Hình ảnh vài hạch cổ",
        "Hình ảnh vài hạch trung thất", "Hình ảnh nhiều hạch trung thất",
        "Hình ảnh nhiều hạch tạo thành chuỗi", "Vài hạch, còn cấu trúc rốn hạch",
        "Hình ảnh vài hạch trung thất có vôi hoá bên trong", 'Hạch nách', 'Hạch nách nhỏ',
        'Hạch trung thất', 'Hạch cạnh bên phải khí quản đoạn cao', 'Hạch cổ',
        'Hạch ở trước và cạnh trái khí quản đoạn thấp', 'Hạch ở trước và dưới carina',
        'Hình ảnh hạch', 'Hình ảnh hạch nhỏ', 'Hình ảnh hạch trung thất',
        'Hình ảnh nhiều hạch tạo thành đám', 'Hạch', 'Hạch cạnh khí quản',
        'Hạch cạnh thực quản', 'Hạch nhỏ', 'Hạch dưới carina, rốn phổi hai bên',
        'Hạch rốn phổi hai bên', 'Hạch thượng đòn phải',
        'Hạch thượng đòn phải, hạch trung thất', 'Hạch trung thất nhỏ',
        'Hạch trước cơ ức đòn chũm bên phải', 'Hạch lớn', 'Hạch trước carina',
        'Hạch trước khí quản', 'Nhiều hạch nhỏ', 'Hình ảnh hạch nách',
        'Hình ảnh hạch trung thất nhỏ', 'Hạch nhỏ vôi hóa', 'Hạch rốn phổi',
        'Hạch trước và dưới carina',
    ],
    "nốt mờ": [
        'Nốt mờ bờ không thuần nhất', 'Nốt mờ có bờ không đều', 'Nốt mờ dạng hang',
        'Nốt mờ dưới màng phổi', 'Nốt mờ vôi hóa', 'Hình ảnh nốt mờ bán đặc',
        'Hình ảnh nốt mờ đặc', 'Hình ảnh nốt mờ, bờ đa cung', "hình ảnh nốt mờ",
        "hình ảnh nốt mờ nhỏ", "hình ảnh vài nốt mờ rải rác", "nốt mờ vôi hóa",
        "nốt mờ", "dải mờ và nốt mờ", "hình ảnh vài nốt mờ",
        "dày tổ chức kẽ, nhiều nốt mờ nhỏ", "hình ảnh nốt mờ bờ tua gai",
        "hình ảnh nốt mờ bờ đa cung", "hình ảnh nốt mờ phá hủy hang lệch tâm",
        "hình ảnh nốt mờ bán đặc", "hình ảnh nhiều nốt mờ rải rác",
        "hình ảnh dày tổ chức kẽ và vài nốt mờ nhỏ", "hình nốt mờ nhỏ",
        "hình ảnh nốt mờ có tỉ trọng kim loại", "hình ảnh nốt mờ, bờ tua gai",
        "đám mờ và nốt mờ có vôi hóa", 'Hình ảnh nốt mờ đặc', 'nốt mờ',
        'nốt mờ bờ đa cung', 'Nốt mờ, bờ đa cung', 'nốt mờ dưới màng phổi',
        'nốt mờ nhỏ', 'Nốt mờ bờ tua gai', 'Nốt mờ bờ đa cung',
        'nốt mờ và nốt mờ nhỏ rải rác', 'nốt mờ với bờ đa cung', 'nốt mờ kính',
        'Hình ảnh nốt mờ dưới màng phổi', 'Nhiều nốt mờ', 'Nốt mờ bờ đa cung',
        'Nốt mờ nhỏ', 'Nốt mờ vài hạch', 'nhiều nốt mờ nhỏ', 'Hình ảnh nốt mờ',
        'Hình ảnh nốt mờ bờ tua gai', 'Hình ảnh nốt mờ bờ đa cung', 'Nốt mờ',
        'Hình ảnh nốt mờ, bờ tua gai', 'Nhiều nốt mờ rải rác',
        'Nhiều nốt mờ vôi hóa', 'Hình ảnh nốt mờ bờ không đều',
        'Hình ảnh nốt mờ có bờ không đều',
    ],
    "kính mờ": [
        "nốt mờ kính và dày thành phế nang", 'Nốt mờ kính', "hình ảnh nốt mờ kính",
        'Hình ảnh nốt mờ kính', 'Tổn thương dạng kính mờ', "hình ảnh đám kính mờ",
        "kính mờ", "hình ảnh nốt kính mờ", "hình ảnh vài nốt kính mờ"
    ],
    "khối mờ": [
        'Khối mờ có bờ không đều', 'Khối mờ', 'Hình ảnh khối mờ bờ không thuần nhất',
        'khối mờ', 'khối mờ bờ đa cung', 'khối mờ với bờ đa cung',
        'khối mờ, có bờ tua gai', "hình ảnh khối mờ bờ đa cung",
        "hình ảnh khối mờ, bờ tua gai", "hình ảnh khối mờ, có cấu trúc dạng hang",
        "hình ảnh khối mờ, bờ đa cung, tua gai", "hình ảnh khối mờ, bờ đa cung, hoại tử",
        "hình ảnh khối mờ bờ tua gai", "hình ảnh khối mờ đa cung", "hình ảnh khối mờ",
        "hình ảnh khối mờ, bờ đa cung", 'Hình ảnh khối', 'Hình ảnh khối mờ',
        'Hình ảnh khối mờ bờ tua gai', 'Hình ảnh khối mờ bờ đa cung',
        'Hình ảnh khối mờ, bờ đa cung', "đám mờ và nốt mờ có vôi hóa",
        "hình ảnh đám mờ không thuần nhất", "hình ảnh đám mờ",
        "hình ảnh đám mờ hình tam giác", 'Hình ảnh đám mờ bờ đa cung',
    ],
    "dày màng phổi": [
        "hình ảnh dày màng phổi khu trú", "dày màng phổi thành sau và thành bên phổi trái, vôi hóa",
        "hình ảnh dày màng phổi trung thất", "dày màng phổi, tràn dịch màng phổi gây xẹp phổi",
        "dày màng phổi", "hình ảnh dày màng phổi", 'Hình ảnh dày màng phổi',
        'Hình ảnh dày khu trú màng phổi', 'Dày khu trú màng phổi',
        'Dày màng phổi thành sau bên phải', 'Dày màng ngoài màng phổi trái',
        'Dày màng phổi khu trú', 'Dày màng phổi', 'Hình ảnh dày màng phổi phải',
        'Hình ảnh dày màng phổi thành bên bên phải',
        'Hình ảnh dày màng phổi thành bên bên trái',
        'Hình ảnh dày màng phổi thành bên phải',
    ],
    "dày tổ chức kẽ": [
        "hình ảnh dày tổ chức kẽ và vài nốt mờ nhỏ",
        "dày tổ chức kẽ lan tỏa, mờ kính dạng chổi cây (tree-in-bud)",
        "dày tổ chức kẽ", "dày tổ chức kẽ, nhiều nốt mờ nhỏ",
        'Hình ảnh dày tổ chức kẽ', 'Hình ảnh dày tổ chức kẽ nhu mô phổi',
        'Dày tổ chức kẽ', 'Dày tổ chức kẽ kèm tổ chức lớn',
        'Dày tổ chức kẽ lan tỏa', "dạng đông đặc kèm dày kẽ",
        "hình ảnh nốt dày kẽ", "hình ảnh dày kẽ nốt lan tỏa", 'Tổn thương dày kẽ',
        'Hình ảnh dày kẽ', 'Hình ảnh tổn thương dày kẽ',
        'Tổn thương dạng hang, thành dày kẽ'
    ],
    "dải mờ": [
        'Hình ảnh dải mờ', "dải mờ", "dải mờ kèm nốt vôi hóa", "vài dải mờ",
        "hình ảnh dải mờ", "dải mờ và nốt mờ", "dải mờ rải rác", 'Dải mờ',
    ],
    "đông đặc": [
        "hình ảnh đám đông đặc kèm tổn thương dạng hang thành dày không đều",
        "hình ảnh đám tổn thương đông đặc", 'Tổn thương dạng đông đặc',
        'Hình ảnh tổn thương dạng xơ', 'Hình ảnh tổn thương dạng đông đặc',
        "hình ảnh dạng đông đặc", "hình ảnh đám đông đặc",
    ],
    "tràn dịch": [
        "hình ảnh dày khu trú màng phổi và tràn dịch khoang màng phổi",
        "hình ảnh dày dính và tràn dịch màng phổi trái",
        "dày khu trú màng phổi trung thất và tràn dịch khoang màng phổi",
        "dày màng phổi, tràn dịch màng phổi gây xẹp phổi",
        'Tràn dịch màng phổi',
    ],
    "mô mềm": [
        "hình ảnh nốt mô mềm có  , tăng chuyển hóa fdg (suvmax: 3,4)",
        'Tổn thương tỉ trọng mô mềm', 'Hình ảnh tổn thương tỉ trọng mô mềm',
        'Hình ảnh tổn thương tỷ trọng mô mềm', 'Hình ảnh khối tổn thương tỉ trọng mô mềm',
        "khối tỉ trọng tổ chức",
    ],
    "dày thành": [
        "hình ảnh dày thành", 'Tổn thương dày thành', 'Dày nhẹ niêm mạc',
        'Dày niêm mạc', 'Dày thành gây hẹp lòng thực quản', 'Dày thành thực quản',
        "dày thành", 'Dày thành thực quản', 'Dày thành', 'Hình ảnh dày khu trú',
        'Dày không đều', 'Hình ảnh dày sống mạch chủ ngực',
        'Hình ảnh dày thành và gây hẹp lòng thực quản 1/3 giữa',
        'Hình ảnh dày thành và tăng chuyển hóa FDG không đều',
        'Hình ảnh dày tổ chức cạnh màng phổi', 'Hình ảnh tổn thương dày thành',
        'Dày mặt không thất tính', 'Dày khu trú',
    ],
    "nốt vôi hoá": [
        "hình ảnh nốt vôi hóa", 'Hình ảnh nốt vôi hóa', "nốt vôi hóa", 'Nốt vôi hóa',
    ],
    "tăng chuyển hoá": [
        "tăng nhẹ chuyển hóa fdg không đặc hiệu", "tăng nhẹ chuyển hóa fdg",
        "tăng chuyển hóa fdg", "tăng chuyển hóa fdg không đặc hiệu",
        'Hình ảnh tăng chuyển hóa FDG', 'Hình ảnh tăng chuyển hóa FDG khu trú',
        'Hình ảnh tăng chuyển hóa FDG không đều', 'Hình ảnh tăng chuyển hóa FDG lan tỏa',
        'Hình ảnh tăng chuyển hóa FDG ở nhu mô hai phổi', 'Hình ảnh tăng chuyển hóa không đặc hiệu',
        'Hình ảnh tổn thương tăng chuyển hóa FDG không đều', 'Tăng chuyển hóa FDG không đặc hiệu',
        'Hình ảnh tăng nhẹ chuyển hóa', 'Hình ảnh tăng nhẹ chuyển hóa FDG',
        'Hình ảnh tăng chuyển hóa FDG không đối xứ hơi', 'Tăng chuyển hóa FDG khu trú',
        'Tăng nhẹ chuyển hóa', 'Tăng nhẹ, không đều',
        'Hình ảnh tăng chuyển hóa FDG không đặc hiệu', 'Hình ảnh bắt xạ thùy trên',
    ],
    "khac": [
        'Không có', 'Kén khí', 'Khung đại tràng', "không đặc hiệu", "nốt tuyến thượng thận",
        'Dày tổ chức dưới da', 'Dày khí quản', 'dày nhẹ niêm mạc', 'Dày tuyến vú',
        "khác", 'không có', 'Hình ảnh không đặc hiệu', 'Khí quản đã phẫu thuật',
        'Bất thường ở nhu mô phổi', 'Không đặc hiệu', 'Rìa lưỡi hai bên',
        "tổn thương hủy xương", "tổn thương dạng nụ cành",
        "hình ảnh tổn thương dạng hang thành dày không đều", "tổn thương dày",
        "hình ảnh khối tổn thương", "tổn thương dạng thâm nhiễm", 'Tổn thương',
        'Tổn thương bất thường tại mô phổi', 'Hình ảnh tổn thương dạng lưới nốt',
        'Hình ảnh tổn thương dạng lướn', 'Tổn thương không đặc hiệu'
    ]
}

vi_tri_ton_thuong = {
    "khac": [
        'hố bẹn hai bên', 'thận trái', "dọc phía trong cơ vú", "dưới cơ vú trái", "không có",
        "thành sau hai bên ở ¼ trên ngoài vú trái", "đoạn 1/3 trên", "hai bên", "cạnh phải",
        "½ trên vú phải", "dưới màng ngoài tim", "thành sau", "trong tuyến vú trái",
        "thành trước bên trái", "hạch vú trong bên phải", "½ trên ngoài vú trái",
        "đoạn 1/3 giữa", "trước và sau bên phải", "tuyến vú trái", "thành ngực trước",
        "thành ngực phải", "phần mềm", "bên trái", "cổ tử cung", "rìa lưỡi hai bên",
        "thành sau bên phải", "½ trên vú trái", "bên phải", "thành bên phải",
        "tạo thành chuỗi dọc theo hai bên", "½ trên ngoài vú phải", "¼ trên ngoài vú trái",
        "thành sau hai bên", "dưới hạch vú trái", "ngang mức đốt sống d9"
    ],
    "trung_that": [
        "trung thất ở cạnh phải khí quản đoạn thấp", "đoạn thấp trước khí quản",
        "cạnh thực quản 1/3 trên", "ở rốn phổi phải", "hai bên khí quản đoạn cao",
        "tại cạnh thực quản", "đoạn cao khí quản", "trung thất ở cạnh phải khí quản",
        "cạnh phế quản gốc hai bên", "trung thất ở trước carina", "thực quản 1/3 giữa và dưới",
        "trung thất ở trước khí quản đoạn thấp", "trước và cạnh trái khí quản đoạn thấp",
        "trước và dưới carina", "trước khí quản ở nhóm ii và iii phổi trái",
        "nách và trước khí quản", "hạch cạnh phải khí quản đoạn thấp", "cạnh thực quản",
        "trung thất ở trước mạch máu", "trước động mạch chủ", "trước mạch máu tràn dưới",
        "thực quản đoạn 1/3 dưới", "thực quản đoạn 1/3 giữa", "cạnh phải khí quản đoạn thấp",
        "dưới cung động mạch chủ xuống", "trung thất trước carina",
        "hạch trung thất nằm trước khí quản đoạn thấp", "cạnh phế quản gốc phải",
        "trung thất ở trước", "thực quản đoạn 1/3 trên dưới", "dưới rốn phổi phải",
        "hạch trung thất ở cạnh phải khí quản", "trung thất ở cạnh phế quản gốc phải",
        "nhiều hạch trung thất ở trước khí quản", "dưới carina", "dưới cung động mạch chủ",
        "trung thất trước quai động mạch chủ", "trước khí quản ở cả hai bên",
        "cạnh phế quản gốc trái", "cạnh thực quản đoạn 1/3 dưới",
        "trước và bên phải khí quản", "khí quản đoạn cao",
        "trước và cạnh bên phải khí quản đoạn cao",
        "hạch trung thất ở cạnh phải khí quản đoạn thấp", "bên phải khí quản",
        "hạch dưới quai động mạch chủ", "rốn phổi", "thực quản đoạn 1/3 giữa và dưới",
        "hạch trước khí quản đoạn thấp", "trung thất cạnh phải khí quản đoạn cao",
        "hạch cửa sổ chủ - phổi", "dưới cung động mạch chủ bên phải",
        "trước và bên trái khí quản đoạn thấp", "1/3 dưới rốn phổi phải", "hạch rốn phổi phải",
        "trần phế quản phải", "trước và bên phải khí quản đoạn cao", "dưới quai động mạch chủ",
        "thực quản 1/3 giữa", "cạnh thực quản 1/3 giữa dưới", "hạch ở cạnh thực quản",
        "cạnh thực quản 1/3 dưới", "trung thất ở cạnh khí quản", "hạch rốn phổi trái",
        "trước và cạnh khí quản", "cửa và dưới carina)", "thực quản 1/3 trên",
        "hạch rốn phổi bên phải", "đoạn cao trước khí quản", "cạnh phế quản đoạn thấp",
        "dọc cạnh phải khí quản đoạn thấp", "hạch nhỏ trước mạch máu", "thực quản 1/3 dưới",
        "khu vực thực quản 1/3 trên", "hạch chân hoành trái", "hạch dưới carina",
        "rốn phổi hai bên", "cạnh khí quản", "đoạn thấp", "cửa sổ phế chủ",
        "bên phải khí quản đoạn thấp", "1/3 trên thực quản", "trước và dưới rốn phổi phải",
        "cửa sổ chủ phổi", "cửa sổ chủ - phổi", "trung thất", "thực quản tâm vị",
        "đoạn 1/3 giữa thực quản", "dọc phế quản 2 bên", "thực quản đoạn 1/3 trên",
        "trung thất dọc trước khí quản", "hạch rốn phổi", "trước và bên cạnh thực quản",
        "cạnh tâm hoành phải", "tại cửa sổ phế chủ", "cạnh khí quản đoạn thấp",
        "cửa sổ phế - chủ xung quanh", "rốn phổi phải)", "cạnh quai động mạch chủ",
        "trung thất bên phải khí quản", "trước và cạnh trái khí quản",
        "trung thất cạnh phải khí quản", "trung thất trước mạch máu", "dọc trước mạch máu",
        "trung thất ở cạnh phải khí quản đoạn cao", "trung thất (trước khí quản",
        "tại cạnh phế quản gốc trái", "thành trước và trước khí quản",
        "trước khí quản ở đoạn thấp", "trước và cạnh phải khí quản",
        "hạch cạnh phế quản gốc bên phải", "rốn phổi trái", "hạch rốn phổi hai bên",
        "thành trước bên trái khí quản đoạn thấp", "trước và cạnh khí quản đoạn thấp",
        "trước khí quản ở 1/3 trên", "trung thất ở trước khí quản", "nằm trước mạch máu",
        "hạch trước carina", "cạnh bên phải khí quản đoạn thấp", "cạnh khí quản đoạn cao",
        "trong động mạch chủ bụng", "dọc trước khí quản", "hạch chân hoành phải",
        "hạch rốn phổi 2 bên", "và hạch rốn phổi hai bên",
        "trước và dưới quai động mạch chủ", "phía trước và dưới carina",
        "cạnh thực quản 1/3 giữa", "trước khí quản bên phải đoạn thấp", "hố nách hai bên khí quản",
        "hạch trước mạch máu", "cùng với hạch rốn phổi phải", "trước khí quản",
        "hạch trước và dưới quai động mạch chủ", "trước và cạnh thực quản",
        "1/3 trên đoạn trên thực quản", "cạnh và dưới quai động mạch chủ",
        "dưới màng phổi trung thất đỉnh phổi phải", "cạnh bên phải thực quản đoạn cao",
        "hạch trước và dưới carina", "trước và cạnh khí quản đoạn cao", "dính vào rốn phổi",
        "cạnh phải và trước khí quản", "màng phổi trung thất", "hạch cạnh phế quản gốc trái",
        "nhu mô thực quản", "cạnh hai bên khí quản", "cạnh hai bên khí quản đoạn thấp",
        "trước và cạnh phế quản gốc phải", "hạch cạnh thực quản", "cạnh phải khí quản",
        "hạch cạnh động mạch chủ", "trung thất cạnh khí quản đoạn thấp",
        "trước và cạnh bên phải khí quản", "trước carina", "trung tâm 2 bên khí quản đoạn cao",
        "thực quản đoạn 1/3 giữa dưới", "cạnh bên phải khí quản đoạn cao",
        "1/3 giữa thực quản", "trước mạch máu", "hạch trung thất trước khí quản",
        "hạch nách ở cửa sổ chủ - phổi", "trước khí quản (nhóm ii",
        "trung thất trước khí quản", "trước trái khí quản đoạn cao",
        "trước quai động mạch chủ", "rốn phổi phải", "trước và dưới động mạch chủ bụng",
        "cạnh thực quản đoạn 1/3 trên", "tại cửa sổ chủ phổi", "trước khí quản đoạn thấp",
        "trước khí quản đoạn cao", "trung thất trước", "cạnh phải khí quản đoạn cao"
    ],
    "phoi": [
        'thùy giữa phổi phải', "thùy trái tuyến giáp", "thùy trên phổi trái", "màng phổi phải",
        "hạ phân thùy ii thùy trên", "hạ phân thùy iv thùy lưỡi phổi trái",
        "nhu mô thùy dưới phổi phải", "hai bên phổi", "màng phổi thành bên phải và thành bên trái",
        "thành sau phổi phải", "nhu mô thùy trên phổi trái", "thành sau hai bên phổi",
        "ngoại vi hạ phân thùy iii phổi trái", "rãnh liên thùy bên phải",
        "dưới màng phổi ở cả hai bên", "thùy trên hai phổi", "ngoại vi thùy giữa phổi phải",
        "thùy trên phổi phải", "½ trên phổi phải", "hạ phân thùy i phổi trái",
        "hạ phân thùy 7 phổi trái", "nhu mô phổi hai bên", "hạ phân thùy ii thùy trên phổi trái",
        "dưới màng phổi trái", "ngoại vi thùy dưới phổi phải", "hạ phân thùy vi phổi phải",
        "hạ phân thùy v thùy dưới phổi phải", "đỉnh phổi trái",
        "vùng 1/3 trên và hạ phân thùy vi thùy dưới phổi trái", "màng ngoài màng phổi trái",
        "dưới hàm trước phổi phải", "trung tâm thùy dưới phổi trái",
        "ngoại vi hạ phân thùy iii phổi phải", "hạ phân thùy vi thùy dưới phổi trái",
        "hạ phân thùy i, ii phổi trái", "hạ phân thùy iii phổi phải",
        "hạ phân thùy i thùy trên phổi trái", "vị thùy dưới phổi phải", "thùy dưới phổi trái",
        "màng phổi hai bên", "hai trường phổi", "ngoại vi thùy trên phổi trái",
        "trung tâm thùy trên phổi phải", "ngoại vi thùy trên phổi phải", "hạ phân thùy i phổi phải",
        "hạ phân thùy v thùy dưới phổi trái", "ngoại vi nhu mô thùy trên phổi trái",
        "đỉnh phổi phải", "nhu mô thùy trên hai phổi", "màng phổi thành sau",
        "hạ phân thùy iii thùy trên phổi phải", "hạ phân thùy ii phổi trái",
        "nhu mô phổi 2 bên", "hạ phân thùy vi của thùy trên phổi phải", "thành sau phổi trái",
        "hạ phân thùy trên phổi phải", "hạ phân thùy ix thùy dưới phổi trái",
        "màng phổi thành bên phải", "ngoại vi hai phổi", "phổi phải", "trước màng phổi phải",
        "ngoại vi nhu mô phổi phải", "nhu mô thùy trên phổi phải", "dính vào màng phổi",
        "hạ phân thùy iii thùy trên phổi trái", "hạ phân thùy v phổi trái", "nhu mô tuyến vú phải",
        "nhu mô phổi phải", "dưới màng phổi", "dưới cung ở thùy trên phổi phải",
        "hạ phân thùy v phổi phải", "dưới phổi phải", "màng phổi 2 bên",
        "trung tâm thùy dưới phổi phải", "hạ phân thùy iii phổi trái",
        "dọc tràn dịch màng phổi phải", "dọc theo cơ thành phổi trái", "màng phổi thành bên trái",
        "hai phổi", "hạ phân thùy v thùy giữa phổi phải", "nền phổi phải",
        "dưới màng phổi thùy dưới phổi trái", "tràn dịch màng phổi phải", "xung quanh màng phổi thành sau phổi trái",
        "nhu mô phổi trái", "thành bên phổi trái", "màng phổi thành sau bên phải",
        "thùy trên của cả hai phổi", "nhu mô thùy dưới phổi trái",
        "hạ phân thùy vi thùy dưới phổi phải", "thùy dưới phổi phải",
        "thùy giữa phổi phải", "hạ phân thùy 6 phổi trái", "hạ phân thùy vi phổi trái",
        "dính vào rãnh liên thùy", "thùy trên phổi trái", "thùy giữa phổi trái",
        "thành sau hai bên thùy dưới phổi phải", "thùy dưới hai bên", "nhu mô hai phổi",
        "màng phổi trái", "màng phổi thành sau hai bên", "ngoại vi thùy dưới phổi trái"
    ],
    "bung": [
        "thành trực tràng", "mạc nối phần mềm dạ dày", "cạnh dạ dài", "cạnh tâm vị", "dạ dài", "trực tràng"
    ],
    "cổ": [
        'góc hàm', 'phía trong cơ ức đòn chũm (nhóm iib) hai bên', "thượng đòn phải",
        "hạch cạnh tuyến nước bọt mang tai trái", "nhóm ib và nhóm ii hai bên", "nhóm ib",
        "nhóm ii hai bên", "thượng đòn hai bên", "hạ đòn phải", "nhóm iib trái", "dưới cằm",
        "trước và trong cơ ức đòn chũm trái", "dưới cơ ức đòn chũm bên phải",
        "hai bên thượng đòn", "dọc theo cơ ức đòn chũm", "nhóm vi bên phải",
        "cửa và phía trong cơ ức đòn chũm hai bên", "thượng đòn trái", "hạ đòn hai bên",
        "dọc cơ ức đòn chũm trái"
    ],
    "nách": [
        "nách hai bên", "hạch nách trái", "nách trong 2 hố nách hai bên", "hố nách hai bên",
        "nách phải", "hố nách", "hạch nách phải", "hố nách trái", "nách trái",
        "hố nách phải", "vùng hố nách hai bên", "hạch nách hai bên", "hạch nách nhỏ"
    ]
}

xam_lan_dict = {
    "Không xâm lấn": ["Không", "Không có"],
    "Không rõ": ["Chưa rõ", "Không rõ", "Không xác định"],
    "Rốn phổi phải": [
        "Xâm lấn rốn phổi phải, dính vào màng phổi trung thất",
        "dính vào rãnh liên thùy, xâm lấn rốn phổi phải",
        "dính vào màng phổi thành sau, xâm lấn rốn phổi",
        "Dính vào rốn phổi phải"
    ],
    "Rốn phổi (không rõ bên)": [
        "Xâm lấn rốn phổi, dính vào rãnh liên thùy và màng phổi trung thất",
        "Xâm lấn rốn phổi, dính vào rãnh liên thùy, màng phổi thành sau và trung thất, nghi ngờ xâm lấn tĩnh mạch phổi phải",
        'Nghi ngờ xâm lấn vào rốn phổi hai bên'
    ],
    "Rốn phổi trái": ["Xâm lấn vào rốn phổi bên trái"],
    "Màng phổi": ["Xâm lấn vào màng phổi và thành ngực sau bên trái"],
    "Thành ngực": [
        "Xâm lấn vào thành ngực",
        "Xâm lấn vào thành ngực, cung sau xương sườn 1 trái, gai ngang và cuống sống của D1 và D2"
    ],
    "Động mạch phổi phải": [
        "xung quanh có thâm nhiễm",
        "Xâm lấn xung quanh, nghi ngờ xâm lấn động mạch phổi phải"
    ],
    "Quai động mạch chủ": [
        "dính vào rãnh liên thùy, xâm lấn màng phổi trung thất, quai động mạch chủ, nghi ngờ xâm lấn thực quản đoạn 1/3 trên",
        "Dính vào màng phổi thành trước và màng phổi trung thất, nghi ngờ xâm lấn quai động mạch chủ",
        "Nghi ngờ xâm lấn vào quai động mạch chủ"
    ],
    "Thực quản đoạn 1/3 trên": [
        "dính vào rãnh liên thùy, xâm lấn màng phổi trung thất, quai động mạch chủ, nghi ngờ xâm lấn thực quản đoạn 1/3 trên"
    ],
    "Nắp thanh thiệt": ["Nghi ngờ xâm lấn nắp thanh thiệt"],
    "Tĩnh mạch phổi phải": [
        "Xâm lấn rốn phổi, dính vào rãnh liên thùy, màng phổi thành sau và trung thất, nghi ngờ xâm lấn tĩnh mạch phổi phải"
    ],
    "Cột sống (D1-D2)": [
        "Xâm lấn vào thành ngực, cung sau xương sườn 1 trái, gai ngang và cuống sống của D1 và D2"
    ],
    "Xung quanh": [
        "xung quanh có thâm nhiễm",
        "Xâm lấn xung quanh, nghi ngờ xâm lấn động mạch phổi phải",
        'Nghi ngờ xâm lấn vào các mô xương'
    ],
}

tang_chuyen_hoa = {
    "Có tăng": [
        "Cao", "Có tăng", "Không đều", "Tăng nhẹ", "Tăng nhẹ, không đều",
        "Tăng ít", "cao", "nhẹ", "Di căn hạch"
    ],
    "Không tăng": [
        "Không", "Không tăng", "Không có", "không tăng", "Chưa rõ", "Không rõ", "Không xác định"
    ]
}


def build_mapping_prompt():
    return f"""
BỔ SUNG QUY TẮC CHUẨN HÓA NHÃN LÂM SÀNG (clinical classes) NGẮN GỌN:

Mục tiêu:
- Sau khi trích xuất thông tin từ report, hãy chuẩn hóa một số trường thành nhãn ngắn gọn, thống nhất nghĩa.
- Các mapping dưới đây CHỈ LÀ FEW-SHOT SAMPLES / guideline, KHÔNG PHẢI LUẬT TUYỆT ĐỐI.
- Nếu cụm từ trong report gần nghĩa hoặc tương đương rõ ràng với một nhóm bên dưới thì ưu tiên map về nhãn chuẩn ngắn gọn.
- Nếu không đủ chắc chắn để map, giữ nguyên mô tả gốc nhưng rút gọn, không bịa thêm.
- Không tạo ra 2 nhãn đồng nghĩa cho cùng 1 tổn thương.
- Ưu tiên tính nhất quán, ngắn gọn, không trùng nghĩa.

Cách áp dụng:
1. Với trường "Hình dạng của khối u, tổn thương, bất thường":
   - Ưu tiên map về 1 trong các nhãn chuẩn của dict hinh_dang_ton_thuong.
   - Ví dụ:
     - "Hình ảnh nhiều hạch", "Hạch trung thất", "Hình ảnh hạch nhỏ" -> "hạch"
     - "Hình ảnh nốt mờ bờ tua gai", "Nốt mờ bờ đa cung" -> "nốt mờ"
     - "Hình ảnh nốt mờ kính", "Tổn thương dạng kính mờ" -> "kính mờ"
     - "Hình ảnh khối mờ bờ tua gai", "Khối mờ có bờ không đều" -> "khối mờ"
     - "Hình ảnh dày màng phổi phải" -> "dày màng phổi"
     - "Hình ảnh đám đông đặc" -> "đông đặc"
   - Nếu mô tả chứa nhiều đặc điểm, chọn nhãn chính ngắn gọn nhất, tránh lặp nghĩa.
   - Chỉ khi không map rõ mới giữ mô tả gốc rút gọn.

2. Với trường "Vị trí của khối u, tổn thương, bất thường":
   - Có thể chuẩn hóa về nhóm vị trí chính theo dict vi_tri_ton_thuong để diễn đạt gọn.
   - Tuy nhiên OUTPUT vẫn nên giữ vị trí đủ cụ thể để hữu ích lâm sàng.
   - Ví dụ:
     - "trước và dưới carina" -> có thể hiểu nhóm "trung thất", nhưng nếu cụ thể hơn thì giữ "trước và dưới carina".
     - "đỉnh phổi hai bên" -> giữ nguyên cụ thể này, không cần chỉ viết "phổi".
   - Tóm lại: ưu tiên cụ thể, chỉ dùng nhóm vị trí khi mô tả quá rời rạc hoặc cần rút gọn.

3. Với trường "Xâm lấn":
   - Chuẩn hóa theo xam_lan_dict nếu khớp rõ.
   - Ví dụ:
     - "Không có" -> "Không xâm lấn"
     - "Không rõ" -> "Không rõ"
     - "Xâm lấn vào thành ngực" -> "Thành ngực"
     - "Nghi ngờ xâm lấn vào quai động mạch chủ" -> "Quai động mạch chủ"
   - Nếu có nhiều vị trí xâm lấn, có thể ghi ngắn gọn theo cụm chính, không lặp ý.

4. Với trường "Mức độ FDG" -> "Tăng chuyển hoá FDG":
   - Chuẩn hóa theo tang_chuyen_hoa.
   - Ví dụ:
     - "Tăng nhẹ", "Tăng ít", "Cao", "Không đều" -> "Có tăng"
     - "Không tăng", "Không có", "Không rõ" -> "Không tăng"
   - Nếu report nói rõ tăng chuyển hóa FDG thì điền "Có tăng".
   - Nếu report nói không tăng hoặc không thấy tăng chuyển hóa thì điền "Không tăng".
   - Nếu hoàn toàn không có thông tin thì điền "Không có".

5. Không được bịa stage/giai đoạn chuyển hóa.
   - Chỉ ghi khi report nêu rõ kiểu như: "u nguyên phát", "di căn hạch", "di căn xa".
   - Nếu không có thì ghi "Không có".

Các few-shot mapping samples:

hinh_dang_ton_thuong = {json.dumps(hinh_dang_ton_thuong, ensure_ascii=False)}
vi_tri_ton_thuong = {json.dumps(vi_tri_ton_thuong, ensure_ascii=False)}
xam_lan_dict = {json.dumps(xam_lan_dict, ensure_ascii=False)}
tang_chuyen_hoa = {json.dumps(tang_chuyen_hoa, ensure_ascii=False)}
"""

def clean_model_output(text: str) -> str:
    text = text.strip()

    if text.startswith("```json"):
        text = text[len("```json"):].strip()
    elif text.startswith("```"):
        text = text[len("```"):].strip()

    if text.endswith("```"):
        text = text[:-3].strip()

    return text

def extract_value(prompt):
    mapping_prompt = build_mapping_prompt()

    system_prompt = f"""
Hãy trả lời những thông tin chính xác và đầy đủ, chi tiết từ report nhưng không được tự nghĩ ra câu trả lời.
Chỉ trả về một list chứa những json object như yêu cầu, không được phép có bất kể kí tự gì không liên quan.

Giả sử bạn là một AI chuyên trích xuất thông tin từ những report y tế. Hãy làm theo các bước sau đây:
1. Tìm và đọc những đoạn thông tin liên quan đến những câu hỏi:
    - Có khối u, hạch, tổn thương hay bất thường (kén khí, nốt mờ nhỏ, ...) ở phổi hoặc di căn đến phổi không?
    - Kích thước của tổn thương, khối u, hạch, bất thường?
    - Hình dạng của tổn thương, khối u, hạch, bất thường?
    - Mức độ FDG?
    - SUVmax?
    - Tổn thương (khối u), bất thường có tăng chuyển hóa FDG hay không? (Có tăng, không tăng, tăng cao hoặc tăng ít, nếu không có thông tin thì điền là Không có)
    - Vị trí của tổn thương (khối u), bất thường?
    - Có xâm lấn hoặc dính vào hay không? Xâm lấn đi đâu? (xung quanh, thành ngực, mạch máu, ...)?
    - Giai đoạn của tổn thương (khối u), bất thường?
        + U nguyên phát
        + Di căn hạch
        + Di căn xa

2. Từ những đoạn thông tin tìm thấy, trích xuất ra những thông tin quan trọng (Thông tin nào không có thì hãy ghi là 'Không có').

3. Chuẩn hóa các mô tả thành clinical classes ngắn gọn, tránh trùng nghĩa, theo guideline dưới đây.
Lưu ý:
- Đây chỉ là few-shot samples, không phải luật tuyệt đối.
- Chỉ map khi thực sự gần nghĩa hoặc tương đương rõ ràng.
- Không chắc thì giữ mô tả gốc nhưng rút gọn.
- Không bịa thêm thông tin.
- Ưu tiên nhãn ngắn gọn, nhất quán, không trùng nghĩa.

{mapping_prompt}

4. Hãy trả ra một list, mỗi phần tử là 1 json object theo format sau:
[
    {{
        "Kích thước khối u, tổn thương, bất thường": ...,
        "Hình dạng của khối u, tổn thương, bất thường": ...,
        "Vị trí của khối u, tổn thương, bất thường": ...,
        "Mức độ FDG": {{
            "SUVmax": ...,
            "Tăng chuyển hoá FDG": ...
        }},
        "Xâm lấn": ...,
        "Giai đoạn chuyển hoá": ...
    }}
]

Ví dụ 1:
Input:
Tổn thương:
- Hình ảnh khối mờ bờ tua gai ở hạ phân thùy I thùy trên phổi phải kích thước 74 x 56 mm, tăng chuyển hóa FDG (SUVmax: 14,9).

Output:
[
    {{
        "Kích thước khối u, tổn thương, bất thường": "74 x 56 mm",
        "Hình dạng của khối u, tổn thương, bất thường": "khối mờ",
        "Vị trí của khối u, tổn thương, bất thường": "hạ phân thùy I thùy trên phổi phải",
        "Mức độ FDG": {{
            "SUVmax": "14.9",
            "Tăng chuyển hoá FDG": "Có tăng"
        }},
        "Xâm lấn": "Không có",
        "Giai đoạn chuyển hoá": "Không có"
    }}
]

Ví dụ 2:
Input:
Các tổn thương:
Gan:
- Tại phân thùy IV có hình ảnh nốt giảm tỷ trọng đường kính 10mm, không tăng chuyển hóa FDG, theo dõi nang gan.
Phổi:
- Có dãn phế nang 2 bên đỉnh phổi kèm vôi hóa dạng nốt nhỏ rải rác. SUVmax: 2.5
- Có hạch trước khí quản đoạn cao, đoạn thấp, kích thước 12 x 10 mm (SUVmax: 3.3).

Output:
[
    {{
        "Kích thước khối u, tổn thương, bất thường": "Không có",
        "Hình dạng của khối u, tổn thương, bất thường": "nốt vôi hoá",
        "Vị trí của khối u, tổn thương, bất thường": "đỉnh phổi hai bên",
        "Mức độ FDG": {{
            "SUVmax": "2.5",
            "Tăng chuyển hoá FDG": "Không có"
        }},
        "Xâm lấn": "Không có",
        "Giai đoạn chuyển hoá": "Không có"
    }},
    {{
        "Kích thước khối u, tổn thương, bất thường": "12 x 10 mm",
        "Hình dạng của khối u, tổn thương, bất thường": "hạch",
        "Vị trí của khối u, tổn thương, bất thường": "trước khí quản đoạn cao và đoạn thấp",
        "Mức độ FDG": {{
            "SUVmax": "3.3",
            "Tăng chuyển hoá FDG": "Không có"
        }},
        "Xâm lấn": "Không có",
        "Giai đoạn chuyển hoá": "Không có"
    }}
]
"""

    PROMPT_MESSAGES = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt}
    ]

    completion = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=PROMPT_MESSAGES,
        max_tokens=2048,
        temperature=0,
    )
    response_text = completion["choices"][0]["message"]["content"]
    return response_text


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--input_file", type=str, default="adaptive_cosmos_Lmed_O_P_ver2.jsonl")
    parser.add_argument("--mapping_file", type=str, default="mapping_dict.json")
    parser.add_argument("--output_folder", type=str, default="adaptive_cosmos_Lmed_O_P_ver2_extracted")
    args = parser.parse_args()

    os.makedirs(args.output_folder, exist_ok=True)

    with open(args.mapping_file, "r", encoding="utf-8") as f:
        mapping = json.load(f)

    valid_ids = set(mapping.keys())

    total_lines = 0
    total_in_mapping = 0
    total_processed = 0
    total_skipped = 0

    with open(args.input_file, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            total_lines += 1

            try:
                item = json.loads(line)
            except Exception as e:
                print(f"[ERROR] Dòng {total_lines} không parse được json: {e}")
                total_skipped += 1
                continue

            question_id = item.get("question_id")
            text = item.get("text")

            if question_id not in valid_ids:
                continue

            total_in_mapping += 1

            if not text:
                print(f"[SKIP] {question_id}: không có field 'text'")
                total_skipped += 1
                continue

            try:
                response = extract_value(text)
                response = clean_model_output(response)
                response_json = json.loads(response)

                with open(f"{args.output_folder}/{question_id}.json", "w", encoding="utf-8") as out_f:
                    json.dump(response_json, out_f, ensure_ascii=False, indent=4)

                total_processed += 1
                print(f"[OK] {question_id}")

            except Exception as e:
                print(f"[ERROR] {question_id}: {e}")
                total_skipped += 1

    print("\n===== SUMMARY =====")
    print(f"Total lines in jsonl      : {total_lines}")
    print(f"Total ids in mapping      : {total_in_mapping}")
    print(f"Total processed           : {total_processed}")
    print(f"Total skipped / errored   : {total_skipped}")