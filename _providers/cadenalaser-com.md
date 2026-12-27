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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cadena Láser Agentic Access
  operation_count: 3
  slug: cadenalaser-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://cadenalaser.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Noticias API from Cadena Láser — 2 operation(s) for noticias.
  name: Cadena Láser Noticias API
  slug: cadenalaser-com-noticias-api
- baseURL: https://cadenalaser.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Radios API from Cadena Láser — 1 operation(s) for radios.
  name: Cadena Láser Radios API
  slug: cadenalaser-com-radios-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/cadenalaser-com/capabilities/cadenalaser-com-capability-edges.yml
  title: Cadena Láser Business Capability Map
  type: CapabilityMap
  url: capabilities/cadenalaser-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cadenalaser-com/agentic-access/cadenalaser-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cadenalaser-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cadenalaser-com/rules/cadenalaser-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cadenalaser-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/cadenalaser-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cadenalaser-com/errors/cadenalaser-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cadenalaser-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cadenalaser-com/conformance/cadenalaser-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cadenalaser-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cadenalaser-com/llms/cadenalaser-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cadenalaser-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cadenalaser-com/mcp/cadenalaser-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cadenalaser-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cadenalaser-com/well-known/cadenalaser-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cadenalaser-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cadenalaser-com/hosts/cadenalaser-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cadenalaser-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cadenalaser-com/security/cadenalaser-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cadenalaser-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cadenalaser.com/
created: '2026-11-03'
description: Cadena Láser is a regional news and live radio platform serving Río Tercero, Córdoba, offering up-to-date weather, currency rates, and live streaming of local radio stations. The site provides a wide range of news categories including local, regional, national, sports, politics, economy, technology, culture, and tourism, along with live radio broadcasts and community updates.
image: https://cadenalaser.com/opengraph-image?94ced753971c1c1e
layout: provider
mcp_servers:
- description: Remote MCP server at cadenalaser.com.
  name: Cadena Láser MCP Server
  slug: cadenalaser-com-mcp-yml
modified: '2026-11-03'
name: Cadena Láser
nav: Providers
network: true
overview: 'Cadena Láser publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Noticias API and Radios API. Tagged areas include Media, News, Radio, Córdoba, and Argentina.


  The Cadena Láser catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Cadena Láser API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: cadenalaser-com-rules
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 23.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.79
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 1.7
    discoverability: 85.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Cadena Láser Domain Security
  slug: cadenalaser-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: news
  slug: cadenalaser-com-news
  url: https://artifacts.apis.io/cadenalaser-com/skills/cadenalaser-com-news.md
slug: cadenalaser-com
tags:
- Media
- News
- Radio
- Córdoba
- Argentina
website: https://cadenalaser.com/
---
