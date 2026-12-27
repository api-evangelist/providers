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
api_count: 1
apis:
- description: API documentation for Dominion Aesthetic Technologies scientific development and product information.
  name: Scientific Development API
  slug: scientific-development-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/dominion-aesthetic-technologies/hosts/dominion-aesthetic-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dominion-aesthetic-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/dominion-aesthetic-technologies/vendors/dominion-aesthetic-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dominion-aesthetic-technologies-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://dominionaesthetic.com/category/news/
- group: auth
  href: https://artifacts.apis.io/dominion-aesthetic-technologies/security/dominion-aesthetic-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dominion-aesthetic-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dominionaesthetic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dominionaesthetic.com/scientific-development/
- group: operate
  title: ''
  type: Contact
  url: https://dominionaesthetic.com/contact-us/
coverage:
  checked: '2026-10-23'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://dominionaesthetic.com/scientific-development/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-23'
description: Dominion Aesthetic Technologies, Inc. is a laser medical device company headquartered in Texas with technical labs in Florida. It develops disruptive aesthetic technologies and laser solutions for aesthetic physicians, leveraging a scientific advisory committee and R&D team. The company offers products such as the EON laser system and provides scientific development, patents, and clinical news through its website.
layout: provider
modified: '2026-10-23'
name: Dominion Aesthetic Technologies
nav: Providers
network: true
overview: 'Dominion Aesthetic Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Aesthetic Medicine, Laser Technology, and Healthcare.


  Dominion Aesthetic Technologies'' developer surface includes documentation and 6 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dominion-aesthetic-technologies/dominion-aesthetic-technologies-2026-11-03T130930.png
security:
- kind: domain-security
  name: Dominion Aesthetic Technologies Domain Security
  slug: dominion-aesthetic-technologies-domain-security
  summary_line: TLSv1.3
slug: dominion-aesthetic-technologies
tags:
- Company
- Medical Devices
- Aesthetic Medicine
- Laser Technology
- Healthcare
website: https://dominionaesthetic.com/
---
