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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sistaminuten Agentic Access
  operation_count: 2
  slug: sistaminuten-se-agentic-access
  summary_line: 2 operations
api_count: 2
apis:
- baseURL: https://www.sistaminuten.se/services/flights/api_search
  baseurl_source: declared
  description: The Services API from Sistaminuten — 2 operation(s) for services.
  name: Sistaminuten Services API
  slug: sistaminuten-se-services-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/sistaminuten-se/capabilities/sistaminuten-se-capability-edges.yml
  title: Sistaminuten Business Capability Map
  type: CapabilityMap
  url: capabilities/sistaminuten-se-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sistaminuten-se/agentic-access/sistaminuten-se-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sistaminuten-se-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sistaminuten-se/rules/sistaminuten-se-rules.yml
  title: ''
  type: Spectral
  url: rules/sistaminuten-se-rules.yml
- group: agent
  href: https://artifacts.apis.io/sistaminuten-se/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sistaminuten-se/errors/sistaminuten-se-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sistaminuten-se-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sistaminuten-se/conformance/sistaminuten-se-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sistaminuten-se-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sistaminuten-se/llms/sistaminuten-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sistaminuten-se-llms.txt
- group: agent
  href: https://artifacts.apis.io/sistaminuten-se/mcp/sistaminuten-se-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sistaminuten-se-mcp.yml
- group: other
  href: https://artifacts.apis.io/sistaminuten-se/hosts/sistaminuten-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sistaminuten-se-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sistaminuten-se/security/sistaminuten-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sistaminuten-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sistaminuten.se/
created: '2026-11-25'
description: Sistaminuten.se is Sweden’s largest marketplace for holiday travel, offering a safe and comprehensive platform to find last‑minute trips, charter flights, and package holidays. The site aggregates millions of offers from major tour operators, providing smart filters for price, destination, travel dates, and accommodation standards, ensuring travelers can easily compare and book the best deals. It complies with Swedish travel regulations and guarantees bookings through reputable providers.
layout: provider
mcp_servers:
- description: Remote MCP server at www.sistaminuten.se.
  name: Sistaminuten MCP Server
  slug: sistaminuten-se-mcp-yml
modified: '2026-11-25'
name: Sistaminuten
nav: Providers
network: true
overview: 'Sistaminuten publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Services API. Tagged areas include Travel, Marketplace, Sweden, Holiday, and Last Minute.


  The Sistaminuten catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Sistaminuten API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: sistaminuten-se-rules
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 22.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.44
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 1.7
    discoverability: 63.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Sistaminuten Domain Security
  slug: sistaminuten-se-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: holiday-search
  slug: sistaminuten-se-holiday-search
  url: https://artifacts.apis.io/sistaminuten-se/skills/sistaminuten-se-holiday-search.md
slug: sistaminuten-se
tags:
- Travel
- Marketplace
- Sweden
- Holiday
- Last Minute
website: https://sistaminuten.se/
---
