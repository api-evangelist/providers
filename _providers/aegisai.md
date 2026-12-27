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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.aegisai.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.aegisai.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.aegisai.ai/book-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aegisai.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aegisai.ai/tos
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.aegisai.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.aegisai.ai/
- group: auth
  href: https://artifacts.apis.io/aegisai/security/aegisai-trust-center.yml
  title: Trust Center profile
  type: TrustCenter
  url: security/aegisai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aegisai/security/aegisai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aegisai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aegisai/llms/aegisai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aegisai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/aegisai/terms/aegisai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aegisai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aegisai/privacy/aegisai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aegisai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aegisai/compliance/aegisai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aegisai-compliance.yml
- group: other
  href: https://artifacts.apis.io/aegisai/eligibility/aegisai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aegisai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aegisai/ai-preferences/aegisai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aegisai-ai-preferences.yml
created: '2026-07-17'
description: AegisAI is an AI-native email security platform that deploys a network of autonomous AI agents to detect and stop advanced inbound email threats — spear phishing, business email compromise (BEC), zero-day phishing, malicious attachments, and QR-code attacks — before they reach the inbox. It integrates with Microsoft 365 and Google Workspace via API in about five minutes with no MX record changes, can run in monitoring mode, provides explainable incident response with Indicators of Compromise for CISOs, and reduces false positives by up to 90%. Founded by former Google Safe Browsing, reCAPTCHA, and Web Risk leaders Cy Khormaee (CEO) and Ryan Luo (CTO), AegisAI raised a $13M seed round co-led by Accel and Foundation Capital in 2025 and is SOC 2 Type II certified.
image: https://www.aegisai.ai/favicon.ico
layout: provider
modified: '2026-07-17'
name: AegisAI
nav: Providers
network: true
overview: 'AegisAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Email Security, Cybersecurity, and Anti-Phishing.


  AegisAI''s developer surface includes engineering blog, signup flow, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 17.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.51
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.5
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
screenshot: https://apis.io/screenshots/aegisai/aegisai-2026-07-25T181713.png
security:
- kind: domain-security
  name: AegisAI Domain Security
  slug: aegisai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: AegisAI Trust Center
  slug: aegisai-trust-center
  summary_line: SOC 2 Type II
slug: aegisai
tags:
- Company
- Artificial Intelligence
- Email Security
- Cybersecurity
- Anti-Phishing
- Threat Detection
- AI Agents
- Microsoft 365
- Google Workspace
- Email
website: https://www.aegisai.ai/
---
