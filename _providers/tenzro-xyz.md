---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 4
  name: tenzro-xyz Agentic Access
  operation_count: 159
  slug: tenzro-xyz-agentic-access
  summary_line: 159 operations · 72 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: Browse the curated catalogue; manage credits, billing, keys, plans and rentals; place and pay orders; run Datasets, Fieldwork, Voices and Forecasts. Chat, embeddings, images, speech and the model list
  name: Tenzro Labs Platform API
  slug: tenzro-labs-platform-api
- description: Call Tenzro Labs models with a Platform API key. Each model kind has its own endpoint; the Platform routes each call to a machine on the Tenzro Network that serves the model. Chat and embeddings are O
  name: Tenzro Labs Model API
  slug: tenzro-labs-model-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  description: The Account API from tenzro-xyz — 1 operation(s) for account.
  name: tenzro-xyz Account API
  slug: tenzro-xyz-account-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  description: The API keys API from tenzro-xyz — 2 operation(s) for api keys.
  name: tenzro-xyz API keys API
  slug: tenzro-xyz-api-keys-api
- baseURL: https://api.tenzro.xyz/v1
  baseurl_source: declared
  description: The Audio API from tenzro-xyz — 1 operation(s) for audio.
  name: tenzro-xyz Audio API
  slug: tenzro-xyz-audio-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: The Billing API from tenzro-xyz — 14 operation(s) for billing.
  name: tenzro-xyz Billing API
  slug: tenzro-xyz-billing-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: The Catalogue API from tenzro-xyz — 10 operation(s) for catalogue.
  name: tenzro-xyz Catalogue API
  slug: tenzro-xyz-catalogue-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  description: The Credits API from tenzro-xyz — 4 operation(s) for credits.
  name: tenzro-xyz Credits API
  slug: tenzro-xyz-credits-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  description: The Datasets API from tenzro-xyz — 9 operation(s) for datasets.
  name: tenzro-xyz Datasets API
  slug: tenzro-xyz-datasets-api
- baseURL: https://api.tenzro.xyz/v1
  baseurl_source: declared
  description: The Embeddings API from tenzro-xyz — 1 operation(s) for embeddings.
  name: tenzro-xyz Embeddings API
  slug: tenzro-xyz-embeddings-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: The Fieldwork API from tenzro-xyz — 23 operation(s) for fieldwork.
  name: tenzro-xyz Fieldwork API
  slug: tenzro-xyz-fieldwork-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  description: The Fieldwork ingest API from tenzro-xyz — 8 operation(s) for fieldwork ingest.
  name: tenzro-xyz Fieldwork ingest API
  slug: tenzro-xyz-fieldwork-ingest-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  description: The Forecasts API from tenzro-xyz — 1 operation(s) for forecasts.
  name: tenzro-xyz Forecasts API
  slug: tenzro-xyz-forecasts-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  description: The Identity & agents API from tenzro-xyz — 6 operation(s) for identity & agents.
  name: tenzro-xyz Identity & agents API
  slug: tenzro-xyz-identity-agents-api
- baseURL: https://api.tenzro.xyz/v1
  baseurl_source: declared
  description: The Images API from tenzro-xyz — 1 operation(s) for images.
  name: tenzro-xyz Images API
  slug: tenzro-xyz-images-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  description: The Keys API from tenzro-xyz — 1 operation(s) for keys.
  name: tenzro-xyz Keys API
  slug: tenzro-xyz-keys-api
- baseURL: https://api.tenzro.xyz/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Models API from tenzro-xyz — 1 operation(s) for models.
  name: tenzro-xyz Models API
  slug: tenzro-xyz-models-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  description: The Orders API from tenzro-xyz — 3 operation(s) for orders.
  name: tenzro-xyz Orders API
  slug: tenzro-xyz-orders-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  description: The Plans & rentals API from tenzro-xyz — 4 operation(s) for plans & rentals.
  name: tenzro-xyz Plans & rentals API
  slug: tenzro-xyz-plans-rentals-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: The Time API from tenzro-xyz — 6 operation(s) for time.
  name: tenzro-xyz Time API
  slug: tenzro-xyz-time-api
- baseURL: https://api.tenzro.xyz/v1
  baseurl_source: declared
  description: The Videos API from tenzro-xyz — 3 operation(s) for videos.
  name: tenzro-xyz Videos API
  slug: tenzro-xyz-videos-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: The Vision API from tenzro-xyz — 13 operation(s) for vision.
  name: tenzro-xyz Vision API
  slug: tenzro-xyz-vision-api
- baseURL: https://api.tenzro.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: The Voices API from tenzro-xyz — 23 operation(s) for voices.
  name: tenzro-xyz Voices API
  slug: tenzro-xyz-voices-api
- baseURL: https://api.tenzro.xyz/v1
  baseurl_source: declared
  description: The Chat Completions API from tenzro-xyz — 1 operation(s) for chat completions.
  name: tenzro-xyz Chat Completions API
  slug: tenzro-xyz-chat-completions-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/tenzro-xyz/capabilities/tenzro-xyz-capability-edges.yml
  title: tenzro-xyz Business Capability Map
  type: CapabilityMap
  url: capabilities/tenzro-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tenzro-xyz/agentic-access/tenzro-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tenzro-xyz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tenzro-xyz/rate-limits/tenzro-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tenzro-xyz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tenzro-xyz/plans/tenzro-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tenzro-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tenzro-xyz/rules/tenzro-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/tenzro-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/tenzro-xyz/json-ld/tenzro-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tenzro-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/tenzro-xyz/vocabulary/tenzro-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tenzro-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tenzro-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tenzro-xyz/data-model/tenzro-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tenzro-xyz-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tenzro-xyz/authentication/tenzro-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tenzro-xyz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tenzro-xyz/scopes/tenzro-xyz-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tenzro-xyz-scopes.yml
- group: design
  href: https://artifacts.apis.io/tenzro-xyz/errors/tenzro-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tenzro-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tenzro-xyz/conformance/tenzro-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tenzro-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tenzro-xyz/mcp/tenzro-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tenzro-xyz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tenzro-xyz/well-known/tenzro-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tenzro-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/tenzro-xyz/hosts/tenzro-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tenzro-xyz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tenzro-xyz/security/tenzro-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenzro-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenzro.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.tenzro.xyz/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tenzro.xyz/developers
- group: operate
  title: ''
  type: Support
  url: https://tenzro.xyz/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://tenzro.xyz/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tenzro
created: '2026-10-29'
description: Tenzro Labs offers managed access to frontier open models, custom harnesses for agentic systems, and secure deployments for agents and models with NVIDIA OpenShell and confidential, attested environments, all settled on the open Tenzro Network. The Tenzro Labs Platform is an OpenAI-compatible model API and MCP server; Cortex is the assistant for people.
image: https://tenzro.xyz/opengraph-image?31c9eec790d0cec1
jsonld:
- class_count: 1
  name: Tenzro Xyz Context
  property_count: 1
  slug: tenzro-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tenzro.xyz.
  name: tenzro-xyz MCP Server
  slug: tenzro-xyz-mcp-yml
modified: '2026-10-29'
name: tenzro-xyz
nav: Providers
network: true
overview: 'tenzro-xyz publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Account API, API keys API, Audio API, and 21 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, MCP, and Platform.


  The tenzro-xyz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tenzro-xyz''s developer surface includes authentication, documentation, support, pricing, and 19 more developer resources.'
plans:
- name: tenzro-xyz Plans Pricing
  plan_count: 2
  slug: tenzro-xyz-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: tenzro-xyz Rate Limits
  slug: tenzro-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: tenzro-xyz API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: tenzro-xyz-rules
scopes:
- name: tenzro-xyz Scopes
  scope_count: 13
  slug: tenzro-xyz-scopes
  summary_line: 13 scopes
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.47
  coverage:
    artifact_dirs: 31
    catalog_earned: 63.8
    catalog_earned_first_party: 16.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 57.8
    developer_ergonomics: 36.5
    discoverability: 68.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tenzro-xyz/tenzro-xyz-2026-11-03T144443.png
security:
- kind: authentication
  name: tenzro-xyz Authentication
  slug: tenzro-xyz-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: tenzro-xyz Domain Security
  slug: tenzro-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: list-models
  slug: tenzro-xyz-list-models
  url: https://artifacts.apis.io/tenzro-xyz/skills/tenzro-xyz-list-models.md
slug: tenzro-xyz
tags:
- Company
- Artificial Intelligence
- Machine Learning
- MCP
- Platform
- OpenAI-Compatible
website: https://tenzro.xyz/
---
