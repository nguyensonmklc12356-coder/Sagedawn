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

  it("only closes the innermost modal on Escape when nested modals mount simultaneously", () => {
    const onCloseOuter = vi.fn();
    const onCloseInner = vi.fn();

    render(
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

  it("does not reorder sibling modals when closeOnEscape or initialFocusRef changes", () => {
    const onCloseFirst = vi.fn();
    const onCloseSecond = vi.fn();
    const refA = { current: null };
    const refB = { current: null };

    const { rerender } = render(
      <>
        <ModalFrame
          isOpen={true}
          onClose={onCloseFirst}
          ariaLabel="First"
          closeOnEscape={false}
          initialFocusRef={refA}
        >
          <button type="button">First btn</button>
        </ModalFrame>
        <ModalFrame isOpen={true} onClose={onCloseSecond} ariaLabel="Second">
          <button type="button">Second btn</button>
        </ModalFrame>
      </>
    );

    rerender(
      <>
        <ModalFrame
          isOpen={true}
          onClose={onCloseFirst}
          ariaLabel="First"
          closeOnEscape={true}
          initialFocusRef={refB}
        >
          <button type="button">First btn</button>
        </ModalFrame>
        <ModalFrame isOpen={true} onClose={onCloseSecond} ariaLabel="Second">
          <button type="button">Second btn</button>
        </ModalFrame>
      </>
    );

    fireEvent.keyDown(document, { key: "Escape" });
    expect(onCloseSecond).toHaveBeenCalledTimes(1);
    expect(onCloseFirst).not.toHaveBeenCalled();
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
