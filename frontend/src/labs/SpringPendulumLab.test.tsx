import { afterEach, describe, expect, it, vi } from "vitest";
import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { SpringPendulumLab } from "./SpringPendulumLab";

vi.mock("./Physics3DViewport", () => ({
  Physics3DViewport: ({params}: {params: { springClock: {current:number} }}) =>
    <div data-testid="scene-clock">{params.springClock.current}</div>,
}));

function setup() {
  const report = vi.fn();
  let frame: FrameRequestCallback = () => {};
  vi.stubGlobal("requestAnimationFrame", (callback: FrameRequestCallback) => { frame = callback; return 1; });
  vi.spyOn(HTMLCanvasElement.prototype, "getContext").mockReturnValue(null);
  render(<SpringPendulumLab initialConfig={{apparatus:"horizontal",k:50,m:.4,amplitude:.1}}
    externalParams={null} syncSeq={0} onParamsChange={report}/>);
  return { report, tick: () => frame(performance.now()) };
}
const click = (name:string) => fireEvent.click(screen.getByRole("button", {name}));
afterEach(() => { cleanup(); vi.restoreAllMocks(); vi.unstubAllGlobals(); });

describe("Spring lab", () => {
  it("keeps a paused reading and time across views, steps and resets", () => {
    const {tick} = setup();
    click("Tạm dừng");
    click("Về thời điểm ban đầu");
    tick();
    expect(screen.getByText("10,0")).toBeInTheDocument();
    click("Tiến 0,01 giây");
    tick();
    expect(screen.getByText("0,01")).toBeInTheDocument();
    click("Mô hình 3D");
    expect(screen.getByTestId("scene-clock")).toHaveTextContent("0.01");
    click("Về thời điểm ban đầu");
    tick();
    expect(screen.getByTestId("scene-clock")).toHaveTextContent(/^0$/);
    click("Đồ thị theo thời gian");
    expect(screen.getByRole("button",{name:"Chạy tiếp"})).toBeInTheDocument();
  });
  it("reports parameters and restores the original layout on escape", () => {
    const {report} = setup();
    fireEvent.change(screen.getByRole("slider",{name:"Biên độ"}),{target:{value:"18"}});
    fireEvent.change(screen.getByLabelText("Chọn mô hình"),{target:{value:"vertical"}});
    fireEvent.click(screen.getByLabelText("Ma sát"));
    click("½×");
    expect(report).toHaveBeenLastCalledWith(expect.objectContaining({amplitude:.18,apparatus:"vertical",speed:.5,damping:true}));
    click("Toàn màn hình");
    expect(document.body.style.overflow).toBe("hidden");
    fireEvent.keyDown(document,{key:"Escape"});
    expect(document.body.style.overflow).toBe("");
    expect(screen.getByRole("slider",{name:"Biên độ"})).toHaveValue("18");
  });
});
