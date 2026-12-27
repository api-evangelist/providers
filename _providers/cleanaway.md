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
- group: other
  href: https://artifacts.apis.io/cleanaway/hosts/cleanaway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleanaway-hosts.yml
- group: build
  href: https://artifacts.apis.io/cleanaway/integrations/cleanaway-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cleanaway-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cleanaway/vendors/cleanaway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleanaway-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cleanaway/security/cleanaway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleanaway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cleanaway.com.au/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cleanaway.com.au/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cleanaway.com.au/privacy-statement
- group: operate
  title: ''
  type: Support
  url: https://www.cleanaway.com.au/contact-us
- group: company
  title: ''
  type: Investors
  url: https://www.cleanaway.com.au/investors
- group: company
  title: ''
  type: Careers
  url: https://www.cleanaway.com.au/careers-at-cleanaway
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cleanawayau/
- group: other
  href: https://artifacts.apis.io/cleanaway/privacy/cleanaway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleanaway-privacy-policy.yml
created: '2026-10-21'
description: Cleanaway (Cleanaway Waste Management Limited, ASX-listed) is Australia's leading waste management and resource recovery company. It provides sustainable waste management, recycling, liquid and hazardous waste, and industrial services to businesses, councils and communities across Australia, helping them turn waste into valuable resources. Surfaced via the API Evangelist harvest backlog (australia-apidays-2026); no public developer API was found on its website.
image: https://www.cleanaway.com.au/assets/cleanaway-theme/favicon.svg
layout: provider
modified: '2026-10-21'
name: Cleanaway
nav: Providers
network: true
overview: 'Cleanaway is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Waste Management, Recycling, Resource Recovery, and Industrial Services.


  Cleanaway''s developer surface includes support and 11 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleanaway/cleanaway-2026-11-03T124330.png
security:
- kind: domain-security
  name: Cleanaway Domain Security
  slug: cleanaway-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cleanaway
tags:
- Company
- Waste Management
- Recycling
- Resource Recovery
- Industrial Services
- Sustainability
- Australia
website: https://www.cleanaway.com.au/
---
