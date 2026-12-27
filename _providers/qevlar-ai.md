---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.qevlar.com/
- group: company
  title: ''
  type: Blog
  url: https://www.qevlar.com/post
- group: operate
  title: ''
  type: Support
  url: https://www.qevlar.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qevlar.com/term-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qevlar.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/qevlar-ai/llms/qevlar-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qevlar-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/qevlar-ai/security/qevlar-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qevlar-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qevlar-ai/security/qevlar-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qevlar-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qevlar-ai/security/qevlar-ai-trust-center.yml
  title: ''
  type: Compliance
  url: security/qevlar-ai-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/qevlar-ai/terms/qevlar-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qevlar-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qevlar-ai/privacy/qevlar-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qevlar-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qevlar-ai/compliance/qevlar-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qevlar-ai-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/qevlar-ai/data-license/qevlar-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qevlar-ai-data-license.yml
created: '2026-07-17'
description: Qevlar AI is an autonomous Security Operations Center (SOC) platform that investigates every security alert the way a top analyst would — without playbooks, without hallucinations, and without adding headcount. Founded in 2023 by Ahmed Achchak and Hamza Sayah and headquartered in Paris, France, the company runs a proprietary graph-based AI orchestrator (not an LLM agent) that delivers deterministic, evidence-based investigations across the full security stack. As soon as an alert fires from SIEM/EDR tools, Qevlar autonomously pulls, enriches, and analyzes internal and external data, then returns a conclusive malicious/benign verdict, a full investigation report, and recommended remediation — typically in under three minutes, closing up to 80% of tickets automatically. The SaaS platform is SOC 2 Type 2 certified, hosted in the EU (Belgium) on GCP, and connects via API to 50+ security tools (Microsoft Sentinel, Splunk, CrowdStrike, Cortex, Google SecOps, and more). It is trusted
  by Fortune Global 500 enterprises and leading MSSPs/MDRs across Europe and the US. Backed by EQT Ventures and Partech.
image: https://cdn.prod.website-files.com/69d65680938c2879b2054ed8/6a02ea4b27b9d388ac10d9a2_Open%20graph%201200x630.jpg
layout: provider
modified: '2026-07-20'
name: Qevlar AI
nav: Providers
network: true
overview: 'Qevlar AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering Services, Security, Cybersecurity, and Security Operations.


  Qevlar AI''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 15.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qevlar-ai/qevlar-ai-2026-09-02T152429.png
security:
- kind: domain-security
  name: Qevlar AI Domain Security
  slug: qevlar-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Qevlar AI Trust Center
  slug: qevlar-ai-trust-center
  summary_line: SOC 2 Type 2
slug: qevlar-ai
tags:
- Company
- Engineering Services
- Security
- Cybersecurity
- Security Operations
- SOC
- Artificial Intelligence
- Threat Detection
- Incident Response
- Software-as-a-Service
website: https://www.qevlar.com/
---
