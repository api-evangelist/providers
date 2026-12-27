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
  url: https://trudenty.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trudenty.com
- group: company
  title: ''
  type: Blog
  url: https://trudenty.com/blog
- group: auth
  href: https://artifacts.apis.io/trudenty/security/trudenty-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trudenty-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trudenty.com/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trudenty.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trudenty.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trudenty
- group: auth
  href: https://artifacts.apis.io/trudenty/security/trudenty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trudenty-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/trudenty/terms/trudenty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trudenty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trudenty/privacy/trudenty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trudenty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trudenty/compliance/trudenty-compliance.yml
  title: ''
  type: Attestations
  url: compliance/trudenty-compliance.yml
- group: other
  href: https://artifacts.apis.io/trudenty/eligibility/trudenty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trudenty-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/trudenty/data-license/trudenty-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trudenty-data-license.yml
created: '2026-07-17'
description: Trudenty is a fraud and risk intelligence platform that operates The Trust Network — a distributed, privacy-preserving infrastructure delivering real-time consumer trust and fraud intelligence across the payments ecosystem. It combines behavioural, transactional and network-level signals with machine learning and behavioural science to distinguish trusted consumers from fraudsters and prevent first-party (friendly) fraud, producing an explainable Trust Score across the checkout, claims and dispute lifecycle. Trudenty serves PSPs, acquirers and processors, and merchants, processing data where it lives so that no data leaves a client's organisation. It is a Mastercard Start Path and Techstars-backed startup, ISO 27001 certified and SOC 2 Type II audited.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trudenty.png
layout: provider
modified: '2026-07-21'
name: Trudenty
nav: Providers
network: true
overview: 'Trudenty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fraud Prevention, Risk Intelligence, Payments, and Trust.


  Trudenty''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trudenty/trudenty-2026-09-02T164321.png
security:
- kind: domain-security
  name: Trudenty Domain Security
  slug: trudenty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Trudenty Trust Center
  slug: trudenty-trust-center
  summary_line: ISO 27001, SOC 2 Type II, SOC 2 Type I
slug: trudenty
tags:
- Company
- Fraud Prevention
- Risk Intelligence
- Payments
- Trust
- Fintech
- Machine Learning
website: https://trudenty.com/
---
