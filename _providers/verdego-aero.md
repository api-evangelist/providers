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
    consent_identity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/verdego-aero/well-known/verdego-aero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verdego-aero-well-known.yml
- group: other
  href: https://artifacts.apis.io/verdego-aero/hosts/verdego-aero-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/verdego-aero-hosts.yml
- group: other
  href: https://artifacts.apis.io/verdego-aero/vendors/verdego-aero-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/verdego-aero-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://verdegoaero.com/team/
- group: auth
  href: https://artifacts.apis.io/verdego-aero/security/verdego-aero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verdego-aero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verdegoaero.com/
- group: company
  title: ''
  type: Blog
  url: https://verdegoaero.com/news-media/
- group: operate
  title: ''
  type: Support
  url: https://verdegoaero.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verdegoaero.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/16057301
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/verdego-aero/
created: '2026-12-24'
description: VerdeGo Aero is an aerospace company developing hybrid-electric power and propulsion technologies that enable its customers to build high-performance, reliable electric aircraft. Its product line includes the VH-3 and VH-4T hybrid-electric powerplants, the VH-5 blended turbofan and aircraft integration services, serving both military (drones, ISR, loyal wingman) and commercial aviation markets. The company publishes no public API, developer portal or API documentation on its website.
image: https://verdegoaero.com/wp-content/uploads/share-image_1200x675.jpg
layout: provider
modified: '2026-12-24'
name: VerdeGo Aero
nav: Providers
network: true
overview: 'VerdeGo Aero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Aviation, Electric Aircraft, and Hybrid-Electric Propulsion.


  VerdeGo Aero''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VerdeGo Aero Domain Security
  slug: verdego-aero-domain-security
  summary_line: TLSv1.3
slug: verdego-aero
tags:
- Company
- Aerospace
- Aviation
- Electric Aircraft
- Hybrid-Electric Propulsion
- Defense
website: https://verdegoaero.com/
---
