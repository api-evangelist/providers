---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Hlido Agentic Access
  operation_count: 11
  slug: hlido-eu-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://hlido.eu/v1
  baseurl_source: declared
  description: Read-only access to the canonical review corpus.
  name: Hlido Directory API
  slug: hlido-eu-directory-api
- baseURL: https://hlido.eu/v1
  baseurl_source: declared
  description: 'Public registry of agent failures (Wave 4 PR #44).'
  name: Hlido Incidents API
  slug: hlido-eu-incidents-api
- baseURL: https://hlido.eu/v1
  baseurl_source: declared
  description: Health, quota, and aggregate stats.
  name: Hlido Ops API
  slug: hlido-eu-ops-api
- baseURL: https://hlido.eu/v1
  baseurl_source: declared
  description: Constraint-driven shortlist of reviewed agents.
  name: Hlido Recommendations API
  slug: hlido-eu-recommendations-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/hlido-eu/agentic-access/hlido-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hlido-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hlido-eu/rules/hlido-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/hlido-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/hlido-eu/json-ld/hlido-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hlido-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/hlido-eu/vocabulary/hlido-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hlido-eu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hlido-eu/data-model/hlido-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hlido-eu-data-model.yml
- group: build
  href: https://artifacts.apis.io/hlido-eu/cli/hlido-eu-cli.yml
  title: ''
  type: CLI
  url: cli/hlido-eu-cli.yml
- group: operate
  href: https://artifacts.apis.io/hlido-eu/changelog/hlido-eu-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hlido-eu-changelog.yml
- group: design
  href: https://artifacts.apis.io/hlido-eu/errors/hlido-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hlido-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hlido-eu/conformance/hlido-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hlido-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hlido-eu/llms/hlido-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hlido-eu-llms.txt
- group: other
  href: https://artifacts.apis.io/hlido-eu/a2a/hlido-eu-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hlido-eu-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hlido-eu/mcp/hlido-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hlido-eu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hlido-eu/well-known/hlido-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hlido-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/hlido-eu/hosts/hlido-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hlido-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/hlido-eu/vendors/hlido-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hlido-eu-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://hlido.eu/trust/
- group: start
  title: ''
  type: Sandbox
  url: https://hlido.eu/mcp-docs/playground/
- group: start
  title: ''
  type: Login
  url: https://hlido.eu/login/
- group: docs
  title: ''
  type: Documentation
  url: https://hlido.eu/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hlido.eu/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://hlido.eu/changelog/
- group: company
  title: ''
  type: Blog
  url: https://hlido.eu/blog/art50-marking-gap/
- group: auth
  href: https://artifacts.apis.io/hlido-eu/authentication/hlido-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hlido-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hlido-eu/security/hlido-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hlido-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hlido.eu/
- group: start
  title: ''
  type: GettingStarted
  url: https://hlido.eu/about/
- group: operate
  title: ''
  type: Support
  url: https://hlido.eu/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hlido.eu/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hlido.eu/legal/privacy.html
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hlido.eu/.well-known/agent-skills/index.json
created: '2026-11-11'
description: Hlido s.r.o., based in Prague, Czech Republic, provides satellite‑derived Earth‑observation data and AI‑driven automation solutions for infrastructure, insurance, banking and other businesses. The company offers ground‑movement screening, landslide risk analysis, and custom AI services, operating across the EU and internationally with a focus on independent AI review and partner‑delivered projects.
image: https://hlido.eu/assets/space/country.jpg
json_schemas:
- name: AgentDetail
  property_count: 10
  slug: hlido-eu-agent-detail
- name: IncidentSubmitRequest
  property_count: 8
  slug: hlido-eu-incident-submit-request
- name: RecommendRequest
  property_count: 3
  slug: hlido-eu-recommend-request
- name: RecommendResponse
  property_count: 5
  slug: hlido-eu-recommend-response
- name: StatsPublicResponse
  property_count: 5
  slug: hlido-eu-stats-public-response
- name: UsageResponse
  property_count: 6
  slug: hlido-eu-usage-response
jsonld:
- class_count: 15
  name: Hlido Eu Context
  property_count: 44
  slug: hlido-eu-context
layout: provider
mcp_servers:
- description: Remote MCP server at hlido.eu.
  name: Hlido MCP Server
  slug: hlido-eu-mcp-yml
modified: '2026-11-11'
name: Hlido
nav: Providers
network: true
overview: 'Hlido publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Directory API, Incidents API, Ops API, and 1 more. Tagged areas include Satellite, Artificial Intelligence, Earth Observation, Czech, and Startups.


  The Hlido catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hlido''s developer surface includes CLI, changelog, sandbox, documentation, engineering blog, authentication, getting-started guide, and 23 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Hlido API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: hlido-eu-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.85
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 71.4
    discoverability: 85.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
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
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hlido-eu/hlido-eu-2026-12-08T214818.png
security:
- kind: authentication
  name: Hlido Authentication
  slug: hlido-eu-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hlido Domain Security
  slug: hlido-eu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hlido-eu
tags:
- Satellite
- Artificial Intelligence
- Earth Observation
- Czech
- Startups
website: https://hlido.eu/
---
