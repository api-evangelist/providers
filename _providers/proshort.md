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
  href: https://artifacts.apis.io/proshort/hosts/proshort-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proshort-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proshort.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.proshort.com/blog/know-everything-about-shop-press-bending-brake/
- group: auth
  href: https://artifacts.apis.io/proshort/security/proshort-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proshort-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.proshort.com/
coverage:
  checked: '2026-12-20'
  detail: Proshort provides manufacturing services and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.proshort.com/
  reason: not-a-software-company
  state: none
created: '2026-12-20'
description: Proshort Stamping Services Inc., founded in August 1993, provides custom stamping, laser cutting, water‑jet cutting, forming, drilling, milling, welding, and finishing services. The company serves a wide range of industries with precision metal parts, offering design assistance, rapid prototyping, and high‑volume production. Based in the United States, Proshort emphasizes quality, on‑time delivery, and a collaborative approach to meet customer engineering needs.
image: http://www.proshort.com/wp-content/themes/proshort/assets/images/slide-1.jpg
layout: provider
modified: '2026-12-20'
name: Proshort
nav: Providers
network: true
overview: 'Proshort is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Metalworking, Laser Cutting, Stamping, and Custom Parts.


  Proshort''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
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
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Proshort Domain Security
  slug: proshort-domain-security
  summary_line: TLSv1.3
slug: proshort
tags:
- Manufacturing
- Metalworking
- Laser Cutting
- Stamping
- Custom Parts
website: https://www.proshort.com/
---
