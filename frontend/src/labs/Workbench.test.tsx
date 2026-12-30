import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { WaveInterferenceLab } from "./WaveInterferenceLab";
import { DcCircuitLab } from "./DcCircuitLab";
import { CubicFunctionLab } from "./CubicFunctionLab";
import { TitrationLab } from "./TitrationLab";
import { ElectricFieldLab } from "./ElectricFieldLab";
import { SoundFrequencyLab } from "./SoundFrequencyLab";
import { SoundSpeedLab } from "./SoundSpeedLab";
import { ProjectileLab } from "./ProjectileLab";
import { EmWaveLab } from "./EmWaveLab";

vi.mock("./Physics3DViewport", () => ({ Physics3DViewport: () => <div>3D viewport</div> }));

const props = { externalParams:null, syncSeq:0, initialConfig:{} };
const button = (name:string) => screen.getByRole("button",{name});
const click = (name:string) => fireEvent.click(button(name));
const model = (name:string) => fireEvent.change(screen.getByLabelText("Chọn mô hình"),{target:{value:name}});

beforeEach(() => {
  vi.spyOn(HTMLCanvasElement.prototype,"getContext").mockReturnValue(null);
  vi.stubGlobal("requestAnimationFrame", () => 1);
  vi.stubGlobal("cancelAnimationFrame", () => {});
});
afterEach(() => { cleanup(); vi.restoreAllMocks(); vi.unstubAllGlobals(); });

describe("Shared workbench", () => {
  it("preserves the experiment and mounting point when expanding, toggling notes or leaving fullscreen", () => {
    const report = vi.fn();
    const {container} = render(<CubicFunctionLab {...props} onParamsChange={report}/>);
    const canvas = container.querySelector("canvas");
    fireEvent.change(screen.getAllByRole("slider")[0],{target:{value:"1.5"}});
    expect(report).toHaveBeenLastCalledWith(expect.objectContaining({a:1.5}));
    expect(button("Ghi chú thí nghiệm")).toHaveAttribute("aria-expanded","false");
    click("Ghi chú thí nghiệm");
    click("Toàn màn hình");
    fireEvent.keyDown(document,{key:"Escape"});
    expect(container.querySelector("canvas")).toBe(canvas);
    expect(screen.getAllByRole("slider")[0]).toHaveValue("1.5");
    expect(button("Ghi chú thí nghiệm")).toHaveAttribute("aria-expanded","true");
  });
  it("restores adjusted coefficients when the experiment is reopened", () => {
    const report = vi.fn();
    const lab = render(<CubicFunctionLab {...props} onParamsChange={report}/>);
    fireEvent.change(screen.getAllByRole("slider")[1],{target:{value:"2"}});
    const snapshot = report.mock.calls[report.mock.calls.length - 1]?.[0];
    lab.unmount();
    render(<CubicFunctionLab {...props} externalParams={snapshot} syncSeq={1}/>);
    expect(screen.getAllByRole("slider")[1]).toHaveValue("2");
  });
  it("opens Young on its screen and keeps the chosen source across panels and dimensions", () => {
    const report=vi.fn();
    render(<WaveInterferenceLab {...props} initialConfig={{mode:"young"}} onParamsChange={report}/>);
    expect(button("Hệ vân")).toHaveAttribute("aria-pressed","true");
    click("Trường sóng");
    click("Trắng");
    expect(report).toHaveBeenLastCalledWith(expect.objectContaining({isWhiteLight:true}));
    click("Dao động tại M");
    click("3D");
    expect(screen.getByText("3D viewport")).toBeInTheDocument();
    click("2D");
    expect(button("Trắng")).toHaveAttribute("aria-pressed","true");
    click("Đỏ");
    click("Vân tối");
    expect(report).toHaveBeenLastCalledWith(expect.objectContaining({isWhiteLight:false, lightNm:650}));
    model("water");
    click("Bắt cực tiểu");
    expect(screen.getByText(/cực tiểu/i,{selector:"strong"})).toBeInTheDocument();
  });
  it("records circuit measurements only while the switch is closed", () => {
    render(<DcCircuitLab {...props}/>);
    model("practice26");
    click("Ghi (Pin cũ: 0)");
    click("Khóa K đóng");
    expect(button("Ghi (Pin cũ: 1)")).toBeDisabled();
    click("Khóa K mở");
    expect(button("Ghi (Pin cũ: 1)")).toBeEnabled();
  });
  it("shows the capacitor warning and lets users return to the field", () => {
    render(<ElectricFieldLab {...props}/>);
    model("capacitor");
    click("Thử quá áp");
    expect(screen.getByRole("alert")).toBeInTheDocument();
    model("charges");
    expect(screen.queryByRole("alert")).toBeNull();
  });
  it("keeps experiment-specific actions available", () => {
    const {unmount} = render(<TitrationLab {...props}/>);
    click("+5 mL");
    expect(screen.getByText("5.00 mL")).toBeInTheDocument();
    click("Đặt lại thể tích");
    expect(screen.getByText("0.00 mL")).toBeInTheDocument();
    unmount();
    render(<ProjectileLab {...props}/>);
    click("Ném lại");
    expect(screen.getByLabelText("Thiên thể")).toHaveValue("earth");
  });
  it("records tube length and keeps sound preferences across guide navigation", () => {
    const {unmount}=render(<SoundSpeedLab {...props}/>);
    expect(button("Bật loa")).toBeEnabled();
    click("Ghi l₁ (0/3)");
    expect(button("Ghi l₁ (1/3)")).toBeEnabled();
    unmount();
    render(<SoundFrequencyLab {...props}/>);
    click("Tắt âm");
    click("Hướng dẫn");
    click("Đo âm");
    expect(button("Lắp nhanh")).toBeEnabled();
    expect(button("Bật âm")).toBeEnabled();
  });
  it("exposes the spectrum and separate speed and probe controls", () => {
    render(<EmWaveLab {...props} initialConfig={{viewDim:"2d"}}/>);
    expect(screen.getByRole("group",{name:"Phổ điện từ"})).toBeInTheDocument();
    expect(screen.getAllByRole("slider")).toHaveLength(4);
    click("Tạm dừng");
    expect(button("Chạy sóng")).toBeEnabled();
  });
});
