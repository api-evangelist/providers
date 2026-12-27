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
  href: https://artifacts.apis.io/trilight/hosts/trilight-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trilight-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.trilight.net/
- group: company
  title: ''
  type: Newsroom
  url: https://trilight.net/category/news/
- group: auth
  href: https://artifacts.apis.io/trilight/security/trilight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trilight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trilight.net
- group: company
  title: ''
  type: AboutUs
  url: https://trilight.net/about-us/
- group: operate
  title: ''
  type: ContactUs
  url: https://trilight.net/contact-us/
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known hosts.
  evidence:
  - status: 404
    url: https://api.trilight.net/openapi.json
  - status: 404
    url: https://trilight.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Trilight is a fiber broadband, TV, and voice service provider offering high‑speed internet up to 8 GIG, robust television packages, and reliable voice solutions for residential and business customers. Based in Tennessee, Trilight builds a state‑of‑the‑art fiber network serving communities with fast, reliable connectivity and a focus on customer service and community involvement.
image: https://trilight.net/wp-content/uploads/2026/12/Trilight_2026_TrilightMobileNewPromo_Websitegraphics_v1_150ppi-1.png
layout: provider
modified: '2026-12-23'
name: Trilight
nav: Providers
network: true
overview: 'Trilight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Broadband, Mobile, Voice, TV, and Telecommunications.


  Trilight''s developer surface includes support and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 20.4
      score: 2.9
      weight: 0.15
    base: 5.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.32
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trilight Domain Security
  slug: trilight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trilight
tags:
- Broadband
- Mobile
- Voice
- TV
- Telecommunications
- Residential
- Business
website: https://trilight.net
---
