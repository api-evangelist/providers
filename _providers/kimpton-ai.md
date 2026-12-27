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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/kimpton-ai/security/kimpton-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kimpton-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kimpton.ai
- group: company
  title: ''
  type: About
  url: https://kimpton.ai/about
- group: company
  title: ''
  type: Blog
  url: https://kimpton.ai/news
- group: operate
  title: ''
  type: Support
  url: https://kimpton.ai/support
- group: start
  title: ''
  type: Login
  url: https://kimpton.ai/chat
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kimpton.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kimpton.ai/terms
- group: auth
  href: https://artifacts.apis.io/kimpton-ai/security/kimpton-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kimpton-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kimpton-ai/security/kimpton-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kimpton-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kimpton-ai/security/kimpton-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kimpton-ai-trust-center.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/kimpton-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/KimptonAI
- group: commercial
  href: https://artifacts.apis.io/kimpton-ai/terms/kimpton-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kimpton-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kimpton-ai/privacy/kimpton-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kimpton-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kimpton-ai/compliance/kimpton-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kimpton-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/kimpton-ai/eligibility/kimpton-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kimpton-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kimpton-ai/ai-preferences/kimpton-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kimpton-ai-ai-preferences.yml
created: '2026-07-17'
description: Kimpton AI is an AI-native investment research platform for institutional portfolio managers at hedge funds, mutual funds, and sustainable equity funds. It ingests market data, SEC filings, 13F holdings, earnings, and a fund's own investment mandates and research documents, then generates daily trade proposals with citations grounded in the fund's actual holdings — keeping human managers in control of every final decision. The platform connects to custodians and OMS/portfolio systems (or accepts direct uploads) to sync positions and P&L, aggregates mandates and research in a document vault, and integrates market-data partners FactSet, Tiingo, Massive, and Plaid. It is a managed service for professional investors and does not currently expose a public developer API. Backed by Y Combinator.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kimpton-ai.png
layout: provider
modified: '2026-07-19'
name: Kimpton AI
nav: Providers
network: true
overview: 'Kimpton AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Investment Research, Fintech, and Financial Services.


  Kimpton AI''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 18.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 19.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kimpton-ai/kimpton-ai-2026-07-25T223758.png
security:
- kind: domain-security
  name: Kimpton AI Domain Security
  slug: kimpton-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kimpton AI Vulnerability Disclosure
  slug: kimpton-ai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Kimpton AI Trust Center
  slug: kimpton-ai-trust-center
  summary_line: trust center published
slug: kimpton-ai
tags:
- Company
- Artificial Intelligence
- Investment Research
- Fintech
- Financial Services
- Portfolio Management
- Trade Analytics
- Research Automation
- Hedge Funds
website: https://kimpton.ai
---
