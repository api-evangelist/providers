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
  href: https://artifacts.apis.io/satamap/hosts/satamap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/satamap-hosts.yml
- group: other
  href: https://artifacts.apis.io/satamap/vendors/satamap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/satamap-vendors.yml
- group: auth
  href: https://artifacts.apis.io/satamap/security/satamap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satamap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.satamap.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.satamap.com.au/satamap
- group: start
  title: ''
  type: GettingStarted
  url: https://www.satamap.com.au/satamap
- group: operate
  title: ''
  type: Support
  url: https://www.satamap.com.au/contact
- group: company
  title: ''
  type: Blog
  url: https://www.satamap.com.au/case-studies
- group: commercial
  title: ''
  type: Pricing
  url: https://www.satamap.com.au/cart
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.satamap.com.au/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.satamap.com.au/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://global.satamap.com.au/login/_
- group: commercial
  href: https://artifacts.apis.io/satamap/terms/satamap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/satamap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/satamap/privacy/satamap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/satamap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/satamap/eligibility/satamap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/satamap-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/satamap/data-license/satamap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/satamap-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found at common spec locations on the provider's hosts.
  evidence:
  - status: 200
    url: https://global.satamap.com.au/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Satamap provides high-quality, consistent satellite imagery to enhance agricultural operations, offering frequent updates, world-leading biomass imagery, and vegetative index tools for crop growth measurement, yield prediction, and field scouting. Subscriptions are area‑based, sourcing data from Landsat 8, Sentinel‑2, MODIS and archived missions, updated every five days under cloud‑free conditions.
image: https://images.squarespace-cdn.com/content/v1/67ad6b2849484d0a42d4afc5/fdd57a45-c64d-46f3-a420-2919a04cf9b3/Untitled+design+%281%29.png
layout: provider
modified: '2026-10-28'
name: Satamap
nav: Providers
network: true
overview: 'Satamap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Satellite, Imagery, Agriculture, Remote Sensing, and Software-as-a-Service.


  Satamap''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 10 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 18.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.07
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/satamap/satamap-2026-11-03T142729.png
security:
- kind: domain-security
  name: Satamap Domain Security
  slug: satamap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: satamap
tags:
- Satellite
- Imagery
- Agriculture
- Remote Sensing
- Software-as-a-Service
website: https://www.satamap.com.au/
---
