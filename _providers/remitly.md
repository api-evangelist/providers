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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.remitly.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.remitly.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.remitly.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.remitly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.remitly.com/
- group: operate
  title: ''
  type: Support
  url: https://www.remitly.com/us/en/help
- group: company
  title: ''
  type: Blog
  url: https://blog.remitly.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Remitly
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.remitly.com/us/en/home/agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.remitly.com/us/en/home/notice
- group: auth
  title: ''
  type: Compliance
  url: https://www.remitly.com/us/en/home/licenses
- group: auth
  href: https://artifacts.apis.io/remitly/security/remitly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remitly-domain-security.yml
- group: design
  href: https://artifacts.apis.io/remitly/conformance/remitly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/remitly-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/remitly/terms/remitly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/remitly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/remitly/privacy/remitly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/remitly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/remitly/eligibility/remitly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/remitly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/remitly/ai-preferences/remitly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/remitly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/remitly/data-license/remitly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/remitly-data-license.yml
created: '2026-07-17'
description: 'Remitly is a Seattle-based digital financial services provider for immigrants and their families, operating a global cross-border remittance and money-movement network across more than 170 countries. Beyond its consumer money-transfer app, Remitly runs "Remitly for Developers" (Remitly Access), a gated enterprise partner API that lets businesses embed international payouts, cross-border payments, and locally relevant disbursement options into their own products, along with open-source "Connected Experiences" mobile/web SDK components. Remitly is a regulated money services business: FinCEN-registered, licensed as a money transmitter across all 50 U.S. states, and registered with FINTRAC in Canada. Added to the API Evangelist network as a fintech company profile and enriched with identity, domain-security, and compliance artifacts.'
image: https://avatars.githubusercontent.com/u/2490045?v=4
layout: provider
modified: '2026-10-06'
name: Remitly
nav: Providers
network: true
overview: 'Remitly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Money Transfer, Remittances, and Cross-Border Payments.


  Remitly''s developer surface includes engineering blog, documentation, support, and 15 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 19.5
      score: 16.1
      weight: 0.15
    base: 19.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.84
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/remitly/remitly-2026-09-02T153355.png
security:
- kind: domain-security
  name: Remitly Domain Security
  slug: remitly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: remitly
tags:
- Company
- Fintech
- Money Transfer
- Remittances
- Cross-Border Payments
- Payments
- Financial Services
website: https://www.remitly.com
---
