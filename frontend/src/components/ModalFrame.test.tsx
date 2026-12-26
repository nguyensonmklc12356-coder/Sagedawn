import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import { ModalFrame } from "./ModalFrame";

describe("ModalFrame", () => {
  it("renders accessible dialog attributes and closes on Escape", () => {
    const onClose = vi.fn();
    render(
      <ModalFrame isOpen={true} onClose={onClose} ariaLabelledBy="dlg-title">
        <h2 id="dlg-title">Hộp thoại kiểm thử</h2>
        <button type="button">OK</button>
      </ModalFrame>
    );

    const dialog = screen.getByRole("dialog", { name: "Hộp thoại kiểm thử" });
    expect(dialog).toHaveAttribute("aria-modal", "true");

    fireEvent.keyDown(document, { key: "Escape" });
    expect(onClose).toHaveBeenCalledTimes(1);
  });

  it("only closes the topmost modal on Escape when nested sequentially", () => {
    const onCloseOuter = vi.fn();
    const onCloseInner = vi.fn();

    const { rerender } = render(
      <ModalFrame isOpen={true} onClose={onCloseOuter} ariaLabel="Outer">
        <ModalFrame isOpen={false} onClose={onCloseInner} ariaLabel="Inner">
          <button type="button">Inner action</button>
        </ModalFrame>
      </ModalFrame>
    );

    rerender(
      <ModalFrame isOpen={true} onClose={onCloseOuter} ariaLabel="Outer">
        <ModalFrame isOpen={true} onClose={onCloseInner} ariaLabel="Inner">
          <button type="button">Inner action</button>
        </ModalFrame>
      </ModalFrame>
    );

    fireEvent.keyDown(document, { key: "Escape" });
    expect(onCloseInner).toHaveBeenCalledTimes(1);
    expect(onCloseOuter).not.toHaveBeenCalled();
  });

  it("respects closeOnBackdrop setting and renders nothing when closed", () => {
    const onClose = vi.fn();
    const { rerender } = render(
      <ModalFrame
        isOpen={true}
        onClose={onClose}
        ariaLabel="Backdrop Test"
        backdropTestId="modal-backdrop"
        closeOnBackdrop={true}
      >
        <p>Inside</p>
      </ModalFrame>
    );

    fireEvent.click(screen.getByText("Inside"));
    expect(onClose).not.toHaveBeenCalled();

    fireEvent.click(screen.getByTestId("modal-backdrop"));
    expect(onClose).toHaveBeenCalledTimes(1);

    rerender(
      <ModalFrame
        isOpen={true}
        onClose={onClose}
        ariaLabel="Backdrop Test"
        backdropTestId="modal-backdrop"
        closeOnBackdrop={false}
      >
        <p>Inside</p>
      </ModalFrame>
    );
    fireEvent.click(screen.getByTestId("modal-backdrop"));
    expect(onClose).toHaveBeenCalledTimes(1);

    rerender(
      <ModalFrame isOpen={false} onClose={onClose} ariaLabel="Closed">
        <p>Hidden</p>
      </ModalFrame>
    );
    expect(screen.queryByRole("dialog")).toBeNull();
  });
});
