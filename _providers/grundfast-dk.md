---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST over Datafordeler — BBR ejendom (BFE-keyed), Matriklen, DAGI, DHM, Stednavne, DAR address resolution, and CVR company lookup; translated kodelister, WGS84 geometry, and a property-keyed batch.
  name: Grundfast API
  slug: grundfast-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/grundfast-dk/rules/grundfast-dk-rules.yml
  title: ''
  type: Spectral
  url: rules/grundfast-dk-rules.yml
- group: design
  href: https://artifacts.apis.io/grundfast-dk/json-ld/grundfast-dk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grundfast-dk-context.jsonld
- group: design
  href: https://artifacts.apis.io/grundfast-dk/vocabulary/grundfast-dk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grundfast-dk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/grundfast-dk/conformance/grundfast-dk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grundfast-dk-conformance.yml
- group: operate
  href: https://artifacts.apis.io/grundfast-dk/rate-limits/grundfast-dk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grundfast-dk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grundfast-dk/plans/grundfast-dk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grundfast-dk-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/grundfast-dk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/grundfast-dk/data-model/grundfast-dk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grundfast-dk-data-model.yml
- group: start
  href: https://artifacts.apis.io/grundfast-dk/sandbox/grundfast-dk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/grundfast-dk-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/grundfast-dk/security/grundfast-dk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/grundfast-dk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/grundfast-dk/authentication/grundfast-dk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grundfast-dk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/grundfast-dk/scopes/grundfast-dk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/grundfast-dk-scopes.yml
- group: design
  href: https://artifacts.apis.io/grundfast-dk/lifecycle/grundfast-dk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/grundfast-dk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/grundfast-dk/errors/grundfast-dk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grundfast-dk-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/grundfast-dk/llms/grundfast-dk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grundfast-dk-llms.txt
- group: agent
  href: https://artifacts.apis.io/grundfast-dk/mcp/grundfast-dk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/grundfast-dk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/grundfast-dk/well-known/grundfast-dk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grundfast-dk-security.txt
- group: agent
  href: https://artifacts.apis.io/grundfast-dk/well-known/grundfast-dk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grundfast-dk-well-known.yml
- group: other
  href: https://artifacts.apis.io/grundfast-dk/hosts/grundfast-dk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grundfast-dk-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://grundfast.dk/status
- group: commercial
  title: ''
  type: Pricing
  url: https://grundfast.dk/en/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://grundfast.dk/changelog
- group: auth
  href: https://artifacts.apis.io/grundfast-dk/security/grundfast-dk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grundfast-dk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/grundfast-dk/security/grundfast-dk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grundfast-dk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grundfast.dk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://grundfast.dk/docs
- group: docs
  title: ''
  type: Documentation
  url: https://grundfast.dk/docs
- group: docs
  title: ''
  type: APIReference
  url: https://grundfast.dk/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://grundfast.dk/?format=md
- group: operate
  title: ''
  type: Support
  url: https://grundfast.dk/kontakt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grundfast
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://grundfast.dk/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://grundfast.dk/openapi.json
  - status: null
    url: https://api.grundfast.dk/openapi.json
  - status: 401
    url: https://grundfast.dk/mcp
  - status: 401
    url: https://api.grundfast.dk/mcp
  - status: 200
    url: https://grundfast.dk/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Grundfast provides a drop-in compatibility API that mirrors the legacy services.datafordeler.dk endpoints for Danish property and geodata (BBR, Matrikel, valuation, building lines, CVR, etc.) ensuring continuity after Datafordeler's shutdown on 15 January 2027. It offers a single API key, auto‑pagination, and a free tier, serving cached data when the upstream service is unavailable.
finops:
- has_sources: true
  method: derived
  name: grundfast-dk Finops
  primary_unit: ''
  service_category: ''
  slug: grundfast-dk-finops
  template: true
image: https://grundfast.dk/og/home.png?v=5
jsonld:
- class_count: 96
  name: Grundfast Dk Context
  property_count: 224
  slug: grundfast-dk-context
layout: provider
mcp_servers:
- description: Remote MCP server at grundfast.dk.
  name: grundfast-dk MCP Server
  slug: grundfast-dk-mcp-yml
modified: '2026-10-30'
name: grundfast-dk
nav: Providers
network: true
overview: 'grundfast-dk publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Grundfast API. Tagged areas include Real Estate, Geodata, Denmark, and Compatibility.


  The grundfast-dk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  grundfast-dk''s developer surface includes sandbox, authentication, pricing, changelog, documentation, API reference, getting-started guide, and 25 more developer resources.'
plans:
- name: grundfast-dk Plans Pricing
  plan_count: 5
  slug: grundfast-dk-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 9
  name: grundfast-dk Rate Limits
  slug: grundfast-dk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: grundfast-dk API Rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 3
  slug: grundfast-dk-rules
scopes:
- name: grundfast-dk Scopes
  scope_count: 17
  slug: grundfast-dk-scopes
  summary_line: 17 scopes
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.18
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.8
    catalog_earned_first_party: 24.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 46.0
    developer_ergonomics: 66.7
    discoverability: 76.7
    operational_transparency: 71.4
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
  previous_composite: 53.2
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/grundfast-dk/grundfast-dk-2026-11-03T133109.png
security:
- kind: authentication
  name: grundfast-dk Authentication
  slug: grundfast-dk-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: grundfast-dk Domain Security
  slug: grundfast-dk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: grundfast-dk Vulnerability Disclosure
  slug: grundfast-dk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: grundfast
  slug: grundfast-SKILL
  url: https://artifacts.apis.io/grundfast-dk/skills/grundfast-SKILL.md
slug: grundfast-dk
tags:
- Real Estate
- Geodata
- Denmark
- Compatibility
website: https://grundfast.dk/
---
