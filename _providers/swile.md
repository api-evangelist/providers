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
  type: Blog
  url: https://www.swile.co/press
- group: company
  title: ''
  type: Website
  url: https://www.swile.co
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swile
- group: auth
  href: https://artifacts.apis.io/swile/well-known/swile-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swile-security.txt
- group: agent
  href: https://artifacts.apis.io/swile/well-known/swile-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swile-well-known.yml
- group: auth
  href: https://artifacts.apis.io/swile/security/swile-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swile-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://swile.co/security/disclosure-policy.txt
- group: auth
  href: https://artifacts.apis.io/swile/security/swile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swile-domain-security.yml
created: '2026-07-17'
description: 'Swile is a French fintech that operates an all-in-one employee-benefits and engagement super-app built around a single Mastercard smartcard and mobile app. Founded in 2018 as Lunchr and rebranded Swile in 2020, it consolidates meal vouchers (titres-restaurant), gift and culture vouchers, mobility and work-from-home allowances, and team/recognition budgets that were historically spread across paper vouchers and multiple providers. The company merged with Bimpli in France, expanded into Brazil through Vee Benefícios, and is backed by investors including Index Ventures, SoftBank Vision Fund, and Bpifrance. Swile serves employers and their employees rather than external developers: as of this enrichment pass it publishes a security surface (RFC 9116 security.txt, a coordinated vulnerability disclosure policy, and a researcher hall of fame) but no public developer portal, OpenAPI, or API reference.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swile.png
layout: provider
modified: '2026-10-06'
name: Swile
nav: Providers
network: true
overview: 'Swile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Employee Benefits, Meal Vouchers, and Payments.


  Swile''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 19.5
      score: 13.2
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.19
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swile/swile-2026-09-02T161403.png
security:
- kind: domain-security
  name: Swile Domain Security
  slug: swile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Swile Vulnerability Disclosure
  slug: swile-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: swile
tags:
- Company
- Fintech
- Employee Benefits
- Meal Vouchers
- Payments
- Prepaid Cards
- Employee Engagement
- Human Resources
- Mastercard
website: https://www.swile.co
---
