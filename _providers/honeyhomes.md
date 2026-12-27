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
- group: auth
  href: https://artifacts.apis.io/honeyhomes/security/honeyhomes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honeyhomes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.honeyhomes.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.honeyhomes.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://hello.honeyhomes.com
- group: operate
  title: ''
  type: Support
  url: https://www.honeyhomes.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.honeyhomes.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.honeyhomes.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.honeyhomes.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/honeyhomes/terms/honeyhomes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/honeyhomes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/honeyhomes/privacy/honeyhomes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/honeyhomes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/honeyhomes/eligibility/honeyhomes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/honeyhomes-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/honeyhomes/ai-preferences/honeyhomes-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/honeyhomes-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/honeyhomes/data-license/honeyhomes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/honeyhomes-data-license.yml
created: '2026-07-17'
description: Honey Homes is a home-maintenance membership service that pairs each member with a dedicated, vetted handyman who handles repairs, upgrades, seasonal upkeep, and preventive maintenance around the house. Members book visits, add tasks, receive photo updates, and stay connected to their handyman and team through a companion mobile app. Founded in 2021 by Vishwas and Avantika Prabhakara and backed by Khosla Ventures, the company operates as a licensed, bonded, and insured General Contractor and serves select California and Texas markets including the San Francisco Bay Area and Dallas. Surfaced in the API Evangelist network as a Khosla Ventures portfolio company; the company exposes a consumer mobile app but no public developer API surface at this time.
image: https://cdn.prod.website-files.com/6309594d34462c57e10070e1/66c706fcca715a603ac6b0df_hh-open-graph--optm.png
layout: provider
modified: '2026-07-19'
name: Honeyhomes
nav: Providers
network: true
overview: 'Honeyhomes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Home Maintenance, Handyman, and Property Management.


  Honeyhomes'' developer surface includes pricing, signup flow, support, engineering blog, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 10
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
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honeyhomes/honeyhomes-2026-07-25T221358.png
security:
- kind: domain-security
  name: Honeyhomes Domain Security
  slug: honeyhomes-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: honeyhomes
tags:
- Company
- Home Services
- Home Maintenance
- Handyman
- Property Management
- Membership
- Consumer Services
- Real Estate
website: https://www.honeyhomes.com/
---
