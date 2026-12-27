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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free tariff lookup, denied‑party screening, and export data tools via MCP.
  name: Fromerica API
  slug: fromerica-api
- description: 'Fromerica API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Fromerica API
  slug: fromerica-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/fromerica-com/rules/fromerica-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fromerica-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fromerica-com/vocabulary/fromerica-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fromerica-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fromerica-com/conformance/fromerica-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fromerica-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fromerica-com/llms/fromerica-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fromerica-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fromerica-com/mcp/fromerica-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fromerica-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fromerica-com/well-known/fromerica-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fromerica-com-security.txt
- group: agent
  href: https://artifacts.apis.io/fromerica-com/well-known/fromerica-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fromerica-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fromerica-com/hosts/fromerica-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fromerica-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.fromerica.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fromerica.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fromerica.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.fromerica.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.fromerica.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fromerica.com/developers
- group: company
  title: ''
  type: Blog
  url: https://www.fromerica.com/blog
- group: auth
  href: https://artifacts.apis.io/fromerica-com/security/fromerica-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fromerica-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fromerica.com/
coverage:
  checked: '2026-11-08'
  detail: Provider only offers MCP JSON-RPC tools list without an OpenAPI spec.
  evidence:
  - status: 405
    url: https://api.fromerica.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Fromerica is a B2B marketplace connecting U.S. manufacturers and exporters with importers worldwide. It offers free US tariff (HTS) lookup, denied‑party screening tools, and a quote request system. Importers can search a map of active exporters, compare profiles, and contact them directly. Exporters list their companies for free on a Basic plan or subscribe to Pro for top placement and additional tools. The platform emphasizes direct trade, transparency, and supporting American-made products.
image: https://www.fromerica.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.fromerica.com.
  name: Fromerica MCP Server
  slug: fromerica-com-mcp-yml
modified: '2026-11-08'
name: Fromerica
nav: Providers
network: true
overview: 'Fromerica is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, B2B, Manufacturing, Export, and Import.


  The Fromerica catalog on APIs.io includes 1 Spectral governance ruleset.


  Fromerica''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Fromerica API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: fromerica-com-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 25.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.43
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 20.9
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fromerica-com/fromerica-com-2026-12-08T210856.png
security:
- kind: domain-security
  name: Fromerica Domain Security
  slug: fromerica-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fromerica-com
tags:
- Marketplace
- B2B
- Manufacturing
- Export
- Import
website: https://fromerica.com/
---
