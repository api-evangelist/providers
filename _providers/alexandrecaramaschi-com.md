---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Brasil GEO Agentic Access
  operation_count: 2
  slug: alexandrecaramaschi-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://alexandrecaramaschi.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from Brasil GEO — 1 operation(s) for mcp.
  name: Brasil GEO MCP API
  slug: alexandrecaramaschi-com-mcp-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/alexandrecaramaschi-com/capabilities/alexandrecaramaschi-com-capability-edges.yml
  title: Brasil GEO Business Capability Map
  type: CapabilityMap
  url: capabilities/alexandrecaramaschi-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/alexandrecaramaschi-com/vocabulary/alexandrecaramaschi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alexandrecaramaschi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/alexandrecaramaschi-com/data-model/alexandrecaramaschi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alexandrecaramaschi-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/alexandrecaramaschi-com/agentic-access/alexandrecaramaschi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alexandrecaramaschi-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/alexandrecaramaschi-com/rules/alexandrecaramaschi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/alexandrecaramaschi-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/alexandrecaramaschi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/alexandrecaramaschi-com/security/alexandrecaramaschi-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/alexandrecaramaschi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alexandrecaramaschi-com/authentication/alexandrecaramaschi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alexandrecaramaschi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alexandrecaramaschi-com/scopes/alexandrecaramaschi-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alexandrecaramaschi-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/alexandrecaramaschi-com/errors/alexandrecaramaschi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alexandrecaramaschi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alexandrecaramaschi-com/conformance/alexandrecaramaschi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alexandrecaramaschi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alexandrecaramaschi-com/llms/alexandrecaramaschi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alexandrecaramaschi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/alexandrecaramaschi-com/a2a/alexandrecaramaschi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/alexandrecaramaschi-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/alexandrecaramaschi-com/mcp/alexandrecaramaschi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/alexandrecaramaschi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alexandrecaramaschi-com/mcp/alexandrecaramaschi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alexandrecaramaschi-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/alexandrecaramaschi-com/well-known/alexandrecaramaschi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alexandrecaramaschi-com-security.txt
- group: agent
  href: https://artifacts.apis.io/alexandrecaramaschi-com/well-known/alexandrecaramaschi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alexandrecaramaschi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/alexandrecaramaschi-com/hosts/alexandrecaramaschi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alexandrecaramaschi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/alexandrecaramaschi-com/vendors/alexandrecaramaschi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alexandrecaramaschi-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://alexandrecaramaschi.com/educacao/conceitos/webhook
- group: build
  title: ''
  type: SDKs
  url: https://alexandrecaramaschi.com/educacao/conceitos/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alexandrecaramaschi.com/educacao/conceitos/privacy-sandbox
- group: company
  title: ''
  type: Newsroom
  url: https://alexandrecaramaschi.com/media/sobre-alexandre/2026-07-14-alexandre-deck.pdf?download=1
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alexandrebrt14-sys
- group: operate
  title: ''
  type: ChangeLog
  url: https://alexandrecaramaschi.com/educacao/conceitos/changelog
- group: auth
  href: https://artifacts.apis.io/alexandrecaramaschi-com/security/alexandrecaramaschi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alexandrecaramaschi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alexandrecaramaschi-com/security/alexandrecaramaschi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alexandrecaramaschi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alexandrecaramaschi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://alexandrecaramaschi.com/conteudos
- group: company
  title: ''
  type: Blog
  url: https://alexandrecaramaschi.com/conteudos
- group: operate
  title: ''
  type: Roadmap
  url: https://alexandrecaramaschi.com/roadmap
- group: start
  title: ''
  type: GettingStarted
  url: https://alexandrecaramaschi.com/conteudos
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://alexandrecaramaschi.com/.well-known/agent-skills/index.json
created: '2026-11-01'
description: 'Brasil GEO é a primeira consultoria brasileira de Generative Engine Optimization (GEO), fundada por Alexandre Caramaschi. Sua marca citada pela IA. Brasil GEO: a consultoria de GEO de Alexandre Caramaschi.'
image: https://alexandrecaramaschi.com/apple-touch-icon.png
json_schemas:
- name: LegacyRequest
  property_count: 0
  slug: alexandrecaramaschi-com-legacy-request
- name: RpcRequest
  property_count: 0
  slug: alexandrecaramaschi-com-rpc-request
layout: provider
mcp_servers:
- description: Remote MCP server at alexandrecaramaschi.com.
  name: Brasil GEO MCP Server
  slug: alexandrecaramaschi-com-mcp-yml
modified: '2026-11-01'
name: Brasil GEO
nav: Providers
network: true
overview: 'Brasil GEO publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: MCP API. Tagged areas include Consulting, Generative Engine Optimization, Artificial Intelligence, SEO, and Brazil.


  The Brasil GEO catalog on APIs.io includes 1 Spectral governance ruleset.


  Brasil GEO''s developer surface includes authentication, changelog, documentation, engineering blog, getting-started guide, and 28 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Brasil GEO API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: alexandrecaramaschi-com-rules
scopes:
- name: Brasil GEO Scopes
  scope_count: 1
  slug: alexandrecaramaschi-com-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.14
      facet: regulatory
      mean: 15.1
      score: 36.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.15
  coverage:
    artifact_dirs: 31
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 51.3
    developer_ergonomics: 48.1
    discoverability: 86.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alexandrecaramaschi-com/alexandrecaramaschi-com-2026-12-08T191902.png
security:
- kind: authentication
  name: Brasil GEO Authentication
  slug: alexandrecaramaschi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Brasil GEO Domain Security
  slug: alexandrecaramaschi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Brasil GEO Vulnerability Disclosure
  slug: alexandrecaramaschi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: call-mcp-tool
  slug: alexandrecaramaschi-com-call-tool
  url: https://artifacts.apis.io/alexandrecaramaschi-com/skills/alexandrecaramaschi-com-call-tool.md
- name: discover-public-tools
  slug: alexandrecaramaschi-com-discover-tools
  url: https://artifacts.apis.io/alexandrecaramaschi-com/skills/alexandrecaramaschi-com-discover-tools.md
slug: alexandrecaramaschi-com
tags:
- Consulting
- Generative Engine Optimization
- Artificial Intelligence
- SEO
- Brazil
website: https://alexandrecaramaschi.com/
---
