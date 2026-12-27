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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.kismet.healthcare
- group: company
  title: ''
  type: Blog
  url: https://www.kismet.healthcare/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kismet.healthcare/for-providers/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.kismet.healthcare/onboarding
- group: operate
  title: ''
  type: Support
  url: https://help.kismet.healthcare/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kismet.healthcare/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kismet.healthcare/privacy
- group: auth
  href: https://artifacts.apis.io/kismet/security/kismet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kismet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kismet/terms/kismet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kismet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kismet/privacy/kismet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kismet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kismet/eligibility/kismet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kismet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kismet/ai-preferences/kismet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kismet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kismet/data-license/kismet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kismet-data-license.yml
created: '2026-07-17'
description: Kismet is an Australian digital-health marketplace that connects people with disability — primarily National Disability Insurance Scheme (NDIS) participants — to verified, available service providers across occupational therapy, speech therapy, physiotherapy, support coordination and plan management. The platform pairs a searchable provider marketplace and care index with a Concierge AI matching service that builds a shortlist of suitable, available providers within 48 hours, alongside budget-tracking and plan-management tools for participants. Kismet is backed by Prosus Ventures and ships consumer iOS and Android apps. This profile was added to the API Evangelist network as a portfolio-lead stub; no public developer API, documentation, or SDK surface was found during enrichment.
image: https://www.kismet.healthcare/static/favicon/icon-512.png
layout: provider
modified: '2026-07-20'
name: Kismet
nav: Providers
network: true
overview: 'Kismet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Disability, and NDIS.


  Kismet''s developer surface includes engineering blog, pricing, signup flow, support, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.07
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kismet/kismet-2026-07-25T223857.png
security:
- kind: domain-security
  name: Kismet Domain Security
  slug: kismet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kismet
tags:
- Company
- Health
- Healthcare
- Disability
- NDIS
- Marketplace
- Australia
- Care
- Plan Management
website: https://www.kismet.healthcare
---
