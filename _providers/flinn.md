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
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/flinn/security/flinn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flinn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flinn.ai
- group: company
  title: ''
  type: About
  url: https://www.flinn.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.flinn.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.flinn.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.flinncomply.com/login
- group: start
  title: ''
  type: Login
  url: https://app.flinncomply.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flinn.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flinn.ai/legal
- group: auth
  title: ''
  type: Security
  url: https://www.flinn.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.flinn.ai/security
- group: design
  href: https://artifacts.apis.io/flinn/conformance/flinn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flinn-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flinn/llms/flinn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flinn-llms.txt
- group: company
  title: ''
  type: Careers
  url: https://career.flinn.ai/
- group: company
  title: ''
  type: Press
  url: https://www.flinn.ai/press
- group: commercial
  href: https://artifacts.apis.io/flinn/terms/flinn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flinn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flinn/privacy/flinn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flinn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flinn/compliance/flinn-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flinn-compliance.yml
- group: other
  href: https://artifacts.apis.io/flinn/eligibility/flinn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flinn-eligibility.yml
created: '2026-07-17'
description: Flinn (flinn.ai) is an AI-powered regulatory and quality platform for medical technology and in-vitro diagnostics (IVD) manufacturers. It automates post-market surveillance (PMS) and compliance obligations across global frameworks including the EU MDR, IVDR, and FDA 21 CFR requirements. The platform continuously monitors 15+ safety databases in a single click, performs AI-assisted literature evaluation, automates complaint handling, and generates audit-ready reports for low- to high-risk medical devices. Flinn is used by 200+ global MedTech and IVD organizations, is hosted exclusively on AWS in Frankfurt (eu-central-1) with data kept inside the EU, and is validated/certified against ISO/IEC 27001:2022, ISO/TR 80002-2, IEC 62304, ISO 14971, FDA 21 CFR Part 11, the EU AI Act, and GDPR. Backed by HV Capital and Speedinvest. This profile has been enriched from Flinn's public web presence; the product is a closed SaaS application with no public developer API at this time.
image: https://www.flinn.ai/favicon.ico
layout: provider
modified: '2026-07-19'
name: Flinn
nav: Providers
network: true
overview: 'Flinn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Technology, Medical Devices, and Regulatory.


  Flinn''s developer surface includes engineering blog, support, signup flow, and 16 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 12.1
      score: 19.4
      weight: 0.15
    base: 20.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 21.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flinn/flinn-2026-07-25T214759.png
security:
- kind: domain-security
  name: Flinn Domain Security
  slug: flinn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flinn
tags:
- Company
- Healthcare
- Medical Technology
- Medical Devices
- Regulatory
- Compliance
- Quality Management
- Post-Market Surveillance
- IVD
- Artificial Intelligence
website: https://www.flinn.ai
---
