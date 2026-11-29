"""Rehydrate and verify the archived Cycle 20 certificates, no generation."""
import json
from pathlib import Path
from src.prime_proofs import RecursiveCertificate
from src.prime_dual_certificates import DualCertificate,verify_dual_certificate

def recursive(row):
    if row is None:return None
    return RecursiveCertificate(row['n'],tuple((q,e,a,recursive(child)) for q,e,a,child in row['factors']))

def dual(row):
    return DualCertificate(row['n'],row['D'],tuple((q,e,a,recursive(child)) for q,e,a,child in row['minus']),tuple((q,e,x,y,recursive(child)) for q,e,x,y,child in row['plus']),row['max_checks'])

if __name__=='__main__':
    path=Path(__file__).resolve().parents[1]/'data/prime_dual_certificates_benchmark.json'
    data=json.loads(path.read_text());count=0
    for row in data['sample']+[data['prior_unresolved_60_digit']]:
        if row['certificate'] is None:continue
        cert=dual(row['certificate']);assert cert.n==int(row['n']) and verify_dual_certificate(cert)
        count+=1
    print(f'{count} archived dual certificates independently reverified.')
