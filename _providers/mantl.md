---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/mantl/security/mantl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mantl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mantl.com/
- group: company
  title: ''
  type: About
  url: https://www.mantl.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.mantl.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://www.mantl.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://www.mantl.com/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mantl.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mantl.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mantl.com/
- group: commercial
  href: https://artifacts.apis.io/mantl/terms/mantl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mantl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mantl/privacy/mantl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mantl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mantl/eligibility/mantl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mantl-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mantl/data-license/mantl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mantl-data-license.yml
created: '2026-07-17'
description: MANTL is an account and deposit origination software company for banks and credit unions. Its omnichannel platform lets financial institutions open consumer and business deposit and loan accounts across online and in-branch channels, integrating with existing core banking systems to modernize onboarding and accelerate deposit growth. More than 100 institutions raise over $1 billion in deposits monthly through the platform. MANTL was surfaced as a Techstars portfolio company and added to the API Evangelist network. It publishes no public API or developer portal — this profile captures its public web, legal, support, and system-status surfaces.
image: https://www.mantl.com/wp-content/uploads/2024/06/cropped-M-square_bluebg@2x-192x192.png
layout: provider
modified: '2026-07-20'
name: MANTL
nav: Providers
network: true
overview: 'MANTL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Banking, Credit Union, and Account Opening.


  MANTL''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.4
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mantl/mantl-2026-07-25T230105.png
security:
- kind: domain-security
  name: MANTL Domain Security
  slug: mantl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mantl
tags:
- Company
- Financial Services
- Banking
- Credit Union
- Account Opening
- Deposit Origination
- Loan Origination
- Fintech
- Onboarding
website: https://www.mantl.com/
---
