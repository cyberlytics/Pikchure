import {render, screen} from '@testing-library/svelte'
import userEvent from '@testing-library/user-event'
import {expect, test} from 'vitest'

import Drawing from './Drawing.svelte';

test('should render canvas and toolbar buttons', () => {
  render(Drawing);

  // Check if toolbar buttons are rendered
  expect(screen.getByText('Pen')).toBeInTheDocument();
  expect(screen.getByText('Eraser')).toBeInTheDocument();
  expect(screen.getByText('Save')).toBeInTheDocument();
  expect(screen.getByText('Send')).toBeInTheDocument();
  expect(screen.getByText('Undo')).toBeInTheDocument();

  // Check if canvas is rendered
  expect(screen.getByTestId('canvas')).toBeInTheDocument();
});