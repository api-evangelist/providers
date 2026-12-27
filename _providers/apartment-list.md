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
  href: https://artifacts.apis.io/apartment-list/security/apartment-list-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apartment-list-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apartmentlist.com/
- group: company
  title: ''
  type: Blog
  url: https://www.apartmentlist.com/renter-life
- group: operate
  title: ''
  type: Support
  url: https://support.apartmentlist.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apartmentlist.com/about/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apartmentlist.com/about/privacy
- group: company
  title: ''
  type: About
  url: https://www.apartmentlist.com/about/us
- group: commercial
  href: https://artifacts.apis.io/apartment-list/terms/apartment-list-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apartment-list-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apartment-list/privacy/apartment-list-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apartment-list-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apartment-list/eligibility/apartment-list-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apartment-list-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apartment-list/ai-preferences/apartment-list-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apartment-list-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apartment-list/data-license/apartment-list-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apartment-list-data-license.yml
created: '2026-07-17'
description: Apartment List is a virtual-first online rental marketplace that helps renters find apartments across all 50 U.S. states. Founded in September 2011 by John Kobs and Chris Erickson, the platform uses an AI-driven "Perfect Match" recommendation engine to pair renters with listings based on budget, location, amenities, and lifestyle preferences, and offers a Partner Portal for property managers and landlords to list and manage units. The company runs a consumer-facing search experience alongside a B2B property-management side. Apartment List does not currently publish a public developer API; this profile captures its public web, brand, and security surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apartment-list.png
layout: provider
modified: '2026-07-17'
name: Apartment List
nav: Providers
network: true
overview: 'Apartment List is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Rentals, Real Estate, Housing, and Apartments.


  Apartment List''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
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
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apartment-list/apartment-list-2026-07-25T200644.png
security:
- kind: domain-security
  name: Apartment List Domain Security
  slug: apartment-list-domain-security
  summary_line: TLSv1.3 · DMARC
slug: apartment-list
tags:
- Company
- Rentals
- Real Estate
- Housing
- Apartments
- Marketplace
- PropTech
- Consumer
website: https://www.apartmentlist.com/
---
