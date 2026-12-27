import React from "react";

export const LabGuideView: React.FC = () => (
  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
    <div className="bg-white rounded-2xl shadow-sm border border-slate-200 p-4 space-y-3 text-xs sm:text-sm text-slate-700">
      <h4 className="text-sm sm:text-base font-bold text-sky-700 border-b border-slate-200 pb-2">
        1. Dụng cụ & Tiến hành thí nghiệm (Hình 10.3 – 10.4)
      </h4>
      <ul className="space-y-1.5 list-disc pl-5">
        <li><strong>Dao động kí điện tử và dây đo (1):</strong> Hiển thị đồ thị tín hiệu điện theo thời gian.</li>
        <li><strong>Micro (2):</strong> Thu sóng âm và chuyển thành dao động điện cùng tần số.</li>
        <li><strong>Bộ khuếch đại tín hiệu (3):</strong> Khuếch đại biên độ tín hiệu trước khi đưa vào cổng CH1.</li>
        <li><strong>Âm thoa và búa cao su (4):</strong> Nguồn phát sóng âm chuẩn khi gõ.</li>
      </ul>
      <div className="bg-rose-50 border border-rose-200 rounded-xl p-3 text-rose-950 space-y-1">
        <div className="font-bold text-rose-700">❗ Lưu ý cài đặt dao động kí:</div>
        <ul className="list-disc pl-5 space-y-1 text-xs">
          <li>Đặt Micro cách âm thoa <strong>20 cm</strong>.</li>
          <li>Đặt <strong>TRIGGER MODE</strong> ở chế độ <strong>AUTO</strong>.</li>
          <li>Chỉnh <strong>VOLTS/DIV</strong> và <strong>SEC/DIV</strong> cho tới khi thấy sóng rõ trên màn hình.</li>
          <li>Nhấn nút <strong>STOP</strong> khi sóng ổn định để đọc chính xác số ô 1 chu kì.</li>
        </ul>
      </div>
    </div>

    <div className="bg-white rounded-2xl shadow-sm border border-slate-200 p-4 space-y-3 text-xs sm:text-sm text-slate-700">
      <h4 className="text-sm sm:text-base font-bold text-indigo-700 border-b border-slate-200 pb-2">
        💡 Giải đáp câu hỏi Báo cáo Thực hành (Trang 41 – 43)
      </h4>
      <div className="p-3 rounded-xl bg-slate-50 border border-slate-200">
        <div className="font-bold text-slate-900">Câu 1 (Hình 10.2 trang 41):</div>
        <p className="text-xs text-slate-600 mt-1">
          1 chu kì chiếm N ô ngang. Với N = 4 ô ở thang 1 ms/ô thì T = 4 ms ⇒ f = 250 Hz; với thang 500 µs/ô (âm thoa 440 Hz), N ≈ 4,55 ô ⇒ T ≈ 2,27 ms ⇒ f ≈ 440 Hz.
        </p>
      </div>
      <div className="p-3 rounded-xl bg-slate-50 border border-slate-200">
        <div className="font-bold text-slate-900">Câu 2: Tại sao tần số tín hiệu điện bằng tần số âm thoa?</div>
        <p className="text-xs text-slate-600 mt-1">
          Sóng âm làm màng micro dao động cưỡng bức đúng bằng tần số âm thoa f₀, rồi biến đổi thành dòng điện xoay chiều cùng tần số đưa vào dao động kí.
        </p>
      </div>
      <div className="p-3 rounded-xl bg-slate-50 border border-slate-200">
        <div className="font-bold text-slate-900">Câu 3: Giảm ảnh hưởng của tiếng ồn môi trường?</div>
        <p className="text-xs text-slate-600 mt-1">
          Thực hiện trong phòng kín yên tĩnh, hướng micro thẳng vào nhánh âm thoa cách 20 cm và nhấn STOP ngay khi đồ thị sin ổn định.
        </p>
      </div>
    </div>
  </div>
);
