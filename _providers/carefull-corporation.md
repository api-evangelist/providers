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
- group: auth
  href: https://artifacts.apis.io/carefull-corporation/security/carefull-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carefull-corporation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/carefull-corporation/security/carefull-corporation-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/carefull-corporation-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getcarefull.com/security-practices
- group: company
  title: ''
  type: Website
  url: https://getcarefull.com/
- group: company
  title: ''
  type: Blog
  url: https://getcarefull.com/takecare
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcarefull.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcarefull.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://secure.getcarefull.com/signUp
- group: start
  title: ''
  type: Login
  url: https://secure.getcarefull.com/
- group: commercial
  href: https://artifacts.apis.io/carefull-corporation/terms/carefull-corporation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carefull-corporation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carefull-corporation/privacy/carefull-corporation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carefull-corporation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carefull-corporation/compliance/carefull-corporation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/carefull-corporation-compliance.yml
- group: other
  href: https://artifacts.apis.io/carefull-corporation/eligibility/carefull-corporation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carefull-corporation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carefull-corporation/ai-preferences/carefull-corporation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carefull-corporation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carefull-corporation/data-license/carefull-corporation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carefull-corporation-data-license.yml
created: '2026-07-17'
description: Carefull is a financial safety platform that protects the personal finances of older adults and their family caregivers from fraud, scams, and identity theft. It monitors bank accounts, credit cards, and investment accounts across 12,000+ financial institutions (via Plaid, MX, and Finicity) to detect suspicious activity, duplicate billing, and unusual withdrawals in real time. The service bundles $1M identity theft insurance, dark web and credit-file monitoring, home-title monitoring, a ScamCheck message tool, a secure document Vault and LegacyKit, and view-only access for trusted contacts. Carefull is offered direct to consumers (about $29.99/month with a free trial) and B2B to banks, credit unions, wealth advisory firms, and employers. It is SOC 2 certified. The company is backed by Bessemer Venture Partners. This API Evangelist profile enriches the company as a network lead; Carefull publishes no public developer API, OpenAPI, or /.well-known discovery surface (all /.well-known/*
  paths return the SPA HTML shell).
image: https://getcarefull.com/assets/img/og/default.jpg
layout: provider
modified: '2026-07-18'
name: Carefull
nav: Providers
network: true
overview: 'Carefull is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Safety, Fraud Prevention, and Identity Theft Protection.


  Carefull''s developer surface includes engineering blog, signup flow, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 15.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carefull-corporation/carefull-corporation-2026-07-25T204541.png
security:
- kind: domain-security
  name: Carefull Domain Security
  slug: carefull-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Carefull Trust Center
  slug: carefull-corporation-trust-center
  summary_line: SOC 2
slug: carefull-corporation
tags:
- Company
- Fintech
- Financial Safety
- Fraud Prevention
- Identity Theft Protection
- Elder Care
- Financial Caregiving
- Account Monitoring
- Consumer Finance
website: https://getcarefull.com/
---
