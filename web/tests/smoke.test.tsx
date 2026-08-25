import { render, screen } from "@testing-library/react";
import App from "../src/App";

it("renders the title", () => {
  render(<App />);
  expect(screen.getByText("VGIAnalyzer")).toBeInTheDocument();
});
