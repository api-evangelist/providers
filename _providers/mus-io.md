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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: MUS.IO Agentic Access
  operation_count: 12
  slug: mus-io-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://mus.io
  baseurl_source: declared
  description: The Guide API from MUS.IO, for guide.
  name: MUS.IO Guide API
  slug: mus-io-guide-api
- baseURL: https://mus.io
  baseurl_source: declared
  description: The Instruments API from MUS.IO, for instruments.
  name: MUS.IO Instruments API
  slug: mus-io-instruments-api
- baseURL: https://mus.io
  baseurl_source: declared
  description: The Jobs API from MUS.IO, for jobs.
  name: MUS.IO Jobs API
  slug: mus-io-jobs-api
- baseURL: https://mus.io
  baseurl_source: declared
  description: The Oauth API from MUS.IO, for oauth.
  name: MUS.IO OAuth API
  slug: mus-io-oauth-api
- baseURL: https://mus.io
  baseurl_source: declared
  description: The Status API from MUS.IO, for status.
  name: MUS.IO Status API
  slug: mus-io-status-api
- baseURL: https://mus.io
  baseurl_source: declared
  description: The Usage API from MUS.IO, for usage.
  name: MUS.IO Usage API
  slug: mus-io-usage-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/mus-io/agentic-access/mus-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mus-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mus-io/rate-limits/mus-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mus-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mus-io/plans/mus-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mus-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mus-io/rules/mus-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mus-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mus-io/json-ld/mus-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mus-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mus-io/vocabulary/mus-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mus-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mus-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mus-io/data-model/mus-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mus-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/mus-io/conventions/mus-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mus-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/mus-io/sandbox/mus-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mus-io-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/mus-io/lifecycle/mus-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mus-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mus-io/lifecycle/mus-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mus-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mus-io/errors/mus-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mus-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mus-io/errors/mus-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mus-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mus-io/conformance/mus-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mus-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/mus-io/overlays/mus-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mus-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mus-io/llms/mus-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mus-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mus-io/mcp/mus-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mus-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mus-io/mcp/mus-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mus-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mus-io/well-known/mus-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mus-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mus-io/hosts/mus-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mus-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mus-io/integrations/mus-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mus-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mus-io/vendors/mus-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mus-io-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://mus.io/developers/
- group: auth
  href: https://artifacts.apis.io/mus-io/authentication/mus-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mus-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mus-io/scopes/mus-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mus-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/mus-io/security/mus-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mus-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mus.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mus.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://mus.io/agents.md
- group: start
  title: ''
  type: GettingStarted
  url: https://mus.io/new-to-agents
- group: commercial
  title: ''
  type: Pricing
  url: https://mus.io/#pricing
- group: operate
  title: ''
  type: Support
  url: https://support.musio.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mus.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mus.io/privacy
created: '2026-12-25'
description: MUS.IO (mus.io) is a Musio service from Cinesamples, Inc. of Los Angeles that gives AI agents musical instruments to play. An agent writes the parts as note or score JSON, and mus.io performs them in the cloud with instruments recorded by real musicians (Cinesamples, Soundiron and other Musio collections), then mixes, masters and returns audio (MP3/WAV), notation (PDF, PNG, MusicXML) and DAW sessions. It publishes an HTTP API for submitting render jobs and polling for signed output links, an OpenAPI description, an agents.md guide, an llms.txt index and a remote MCP endpoint with OAuth sign-in through a Musio account.
image: https://mus.io/favicon-512.png
json_schemas:
- name: Job
  property_count: 10
  slug: mus-io-job
jsonld:
- class_count: 3
  name: Mus Io Context
  property_count: 17
  slug: mus-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server for mus.io (Musio / Cinesamples). Streamable HTTP at https://mus.io/mcp with OAuth sign-in through a Musio account (scope render); agent keys (mk_...) may be sent as a Beare
  name: mus.io MCP server
  slug: mus-io-mcp-server
modified: '2026-12-25'
name: MUS.IO
nav: Providers
network: true
overview: 'MUS.IO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Guide API, Instruments API, Jobs API, and 3 more. Tagged areas include Company, Music, Audio, Sampled Instruments, and Music Notation.


  The MUS.IO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MUS.IO''s developer surface includes sandbox, API reference, authentication, documentation, getting-started guide, pricing, support, and 28 more developer resources.'
plans:
- name: MUS.IO Plans Pricing
  plan_count: 2
  slug: mus-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: MUS.IO Rate Limits
  slug: mus-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: MUS.IO API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 1
  slug: mus-io-rules
scopes:
- name: MUS.IO Scopes
  scope_count: 1
  slug: mus-io-scopes
  summary_line: 1 scope · authorizationCode/x-deviceAuthorization
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.64
  coverage:
    artifact_dirs: 28
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 71.5
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MUS.IO Authentication
  slug: mus-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: MUS.IO Domain Security
  slug: mus-io-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 2
skills:
- name: cancel-job
  slug: mus-io-cancel-job
  url: https://artifacts.apis.io/mus-io/skills/mus-io-cancel-job.md
- name: render-music
  slug: mus-io-render-music
  url: https://artifacts.apis.io/mus-io/skills/mus-io-render-music.md
slug: mus-io
tags:
- Company
- Music
- Audio
- Sampled Instruments
- Music Notation
- AI Agents
- MCP
- Rendering
website: https://mus.io/
---
