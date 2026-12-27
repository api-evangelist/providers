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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: KUON GEO Agentic Access
  operation_count: 5
  slug: kuongeo-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://kuongeo.com
  baseurl_source: declared
  description: The Answer API from KUON GEO — 1 operation(s) for answer.
  name: KUON GEO Answer API
  slug: kuongeo-com-answer-api
- baseURL: https://kuongeo.com
  baseurl_source: declared
  description: The Here API from KUON GEO — 1 operation(s) for here.
  name: KUON GEO Here API
  slug: kuongeo-com-here-api
- baseURL: https://kuongeo.com
  baseurl_source: declared
  description: The Next API from KUON GEO — 2 operation(s) for next.
  name: KUON GEO Next API
  slug: kuongeo-com-next-api
- baseURL: https://kuongeo.com
  baseurl_source: declared
  description: The Quakes API from KUON GEO — 1 operation(s) for quakes.
  name: KUON GEO Quakes API
  slug: kuongeo-com-quakes-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/kuongeo-com/capabilities/kuongeo-com-capability-edges.yml
  title: KUON GEO Business Capability Map
  type: CapabilityMap
  url: capabilities/kuongeo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kuongeo-com/agentic-access/kuongeo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kuongeo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kuongeo-com/rules/kuongeo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kuongeo-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/kuongeo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kuongeo-com/errors/kuongeo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kuongeo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kuongeo-com/conformance/kuongeo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kuongeo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kuongeo-com/llms/kuongeo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kuongeo-com-llms.txt
- group: build
  href: https://artifacts.apis.io/kuongeo-com/mcp/kuongeo-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kuongeo-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kuongeo-com/mcp/kuongeo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kuongeo-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/kuongeo-com/hosts/kuongeo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kuongeo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kuongeo-com/vendors/kuongeo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kuongeo-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kotaro-Studio
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kuongeo.com/developers
- group: auth
  href: https://artifacts.apis.io/kuongeo-com/security/kuongeo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kuongeo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kuongeo.com/
created: '2026-11-14'
description: KUON GEO is a Japanese GNSS/RTK positioning platform that provides open access to community base‑station data, weather and space‑weather observations, and a suite of mapping tools. Founded in 2026 by Kuon R&D, it records and preserves observations with full provenance since 3 July 2026, offering free datasets via its archive and APIs for developers worldwide.
image: https://kuongeo.com/images/hero-earth-1600.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at kuongeo.com.
  name: KUON GEO MCP Server
  slug: kuongeo-com-mcp-yml
modified: '2026-11-14'
name: KUON GEO
nav: Providers
network: true
overview: 'KUON GEO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Answer API, Here API, Next API, and 1 more. Tagged areas include GNSS, RTK, Positioning, Mapping, and Open Data.


  The KUON GEO catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: KUON GEO API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: kuongeo-com-rules
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 13.3
      score: 4.6
      weight: 0.15
    base: 23.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.38
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 44.7
    developer_ergonomics: 11.0
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kuongeo-com/kuongeo-com-2026-12-08T223614.png
security:
- kind: domain-security
  name: KUON GEO Domain Security
  slug: kuongeo-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: kuongeo-com-main
  slug: kuongeo-com-main
  url: https://artifacts.apis.io/kuongeo-com/skills/kuongeo-com-main.md
slug: kuongeo-com
tags:
- GNSS
- RTK
- Positioning
- Mapping
- Open Data
- Company
website: https://kuongeo.com/
---
