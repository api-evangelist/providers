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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PropFácil Agentic Access
  operation_count: 1
  slug: propfacil-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL_template: https://api.{host}/v1
  baseurl_source: spec_template
  description: Búsqueda y lectura de propiedades (superficie REST primaria).
  name: PropFácil Properties API
  slug: propfacil-com-properties-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/propfacil-com/capabilities/propfacil-com-capability-edges.yml
  title: PropFácil Business Capability Map
  type: CapabilityMap
  url: capabilities/propfacil-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/propfacil-com/agentic-access/propfacil-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propfacil-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/propfacil-com/rules/propfacil-com-rules.yml
  title: ''
  type: Spectral
  url: rules/propfacil-com-rules.yml
- group: design
  href: https://artifacts.apis.io/propfacil-com/vocabulary/propfacil-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/propfacil-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/propfacil-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/propfacil-com/conformance/propfacil-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propfacil-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/propfacil-com/llms/propfacil-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propfacil-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/propfacil-com/mcp/propfacil-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/propfacil-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/propfacil-com/well-known/propfacil-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propfacil-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/propfacil-com/hosts/propfacil-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propfacil-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propfacil.com/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propfacil.com/privacidad
- group: docs
  title: ''
  type: APIReference
  url: https://propfacil.com/docs
- group: auth
  href: https://artifacts.apis.io/propfacil-com/security/propfacil-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propfacil-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propfacil.com/
created: '2026-11-22'
description: PropFácil is a Mexican online platform that lists houses and apartments for rent and sale across various cities. It provides a searchable catalog of properties, allowing users to filter by location, size, and price. The site also mentions an open inventory protocol for real‑estate data and offers API documentation for developers.
image: https://www.propfacil.com/brand/propfacil-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.propfacil.com requiring OAuth.
  name: PropFácil MCP Server
  slug: propfacil-com-mcp-yml
modified: '2026-11-22'
name: PropFácil
nav: Providers
network: true
overview: 'PropFácil publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Properties API. Tagged areas include Real Estate, Marketplace, Rentals, and Sales.


  The PropFácil catalog on APIs.io includes 1 Spectral governance ruleset.


  PropFácil''s developer surface includes API reference and 14 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: PropFácil API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: propfacil-com-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.99
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 42.7
    developer_ergonomics: 8.7
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: PropFácil Domain Security
  slug: propfacil-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: search-and-publish
  slug: propfacil-com-search-and-publish
  url: https://artifacts.apis.io/propfacil-com/skills/propfacil-com-search-and-publish.md
slug: propfacil-com
tags:
- Real Estate
- Marketplace
- Rentals
- Sales
website: https://propfacil.com/
---
