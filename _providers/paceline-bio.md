---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.paceline.bio
  baseurl_source: declared
  description: REST API for Paceline customers' own scripts and systems (for example a LIMS sync or reporting job). A key created under User settings -> API keys is sent as an Authorization Bearer header and acts as
  name: Paceline API
  slug: paceline-api
- description: Remote Model Context Protocol server (Streamable HTTP) that lets Claude, Claude Code, Codex, Antigravity and other MCP clients query and update a customer's projects, kits, shipments and samples in pl
  name: Paceline MCP Server
  slug: paceline-mcp-server
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/paceline-bio/mcp/paceline-bio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paceline-bio-mcp.yml
- group: design
  href: https://artifacts.apis.io/paceline-bio/rules/paceline-bio-rules.yml
  title: ''
  type: Spectral
  url: rules/paceline-bio-rules.yml
- group: design
  href: https://artifacts.apis.io/paceline-bio/vocabulary/paceline-bio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paceline-bio-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/paceline-bio/authentication/paceline-bio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paceline-bio-authentication.yml
- group: design
  href: https://artifacts.apis.io/paceline-bio/conformance/paceline-bio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paceline-bio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paceline-bio/well-known/paceline-bio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paceline-bio-well-known.yml
- group: other
  href: https://artifacts.apis.io/paceline-bio/hosts/paceline-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paceline-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/paceline-bio/vendors/paceline-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paceline-bio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paceline-bio/security/paceline-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paceline-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paceline.bio/
- group: docs
  title: ''
  type: Documentation
  url: https://help.paceline.bio/
- group: operate
  title: ''
  type: Support
  url: https://help.paceline.bio/
- group: docs
  title: ''
  type: APIReference
  url: https://api.paceline.bio/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://paceline.bio/working-with-paceline/
- group: company
  title: ''
  type: About
  url: https://paceline.bio/about/
- group: company
  title: ''
  type: Newsroom
  url: https://paceline.bio/news/
- group: company
  title: ''
  type: Blog
  url: https://pacelinebio.substack.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paceline.bio/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.paceline.bio/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://paceline.bio/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://paceline.bio/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.paceline.bio/mcp
  - status: 200
    url: https://paceline.bio/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Paceline Bio is a Boulder, Colorado biospecimen management company (Paceline Bio Inc., Y Combinator-backed) that runs collection kits, tissue and fluids processing, ambient-to-cryogenic storage and temperature-controlled shipping of patient-derived biospecimens for biotech, diagnostic and AI/ML teams and for individuals. Customers and their agents submit procedures, track kits, shipments and inventory, and pull chain-of-custody records through the Paceline dashboard, a bearer-key REST API at api.paceline.bio and a remote OAuth-protected MCP server at https://api.paceline.bio/mcp.
image: https://paceline.bio/og-v2.png
layout: provider
mcp_servers:
- description: Paceline's hosted MCP server lets Claude, Claude Code, Codex, Antigravity and other MCP clients ask about projects, shipments, kits and samples in plain language and make updates, acting as the signed
  name: Paceline MCP Server
  slug: paceline-mcp-server
modified: '2026-12-23'
name: Paceline Bio
nav: Providers
network: true
overview: 'Paceline Bio is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Paceline API, and 1 more. Tagged areas include Company, Biotechnology, Biospecimens, Life Sciences, and Laboratory Logistics.


  The Paceline Bio catalog on APIs.io includes 1 Spectral governance ruleset.


  Paceline Bio''s developer surface includes authentication, documentation, support, API reference, getting-started guide, engineering blog, and 15 more developer resources.'
plans:
- name: Paceline Bio Plans Pricing
  plan_count: 0
  slug: paceline-bio-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Paceline Bio Rate Limits
  slug: paceline-bio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Paceline Bio API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: paceline-bio-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 12.1
      score: 20.7
      weight: 0.15
    base: 26.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.43
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 46.5
    discoverability: 70.0
    operational_transparency: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Paceline Bio Authentication
  slug: paceline-bio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Paceline Bio Domain Security
  slug: paceline-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: paceline-bio
tags:
- Company
- Biotechnology
- Biospecimens
- Life Sciences
- Laboratory Logistics
- Sample Management
- MCP
- Healthcare
website: https://paceline.bio/
---
