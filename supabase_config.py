from supabase import create_client

SUPABASE_URL = "https://kyfinbtcmqokavwaxdqq.supabase.co"
SUPABASE_KEY = " eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imt5ZmluYnRjbXFva2F2d2F4ZHFxIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODAyNDQ2MTYsImV4cCI6MjA5NTgyMDYxNn0.skmv6gyhvdPNbWNK-etk7HMgPBUqjQSzJPw06BK8Znw"

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)