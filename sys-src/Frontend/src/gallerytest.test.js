import {describe, test, expect} from 'vitest';
import { render, screen, waitFor } from '@testing-library/svelte';
import Gallery from './Gallery.svelte';
import { http } from 'msw';
import { setupServer } from 'msw/node';

// Mock server setup
const server = setupServer(
    http.post('/gallery', (req, res, ctx) => {
        return res(
            ctx.json([
                {
                    "inputImage": "iVBORw0KGgoAAAANSUhEUgAA...",
                    "outputImage": "b'iVBORw0KGgoAAAANSUhEUgAA...'",
                    "prompt": "A beautiful scenery",
                    "style": "Watercolor",
                    "promptStyleTemplate": "Detailed scenery",
                    "gamma": "0.5",
                    "seed": "42"
                }
            ])
        );
    })
);


describe('Gallery Component', () => {
    test('displays gallery images and details correctly', async () => {
        server.listen();

        render(Gallery, { username: 'testUser' });

        await waitFor(() => expect(screen.getByAltText('User drawing')).toBeInTheDocument());
        await waitFor(() => expect(screen.getByAltText('Generated drawing')).toBeInTheDocument());


        expect(screen.getByText('Prompt:')).toBeInTheDocument();
        expect(screen.getByText('A beautiful scenery')).toBeInTheDocument();
        expect(screen.getByText('Style:')).toBeInTheDocument();
        expect(screen.getByText('Watercolor')).toBeInTheDocument();
        expect(screen.getByText('Prompt Style Template:')).toBeInTheDocument();
        expect(screen.getByText('Detailed scenery')).toBeInTheDocument();
        expect(screen.getByText('Sketch Guidance:')).toBeInTheDocument();
        expect(screen.getByText('0.5')).toBeInTheDocument();
        expect(screen.getByText('Seed:')).toBeInTheDocument();
        expect(screen.getByText('42')).toBeInTheDocument();

        server.close()
    });
});