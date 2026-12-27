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
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://oen.tw/news
- group: company
  title: ''
  type: Website
  url: https://oen.tw
- group: operate
  title: ''
  type: Support
  url: https://oen.tw/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oen.tw/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oen.tw/privacy
- group: auth
  href: https://artifacts.apis.io/oen/security/oen-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/oen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oen/security/oen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oen/security/oen-trust-center.yml
  title: ''
  type: Compliance
  url: security/oen-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oen/security/oen-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oen-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oen/security/oen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oen-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/oen/terms/oen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oen/privacy/oen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oen/compliance/oen-compliance.yml
  title: ''
  type: Attestations
  url: compliance/oen-compliance.yml
- group: other
  href: https://artifacts.apis.io/oen/eligibility/oen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oen-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/oen/data-license/oen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oen-data-license.yml
created: '2026-07-17'
description: Oen (應援科技) is a Taiwan-based fintech company operating an integrated payments and CRM cloud platform. It provides multi-channel payment processing (credit cards, convenience-store payments, bank transfers, and subscriptions), electronic invoicing, and a supporter-relationship CRM covering event and ticketing management, member and volunteer management, merchandise/reward redemption, and email/SMS communications. The platform serves nonprofits, political organizations, educational institutions, entertainment events, and commercial merchants, with more than 600 organizations and individuals using Oen. The company runs an API Gateway and mobile-payment surface, a public responsible-disclosure and bug-bounty program, and displays PCI DSS Level 1, ISO 27001, and ISO 27701 trust badges.
image: https://oen.tw/favicon.ico
layout: provider
modified: '2026-10-06'
name: OEN
nav: Providers
network: true
overview: 'OEN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, CRM, and Invoicing.


  OEN''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    base: 17.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.24
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oen/oen-2026-08-07T190004.png
security:
- kind: domain-security
  name: OEN Domain Security
  slug: oen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OEN Vulnerability Disclosure
  slug: oen-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: OEN Trust Center
  slug: oen-trust-center
  summary_line: PCI DSS, ISO/IEC 27001, ISO/IEC 27701
slug: oen
tags:
- Company
- Payments
- Fintech
- CRM
- Invoicing
- Taiwan
- Non-Profit
website: https://oen.tw
---
