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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/enerjazz/llms/enerjazz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enerjazz-llms.txt
- group: agent
  href: https://artifacts.apis.io/enerjazz/mcp/enerjazz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/enerjazz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/enerjazz/well-known/enerjazz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enerjazz-well-known.yml
- group: other
  href: https://artifacts.apis.io/enerjazz/hosts/enerjazz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enerjazz-hosts.yml
- group: other
  href: https://artifacts.apis.io/enerjazz/vendors/enerjazz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enerjazz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/enerjazz/security/enerjazz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enerjazz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enerjazz.tech/
created: '2026-12-15'
description: Enerjazz (operated by Nola Tech Private Limited, Noida, Uttar Pradesh, India) is building a lithium-ion battery swapping network, likened to gasoline stations, for commercial electric vehicles in India such as e-rickshaws and delivery fleets, backed by patent-pending battery technology. Its site also lists first- and last-mile e-commerce delivery services for fleets, and says the company received a European Union grant and Y Combinator funding. The company publishes no public API, developer portal or API documentation; its website is a single marketing page with a contact form.
image: https://static.wixstatic.com/media/49d452_63c3c40b0ded4e93b3910c85c5eb2764~mv2.jpg
layout: provider
mcp_servers:
- description: 'Hosted MCP server advertised in the enerjazz.tech llms.txt. It is the generic Wix site MCP (serverInfo: Site Visitor Assistant for site "Enerjazz"), provided by the Wix hosting platform for every Wix '
  name: Enerjazz Site MCP (Wix Site Visitor Assistant)
  slug: enerjazz-site-mcp-wix-site-visitor-assistant
modified: '2026-12-15'
name: Enerjazz
nav: Providers
network: true
overview: Enerjazz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Battery Swapping, Lithium-Ion Batteries, and Energy Storage.
random_paper: 33
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 13.2
      score: 2.3
      weight: 0.15
    base: 6.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enerjazz Domain Security
  slug: enerjazz-domain-security
  summary_line: TLSv1.3 · HSTS
slug: enerjazz
tags:
- Company
- Electric Vehicles
- Battery Swapping
- Lithium-Ion Batteries
- Energy Storage
- India
website: https://www.enerjazz.tech/
---
