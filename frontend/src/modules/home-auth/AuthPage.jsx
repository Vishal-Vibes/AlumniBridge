import {useState} from 'react';
import {Link,useNavigate,useParams} from 'react-router-dom';
import {GraduationCap,ArrowRight} from 'lucide-react';
import api from '../../lib/api';

export default function AuthPage({mode}) {
  const isRegister=mode==='register';
  const [form,setForm]=useState({full_name:'',email:'',password:'',role:'student'});
  const [error,setError]=useState('');
  const [busy,setBusy]=useState(false);
  const navigate=useNavigate();
  const change=e=>setForm({...form,[e.target.name]:e.target.value});
  async function submit(e){
    e.preventDefault(); setError(''); setBusy(true);
    try {
      const {data}=await api.post(isRegister?'/auth/register':'/auth/login',isRegister?form:{email:form.email,password:form.password});
      localStorage.setItem('alumnibridge_access_token',data.access_token);
      localStorage.setItem('alumnibridge_user',JSON.stringify(data.user));
      const paths={student:'/student',alumni:'/alumni',admin:'/admin'};
      navigate(paths[data.user.role]||'/');
    } catch(err) { setError(err.response?.data?.error?.message||'Unable to connect. Check that the backend is running.'); }
    finally { setBusy(false); }
  }
  return <main className="placeholder-page"><Link to="/" className="brand"><span className="brand-mark"><GraduationCap size={20}/></span>AlumniBridge</Link><section className="auth-layout"><div className="auth-intro"><span className="eyebrow">YOUR COMMUNITY AWAITS</span><h1>{isRegister?'Build connections that move you forward.':'Welcome back to your community.'}</h1><p>Connect with experience, discover guidance and grow through mentorship.</p></div><form className="auth-card" onSubmit={submit}><span className="eyebrow">{isRegister?'CREATE YOUR ACCOUNT':'MEMBER ACCESS'}</span><h2>{isRegister?'Join AlumniBridge':'Sign in'}</h2>{isRegister&&<label>Full name<input name="full_name" value={form.full_name} onChange={change} autoComplete="name" required/></label>}<label>Email address<input type="email" name="email" value={form.email} onChange={change} autoComplete="email" required/></label><label>Password<input type="password" name="password" value={form.password} onChange={change} minLength="8" autoComplete={isRegister?'new-password':'current-password'} required/></label>{isRegister&&<label>I am a<select name="role" value={form.role} onChange={change}><option value="student">Student</option><option value="alumni">Alumni mentor</option></select></label>}{error&&<p className="form-error" role="alert">{error}</p>}<button className="button button-primary auth-submit" disabled={busy}>{busy?'Please wait…':isRegister?'Create account':'Sign in'} <ArrowRight size={16}/></button><p className="auth-switch">{isRegister?'Already registered?':'New to AlumniBridge?'} <Link to={isRegister?'/login':'/register'}>{isRegister?'Sign in':'Create an account'}</Link></p></form></section></main>;
}