import {describe, test, expect, beforeEach } from 'vitest';
import {render, screen, fireEvent} from'@testing-library/svelte'
import App from './App.svelte'

describe('UI-Test',()=>{

    let component;

    beforeEach(() => {
        component = render(App);
    });

    test('random button should update Seed',async ()=>{
        const randombutton = component.getByText('Random');
        const seedInput = component.getByText('Seed:');

        await fireEvent.click(randombutton);
        expect(Number(seedInput.value)).toBeGreaterThan(0);
        expect(Number(seedInput.value)).toBeLessThanOrEqual(1000);
        

    });

    test('sketch guidance should be updated based on the slider', async ()=>{
        const guidanceslider = component.getByText('Sketch guidance:');
        const guidancelabel = component.getByText('0.5');

        await fireEvent.change(guidanceslider, {target:{value:'0.99'}});
        expect(guidancelabel).toHaveTextContent('0.99');

    });


    test('should render ui-elements => buttons, input fields, etc...', ()=>{
        render(App);
    
        expect(component.getByText('Run')).toBeInTheDocument();
        expect(component.getByText('Instructions:')).toBeInTheDocument();
        expect(component.getByLabelText('Prompt:')).toBeInTheDocument();
        expect(component.getByText('Seed:')).toBeInTheDocument();
        expect(component.getByText('Random')).toBeInTheDocument();
        expect(component.getByText('Sketch guidance:')).toBeInTheDocument();
        expect(component.getByText('0.5')).toBeInTheDocument();
        expect(component.getByText('Style:')).toBeInTheDocument();
        expect(component.getByText('Instructions:')).toBeInTheDocument();
        expect(component.getByText('Prompt Style Template:')).toBeInTheDocument();
    });
});



