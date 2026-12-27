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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/geocento-limited/llms/geocento-limited-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geocento-limited-llms.txt
- group: other
  href: https://artifacts.apis.io/geocento-limited/hosts/geocento-limited-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geocento-limited-hosts.yml
- group: other
  href: https://artifacts.apis.io/geocento-limited/vendors/geocento-limited-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geocento-limited-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.geocento.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.geocento.com/blog
- group: auth
  href: https://artifacts.apis.io/geocento-limited/security/geocento-limited-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geocento-limited-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.geocento.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.geocento.com/what-we-offer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.geocento.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geocento.com/privacy-statement
- group: commercial
  href: https://artifacts.apis.io/geocento-limited/terms/geocento-limited-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/geocento-limited-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/geocento-limited/privacy/geocento-limited-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/geocento-limited-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/geocento-limited/eligibility/geocento-limited-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/geocento-limited-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/geocento-limited/ai-preferences/geocento-limited-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/geocento-limited-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/geocento-limited/data-license/geocento-limited-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/geocento-limited-data-license.yml
coverage:
  checked: '2026-10-23'
  detail: The provider's documentation pages are rendered via Wix JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.geocento.com/what-we-offer
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-23'
description: Geocento Limited provides end‑to‑end virtual constellation design, procurement and management services for earth observation data. Leveraging extensive consulting expertise, they help organisations build and operate custom satellite imaging constellations, offering consultancy, technology platforms, and full‑service procurement to enhance sovereign capabilities and programmatic resilience.
image: https://static.wixstatic.com/media/56a452_2f91c7d752ff409cb017eab2786e473c%7Emv2.png/v1/fit/w_2500,h_1330,al_c/56a452_2f91c7d752ff409cb017eab2786e473c%7Emv2.png
layout: provider
modified: '2026-10-23'
name: Geocento Limited
nav: Providers
network: true
overview: 'Geocento Limited is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Earth Observation, Satellite-Constellation, Procurement, and Consulting.


  Geocento Limited''s developer surface includes engineering blog, documentation, and 13 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.42
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/geocento-limited/geocento-limited-2026-11-03T132627.png
security:
- kind: domain-security
  name: Geocento Limited Domain Security
  slug: geocento-limited-domain-security
  summary_line: TLSv1.3 · HSTS
slug: geocento-limited
tags:
- Company
- Earth Observation
- Satellite-Constellation
- Procurement
- Consulting
website: https://www.geocento.com/
---
