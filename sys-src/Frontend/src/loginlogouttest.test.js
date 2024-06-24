import {describe, test, expect, beforeEach, vi } from 'vitest';
import {render, screen, fireEvent, getByAltText, getByText} from'@testing-library/svelte'
import Login from './Login.svelte'
import Logout from './Logout.svelte'


describe('Login, Logout-Tests',()=>{

    let component;
    const original = window.location 
beforeEach(() => {
  window.location = original 
})

 test('should render elements Login',async ()=>{
    component = render(Login,{error:''});
    expect(component.getByTestId('LoginHeader')).toBeInTheDocument();
    expect(component.getByPlaceholderText('Username')).toBeInTheDocument();
    expect(component.getByPlaceholderText('******************')).toBeInTheDocument();
    });

    test('should render elements Lougout',async ()=>{
        component = render(Logout);
      //  expect(component.getByText('Login')).toBeInTheDocument();
        expect(component.getByText('Sign Up')).toBeInTheDocument();
        expect(component.getByText('Logged out')).toBeInTheDocument();
        
    });

    test('Display error message', async()=>{
        component = render(Login, {
            error:'Invalid credentials',
        });
        expect(component.getByText('Invalid credentials')).toBeInTheDocument();
    });

    test('Interactions',async()=>{
        const link = '/signup';
        component = render(Login, {link, error:''});
        const usernameInput = component.getByPlaceholderText('Username');
        const passwordInput = component.getByPlaceholderText('******************');
        const loginButton = component.getByText('Login');
        const signupLink = component.getByTestId('signup-link');

        await fireEvent.input(usernameInput, { target: { value: 'testuser' } });
        await fireEvent.input(passwordInput, { target: { value: 'testpassword' } });
        await fireEvent.click(loginButton);

        
        //delete window.location;
        window.location = {href:''};
        await fireEvent.click(signupLink);
        window.location.reload;
        expect(window.location.href).toBe('/signup');
        

    });


});