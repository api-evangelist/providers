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
  url: https://binocs.co/
- group: start
  title: ''
  type: SignUp
  url: https://app.binocs.co/signup
- group: company
  title: ''
  type: Blog
  url: https://binocs.co/blog
- group: auth
  title: ''
  type: Security
  url: https://binocs.co/security
- group: auth
  title: ''
  type: Compliance
  url: https://binocs.co/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://binocs.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://binocs.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/binocs/security/binocs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/binocs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/binocs/security/binocs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/binocs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/binocs/llms/binocs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/binocs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/binocs/terms/binocs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/binocs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/binocs/privacy/binocs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/binocs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/binocs/compliance/binocs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/binocs-compliance.yml
- group: other
  href: https://artifacts.apis.io/binocs/eligibility/binocs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/binocs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/binocs/data-license/binocs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/binocs-data-license.yml
created: '2026-07-17'
description: Binocs is an agentic AI-powered due diligence and strategic advisory platform for financial professionals — private equity, consulting, corporates and portfolio companies spanning private credit, venture capital and venture debt. The SaaS product (app.binocs.co) automates deal sourcing and screening, investment memos and market assessment, financial statement analysis, growth strategy and pricing diagnostics, CRM integration, and sell-side documentation (CIM, teasers), promising decision-ready diligence in minutes at up to 90% lower cost than traditional consulting. Binocs is an Accel portfolio company with offices in Jersey City, NJ and Bengaluru, India. It does not currently publish a public developer API, SDKs, or developer documentation.
image: https://binocs.co/assets/linkImage.png
layout: provider
modified: '2026-07-18'
name: Binocs
nav: Providers
network: true
overview: 'Binocs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Due Diligence, Private Equity, and Artificial Intelligence.


  Binocs'' developer surface includes signup flow, engineering blog, and 13 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 18.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.38
  coverage:
    artifact_dirs: 11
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
    operational_transparency: 9.5
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/binocs/binocs-2026-07-25T203011.png
security:
- kind: domain-security
  name: Binocs Domain Security
  slug: binocs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Binocs Trust Center
  slug: binocs-trust-center
  summary_line: SOC 2
slug: binocs
tags:
- Company
- Fintech
- Due Diligence
- Private Equity
- Artificial Intelligence
- Financial Services
- Advisory
website: https://binocs.co/
---
