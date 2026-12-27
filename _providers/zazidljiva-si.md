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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: platform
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
    reversibility_documented: na
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Zazidljiva.si Agentic Access
  operation_count: 6
  slug: zazidljiva-si-agentic-access
  summary_line: 6 operations
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/zazidljiva-si/agentic-access/zazidljiva-si-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zazidljiva-si-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zazidljiva-si/rules/zazidljiva-si-rules.yml
  title: ''
  type: Spectral
  url: rules/zazidljiva-si-rules.yml
- group: design
  href: https://artifacts.apis.io/zazidljiva-si/errors/zazidljiva-si-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zazidljiva-si-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zazidljiva-si/conformance/zazidljiva-si-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zazidljiva-si-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zazidljiva-si/llms/zazidljiva-si-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zazidljiva-si-llms.txt
- group: agent
  href: https://artifacts.apis.io/zazidljiva-si/mcp/zazidljiva-si-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zazidljiva-si-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zazidljiva-si/well-known/zazidljiva-si-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zazidljiva-si-well-known.yml
- group: other
  href: https://artifacts.apis.io/zazidljiva-si/hosts/zazidljiva-si-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zazidljiva-si-hosts.yml
- group: auth
  href: https://artifacts.apis.io/zazidljiva-si/security/zazidljiva-si-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zazidljiva-si-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zazidljiva.si/
created: '2026-11-29'
description: Zazidljiva.si is a specialized online marketplace for buying, selling, and advertising building plots (zazidljive parcele) across Slovenia. It connects private sellers directly with interested buyers, offering free listings without intermediaries, and provides tools such as price calculators, advice, and regional tax information. The platform aggregates real‑time offers and demands, enabling users to discover opportunities before they appear on larger real‑estate portals.
image: https://zazidljiva.si/wp-content/themes/zazidljiva/assets/landscape.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at zazidljiva.si.
  name: Zazidljiva.si MCP Server
  slug: zazidljiva-si-mcp-yml
modified: '2026-11-29'
name: Zazidljiva.si
nav: Providers
network: true
overview: 'Zazidljiva.si is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Marketplace, Slovenia, Property, and Free Listings.


  The Zazidljiva.si catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Zazidljiva.si API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: zazidljiva-si-rules
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 9.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 2.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - slovenia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Zazidljiva.si Domain Security
  slug: zazidljiva-si-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zazidljiva-si
tags:
- Real Estate
- Marketplace
- Slovenia
- Property
- Free Listings
website: https://zazidljiva.si/
---
