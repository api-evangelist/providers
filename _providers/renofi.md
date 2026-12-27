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
  href: https://artifacts.apis.io/renofi/security/renofi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renofi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.renofi.com/
- group: company
  title: ''
  type: About
  url: https://www.renofi.com/about/
- group: operate
  title: ''
  type: Support
  url: https://www.renofi.com/faq/
- group: company
  title: ''
  type: Blog
  url: https://www.renofi.com/h/renovation-loans/
- group: start
  title: ''
  type: SignUp
  url: https://qualify.renofi.com/
- group: start
  title: ''
  type: Login
  url: https://login.renofi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.renofi.com/notices/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.renofi.com/notices/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RenoFi
- group: operate
  title: ''
  type: Contact
  url: https://www.renofi.com/contact/
- group: commercial
  href: https://artifacts.apis.io/renofi/terms/renofi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/renofi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/renofi/privacy/renofi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/renofi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/renofi/eligibility/renofi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/renofi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/renofi/ai-preferences/renofi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/renofi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/renofi/data-license/renofi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/renofi-data-license.yml
created: '2026-07-17'
description: 'RenoFi is a home-renovation financing platform that partners with credit unions and lenders to offer renovation-specific loans underwritten against a home''s projected after-renovation value (ARV) rather than its current equity, letting homeowners borrow significantly more without refinancing their first mortgage. RenoFi is not itself a lender: it originates and prepares applications, performs renovation underwriting, and connects homeowners, contractors, realtors, and credit-union partners to its lending network for RenoFi Home Equity Loans and HELOCs. The company maintains a public GitHub organization of open-source Ruby infrastructure libraries (GraphQL and Salesforce tooling) but publishes no public product API, OpenAPI definition, or developer portal.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/renofi.png
layout: provider
modified: '2026-07-20'
name: RenoFi
nav: Providers
network: true
overview: 'RenoFi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Home Improvement, and Real Estate.


  RenoFi''s developer surface includes support, engineering blog, signup flow, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/renofi/renofi-2026-09-02T153412.png
security:
- kind: domain-security
  name: RenoFi Domain Security
  slug: renofi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: renofi
tags:
- Company
- Fintech
- Lending
- Home Improvement
- Real Estate
- Mortgage
- Home Equity
- Renovation Financing
website: https://www.renofi.com/
---
