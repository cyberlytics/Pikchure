import {describe, test, expect, beforeEach } from 'vitest';
import {render, screen, fireEvent, getByAltText, getByText} from'@testing-library/svelte'
import Login from './Login.svelte'
import Logout from './Logout.svelte'


describe('Login, Logout-Tests',()=>{

    let component;

    // beforeEach(() => {
        
    // });

 test('should render elements Login',async ()=>{
    component = render(Login);
    expect(component.getByTestId('Login to your account')).toBeInTheDocument();
    expect(component.getByPlaceholderText('Username')).toBeInTheDocument();
    expect(component.getByPlaceholderText('******************')).toBeInTheDocument();
    expect(component.getByText('Invalid credentials')).toBeInTheDocument();

    });

    test('should render elements Login',async ()=>{
        component = render(Logout);
        expect(component.getByText('Login')).toBeInTheDocument();
        expect(component.getByText('Sign Up')).toBeInTheDocument();
        expect(component.getByText('Logged out')).toBeInTheDocument();
        
    });

    test('Display error message', async()=>{
        component = render(Login, {
            error:'Invalid credentials',
        });
        expect(getByText('Invalid credentials')).toBeInTheDocument();
    });

    test('Interactions',async()=>{
        component = render(Login);
        const usernameInput = getByPlaceholderText('Username');
    const passwordInput = getByPlaceholderText('******************');
    const loginButton = getByText('Login');

    await fireEvent.input(usernameInput, { target: { value: 'testuser' } });
    await fireEvent.input(passwordInput, { target: { value: 'testpassword' } });
    await fireEvent.click(loginButton);
    });


});