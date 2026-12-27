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
  name: afbudsrejser.dk Agentic Access
  operation_count: 1
  slug: afbudsrejser-dk-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Search for available package trips including flights and accommodation departing from Denmark, returning current prices, availability, hotel info and booking links.
  name: afbudsrejser.dk API
  slug: afbudsrejser-dk-api
- baseURL: https://www.afbudsrejser.dk/services/charter/api_search
  baseurl_source: declared
  description: The Services API from afbudsrejser.dk — 1 operation(s) for services.
  name: afbudsrejser.dk Services API
  slug: afbudsrejser-dk-services-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/afbudsrejser-dk/capabilities/afbudsrejser-dk-capability-edges.yml
  title: afbudsrejser.dk Business Capability Map
  type: CapabilityMap
  url: capabilities/afbudsrejser-dk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/afbudsrejser-dk/agentic-access/afbudsrejser-dk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/afbudsrejser-dk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/afbudsrejser-dk/rules/afbudsrejser-dk-rules.yml
  title: ''
  type: Spectral
  url: rules/afbudsrejser-dk-rules.yml
- group: agent
  href: https://artifacts.apis.io/afbudsrejser-dk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/afbudsrejser-dk/errors/afbudsrejser-dk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/afbudsrejser-dk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/afbudsrejser-dk/conformance/afbudsrejser-dk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/afbudsrejser-dk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/afbudsrejser-dk/llms/afbudsrejser-dk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/afbudsrejser-dk-llms.txt
- group: build
  href: https://artifacts.apis.io/afbudsrejser-dk/mcp/afbudsrejser-dk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/afbudsrejser-dk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/afbudsrejser-dk/mcp/afbudsrejser-dk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/afbudsrejser-dk-mcp.yml
- group: other
  href: https://artifacts.apis.io/afbudsrejser-dk/hosts/afbudsrejser-dk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/afbudsrejser-dk-hosts.yml
- group: auth
  href: https://artifacts.apis.io/afbudsrejser-dk/security/afbudsrejser-dk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afbudsrejser-dk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://afbudsrejser.dk/
coverage:
  checked: '2026-11-01'
  detail: Provider's website hosts OpenAPI files but they describe a different product (Reisegiganten) not afbudsrejser.dk.
  evidence:
  - status: 200
    url: https://www.afbudsrejser.dk/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Afbudsrejser.dk is a Danish online marketplace that allows users to compare and book charter and package trips, flights, and hotels in one place. It aggregates offers from major travel operators, providing a convenient platform for finding charter flights, package holidays, and hotel accommodations across Denmark and beyond.
layout: provider
mcp_servers:
- description: Remote MCP server at www.afbudsrejser.dk.
  name: afbudsrejser.dk MCP Server
  slug: afbudsrejser-dk-mcp-yml
modified: '2026-10-31'
name: afbudsrejser.dk
nav: Providers
network: true
overview: 'afbudsrejser.dk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Services API, and 1 more. Tagged areas include Travel, Marketplace, Denmark, Charter, and Packages.


  The afbudsrejser.dk catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: afbudsrejser.dk API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: afbudsrejser-dk-rules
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
    artifact_dirs: 17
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
    - denmark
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
screenshot: https://apis.io/screenshots/afbudsrejser-dk/afbudsrejser-dk-2026-12-08T091423.png
security:
- kind: domain-security
  name: afbudsrejser.dk Domain Security
  slug: afbudsrejser-dk-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: holiday-search
  slug: afbudsrejser-dk-holiday-search
  url: https://artifacts.apis.io/afbudsrejser-dk/skills/afbudsrejser-dk-holiday-search.md
slug: afbudsrejser-dk
tags:
- Travel
- Marketplace
- Denmark
- Charter
- Packages
website: https://afbudsrejser.dk/
---
