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
  url: https://dune.security
- group: company
  title: ''
  type: About
  url: https://dune.security/about-us
- group: company
  title: ''
  type: Blog
  url: https://dune.security/blog
- group: start
  title: ''
  type: Login
  url: https://app.dune.security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dune.security/legal/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/dune.security/trust
- group: auth
  title: ''
  type: Compliance
  url: https://app.vanta.com/dune.security/trust
- group: auth
  href: https://artifacts.apis.io/dune-security/security/dune-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dune-security-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dune-security/llms/dune-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dune-security-llms.txt
- group: agent
  href: https://artifacts.apis.io/dune-security/well-known/dune-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dune-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/dune-security/privacy/dune-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dune-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dune-security/compliance/dune-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dune-security-compliance.yml
created: '2026-07-17'
description: Dune Security is a cybersecurity company whose User Adaptive Risk Management platform uses AI-driven behavioral analysis to quantify and reduce user-layer cyber risk. It runs omni-channel attack simulations (email/spear phishing, smishing, vishing, deepfakes, and encrypted-app lures) tailored to each employee's role and behavior, generates a live User Risk Score from five inputs (business impact, simulations, training activity, external security integrations, and historical data), and automatically adapts micro-training and security controls in real time. The platform integrates with IAM, EDR, SEG, DLP, and HRIS systems to escalate or restrict access for high-risk users, and ships an in-house training library (Security Awareness, Compliance, and Functional-Specific Training) covering NIST 800-53, NIST CSF, HIPAA, PCI DSS, SOX, ISO 27001, FFIEC, GLBA, and GDPR. Dune Security is backed by Craft Ventures.
image: https://cdn.prod.website-files.com/67f91a416272c7432bc1ac28/6808deaf18e9d80105f7198c_Open%20Graph.png
layout: provider
modified: '2026-07-18'
name: Dune Security
nav: Providers
network: true
overview: 'Dune Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Human Risk Management, and Insider Threat.


  Dune Security''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dune-security/dune-security-2026-07-25T212506.png
security:
- kind: domain-security
  name: Dune Security Domain Security
  slug: dune-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Dune Security Trust Center
  slug: dune-security-trust-center
  summary_line: SOC 2 Type II, ISO 27001, HIPAA, GDPR, CCPA, NIST CSF v2.0
slug: dune-security
tags:
- Company
- Security
- Cybersecurity
- Human Risk Management
- Insider Threat
- Phishing Defense
- Social-Engineering
- Security Awareness Training
- Behavioral Analytics
- User Risk Scoring
website: https://dune.security
---
