---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vertix-co/well-known/vertix-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vertix-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/vertix-co/hosts/vertix-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vertix-co-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vertix-co/security/vertix-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertix-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vertix.co/
- group: operate
  title: ''
  type: Support
  url: https://vertix.co/contact-us/
- group: start
  title: ''
  type: GettingStarted
  url: https://vertix.co/about-us/
coverage:
  checked: '2026-10-29'
  detail: The Vertix website provides no public machine‑readable API specification despite probing common OpenAPI, GraphQL, and MCP endpoints.
  evidence:
  - status: 404
    url: https://vertix.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Suppliers of raw materials Suppliers of raw materials for the metallurgy and foundry industries Supplier of intermediate consumable products Including mill scale, various types of white, gray, and ductile iron ingots, alloyed cast irons, and various ferroalloys such as ferromanganese and ferrochrome Suppliers of industrial machinery Including foundry machines, machine tools, and plastic processing machines about Vertix Co Who We Are Global Reach Commitment Let's Build Together Who We Are – The Strength Behind VERTIX Co. Welcome to VERTIX Co., your trusted global partner in sourcing and supplying high-quality raw materials and machinery for the foundry and steel-making industries. With decades of experience in international imports and exports, we have ...
image: https://vertix.co/wp-content/uploads/2025/03/charlota-blunarova-WoST_APfh_U-unsplash-copy.webp
layout: provider
modified: '2026-10-29'
name: VeriTX
nav: Providers
network: true
overview: 'VeriTX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Materials, Foundry, Machinery, and Supply Chain.


  VeriTX''s developer surface includes support, getting-started guide, and 4 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.82
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vertix-co/vertix-co-2026-11-03T145738.png
security:
- kind: authentication
  name: VeriTX Authentication
  slug: vertix-co-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: VeriTX Domain Security
  slug: vertix-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vertix-co
tags:
- Company
- Materials
- Foundry
- Machinery
- Supply Chain
- Metallurgy
website: https://vertix.co/
---
