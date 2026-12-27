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
    operation_distinctiveness: na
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
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Restplass Agentic Access
  operation_count: 1
  slug: restplass-no-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://www.restplass.no/services/charter/api_search
  baseurl_source: declared
  description: The Services API from Restplass — 1 operation(s) for services.
  name: Restplass Services API
  slug: restplass-no-services-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/restplass-no/capabilities/restplass-no-capability-edges.yml
  title: Restplass Business Capability Map
  type: CapabilityMap
  url: capabilities/restplass-no-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/restplass-no/agentic-access/restplass-no-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/restplass-no-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/restplass-no/rules/restplass-no-rules.yml
  title: ''
  type: Spectral
  url: rules/restplass-no-rules.yml
- group: agent
  href: https://artifacts.apis.io/restplass-no/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/restplass-no/errors/restplass-no-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/restplass-no-problem-types.yml
- group: design
  href: https://artifacts.apis.io/restplass-no/conformance/restplass-no-conformance.yml
  title: ''
  type: Conformance
  url: conformance/restplass-no-conformance.yml
- group: agent
  href: https://artifacts.apis.io/restplass-no/llms/restplass-no-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/restplass-no-llms.txt
- group: build
  href: https://artifacts.apis.io/restplass-no/mcp/restplass-no-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/restplass-no-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/restplass-no/mcp/restplass-no-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/restplass-no-mcp.yml
- group: other
  href: https://artifacts.apis.io/restplass-no/hosts/restplass-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/restplass-no-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.restplass.no/artikler/personvern
- group: auth
  href: https://artifacts.apis.io/restplass-no/security/restplass-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restplass-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://restplass.no/
created: '2026-11-23'
description: Restplass is Norway’s largest marketplace for charter and package travel, offering a wide selection of rest places, charter trips, flights, city breaks, hotels and car rentals. The platform connects travelers with trusted providers, ensuring competitive prices and a safe booking experience. It serves both domestic and international destinations, providing detailed guides, travel tips, and a user-friendly search interface to plan vacations efficiently.
layout: provider
mcp_servers:
- description: Remote MCP server at www.restplass.no.
  name: Restplass MCP Server
  slug: restplass-no-mcp-yml
modified: '2026-11-23'
name: Restplass
nav: Providers
network: true
overview: 'Restplass publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Services API. Tagged areas include Travel, Marketplace, Norway, Charter, and Package Travel.


  The Restplass catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Restplass API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: restplass-no-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 27.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.32
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 1.7
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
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
  previous_composite: 26.3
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
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Restplass Domain Security
  slug: restplass-no-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: search
  slug: restplass-no-search
  url: https://artifacts.apis.io/restplass-no/skills/restplass-no-search.md
slug: restplass-no
tags:
- Travel
- Marketplace
- Norway
- Charter
- Package Travel
website: https://restplass.no/
---
