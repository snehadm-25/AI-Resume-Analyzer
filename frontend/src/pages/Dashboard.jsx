import React, { useContext, useState, useEffect, useCallback } from 'react'
import { AuthContext } from '../context/AuthContext'
import { uploadResume, analyzeResume, getHistory } from '../services/resumeService'
import { useToast } from '../context/ToastContext'

export default function Dashboard(){
  const { token } = useContext(AuthContext)
  const { addToast } = useToast()
  
  const [file, setFile] = useState(null)
  const [resumeId, setResumeId] = useState('')
  const [parsed, setParsed] = useState(null)
  const [analysis, setAnalysis] = useState(null)
  const [jobDescription, setJobDescription] = useState('')
  
  const [loading, setLoading] = useState(false)
  const [history, setHistory] = useState([])
  const [isDragging, setIsDragging] = useState(false)

  const fetchHistory = useCallback(async () => {
    try {
      const resp = await getHistory(token)
      setHistory(resp.data.history || [])
    } catch (err) {
      console.error('Failed to fetch history')
    }
  }, [token])

  useEffect(() => {
    fetchHistory()
  }, [fetchHistory])

  const handleDrag = (e) => {
    e.preventDefault()
    e.stopPropagation()
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setIsDragging(true)
    } else if (e.type === 'dragleave') {
      setIsDragging(false)
    }
  }

  const handleDrop = (e) => {
    e.preventDefault()
    e.stopPropagation()
    setIsDragging(false)
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      setFile(e.dataTransfer.files[0])
      resetState()
    }
  }

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0])
      resetState()
    }
  }

  const resetState = () => {
    setParsed(null)
    setAnalysis(null)
    setResumeId('')
  }

  const handleUpload = async (e) => {
    if (e) e.preventDefault()
    if (!file) {
      addToast('Please select a resume file.', 'error')
      return
    }
    setLoading(true)
    try {
      const formData = new FormData()
      formData.append('file', file)
      const response = await uploadResume(formData, token)
      setParsed(response.data.parsed)
      setResumeId(response.data.resume_id)
      addToast('Resume parsed successfully!', 'success')
      fetchHistory()
    } catch (err) {
      addToast(err.response?.data?.error || 'Upload failed', 'error')
    } finally {
      setLoading(false)
    }
  }

  const handleAnalyze = async () => {
    if (!resumeId) {
      addToast('Upload a resume first.', 'error')
      return
    }
    setLoading(true)
    try {
      const payload = { resume_id: resumeId, job_description: jobDescription }
      const response = await analyzeResume(payload, token)
      setAnalysis(response.data.analysis)
      addToast('AI Analysis complete!', 'success')
    } catch (err) {
      addToast(err.response?.data?.error || 'Analysis failed', 'error')
    } finally {
      setLoading(false)
    }
  }

  const selectHistoryItem = (id) => {
    // Basic implementation: reset current view and wait for a re-analyze click
    setResumeId(id)
    setParsed(null)
    setAnalysis(null)
    setFile(null)
    addToast('Selected past resume. Add a Job Description and run analysis.', 'info')
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 flex flex-col md:flex-row gap-8">
      {/* Sidebar History */}
      <div className="w-full md:w-64 flex-shrink-0 space-y-4">
        <h3 className="text-lg font-bold text-slate-800">Your Resumes</h3>
        {history.length === 0 ? (
          <p className="text-sm text-slate-500">No resumes uploaded yet.</p>
        ) : (
          <div className="space-y-2">
            {history.map((h) => (
              <div 
                key={h.resume_id} 
                onClick={() => selectHistoryItem(h.resume_id)}
                className={`p-3 rounded-lg border cursor-pointer transition ${resumeId === h.resume_id ? 'border-blue-500 bg-blue-50' : 'border-slate-200 bg-white hover:border-blue-300'}`}
              >
                <div className="text-sm font-medium text-slate-700 truncate" title={h.file_name}>{h.file_name}</div>
                <div className="text-xs text-slate-500 mt-1">{new Date(h.created_at).toLocaleDateString()}</div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Main Content */}
      <div className="flex-1 space-y-8">
        
        {/* Upload Section */}
        <section className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
          <h2 className="text-xl font-bold text-slate-800 mb-4">Upload New Resume</h2>
          <div 
            onDragEnter={handleDrag}
            onDragLeave={handleDrag}
            onDragOver={handleDrag}
            onDrop={handleDrop}
            className={`border-2 border-dashed rounded-xl p-8 text-center transition ${isDragging ? 'border-blue-500 bg-blue-50' : 'border-slate-300 bg-slate-50 hover:bg-slate-100'}`}
          >
            <input type="file" accept=".pdf,.docx" onChange={handleFileChange} className="hidden" id="file-upload" />
            <label htmlFor="file-upload" className="cursor-pointer flex flex-col items-center">
              <span className="text-4xl mb-3">📄</span>
              <span className="text-slate-700 font-medium">{file ? file.name : 'Drag & drop a file or click to browse'}</span>
              <span className="text-slate-500 text-sm mt-1">Supports PDF, DOCX</span>
            </label>
          </div>
          {file && (
            <div className="mt-4 flex justify-end">
              <button onClick={handleUpload} disabled={loading} className="px-6 py-2 bg-blue-600 hover:bg-blue-700 text-white font-medium rounded-lg transition disabled:opacity-50 shadow-sm">
                {loading ? 'Uploading...' : 'Process Resume'}
              </button>
            </div>
          )}
        </section>

        {/* Parsed & Job Description Section */}
        {resumeId && (
          <section className="bg-white p-6 rounded-xl shadow-sm border border-slate-200 animate-fade-in-up">
            <h2 className="text-xl font-bold text-slate-800 mb-4">Target Job Description</h2>
            <p className="text-sm text-slate-600 mb-3">Paste the job description you are applying for to get tailored feedback and missing skills.</p>
            <textarea 
              value={jobDescription}
              onChange={(e) => setJobDescription(e.target.value)}
              placeholder="Paste job description here (optional but recommended)..."
              className="w-full h-32 p-3 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none text-sm"
            />
            
            <div className="mt-6 pt-6 border-t border-slate-100 flex justify-between items-center">
              {parsed && (
                <div className="text-sm text-slate-600">
                  Found <strong className="text-slate-800">{parsed.skills?.length || 0} skills</strong> in this resume.
                </div>
              )}
              <button onClick={handleAnalyze} disabled={loading} className="px-6 py-2.5 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white font-bold rounded-lg transition disabled:opacity-50 shadow-md">
                {loading ? 'Generating AI Analysis...' : '✨ Run AI Analysis'}
              </button>
            </div>
          </section>
        )}

        {/* Analysis Results */}
        {analysis && typeof analysis === 'object' && (
          <section className="space-y-6 animate-fade-in-up">
            <h2 className="text-2xl font-extrabold text-slate-800">AI Analysis Results</h2>
            
            {/* Score Cards */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <ScoreCard title="Resume Score" score={analysis.resume_score} color="blue" />
              <ScoreCard title="ATS Match Score" score={analysis.ats_score} color="green" />
            </div>

            {/* Main Feedback Grid */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
              
              {/* Left Column: Summary & Skills */}
              <div className="lg:col-span-1 space-y-6">
                <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
                  <h3 className="font-bold text-slate-800 mb-2 flex items-center gap-2"><span>📝</span> Summary</h3>
                  <p className="text-sm text-slate-600 leading-relaxed">{analysis.summary_review}</p>
                </div>
                
                <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200 border-l-4 border-l-red-500">
                  <h3 className="font-bold text-slate-800 mb-3 flex items-center gap-2"><span>⚠️</span> Missing Skills</h3>
                  <div className="flex flex-wrap gap-2">
                    {analysis.missing_skills?.map((s, i) => (
                      <span key={i} className="px-2.5 py-1 bg-red-50 text-red-700 text-xs font-semibold rounded-md border border-red-100">{s}</span>
                    ))}
                    {(!analysis.missing_skills || analysis.missing_skills.length === 0) && (
                      <span className="text-sm text-slate-500">No missing skills detected!</span>
                    )}
                  </div>
                </div>
              </div>

              {/* Right Column: Strengths & Suggestions */}
              <div className="lg:col-span-2 space-y-6">
                <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200 border-l-4 border-l-green-500">
                  <h3 className="font-bold text-slate-800 mb-3 flex items-center gap-2"><span>💪</span> Key Strengths</h3>
                  <ul className="space-y-2">
                    {analysis.strengths?.map((s, i) => (
                      <li key={i} className="flex gap-2 text-sm text-slate-700">
                        <span className="text-green-500">✓</span> {s}
                      </li>
                    ))}
                  </ul>
                </div>

                <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200 border-l-4 border-l-blue-500">
                  <h3 className="font-bold text-slate-800 mb-3 flex items-center gap-2"><span>💡</span> Actionable Suggestions</h3>
                  <ul className="space-y-3">
                    {analysis.suggestions?.map((s, i) => (
                      <li key={i} className="flex gap-3 p-3 bg-slate-50 rounded-lg text-sm text-slate-700 border border-slate-100">
                        <span className="text-blue-500 font-bold">{i+1}.</span> {s}
                      </li>
                    ))}
                  </ul>
                </div>
              </div>

            </div>
          </section>
        )}
      </div>
    </div>
  )
}

function ScoreCard({ title, score, color }) {
  const colorMap = {
    blue: 'text-blue-600 bg-blue-50 border-blue-200',
    green: 'text-green-600 bg-green-50 border-green-200',
  }
  return (
    <div className={`p-6 rounded-xl border flex items-center justify-between ${colorMap[color]}`}>
      <div>
        <h4 className="text-sm font-bold text-slate-600 uppercase tracking-wider">{title}</h4>
        <div className="text-4xl font-black mt-2">{score || 0}<span className="text-xl text-slate-400 font-normal">/100</span></div>
      </div>
      {/* Simple pure CSS ring */}
      <div className="relative w-20 h-20 flex items-center justify-center rounded-full border-4 border-white shadow-inner" style={{
        background: `conic-gradient(currentColor ${score}%, transparent 0)`
      }}>
        <div className="absolute inset-2 bg-white rounded-full"></div>
      </div>
    </div>
  )
}
