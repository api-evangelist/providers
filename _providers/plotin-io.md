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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.plotin.io
  baseurl_source: declared
  description: 'REST API for generating AI video ads: submit a one-line brief (with optional website, aspect ratio, duration and a max_usd price cap) and Plotin plans the ad, picks the video model and renders it; pol'
  name: Plotin Video API
  slug: plotin-video-api
- description: Remote MCP server (Streamable HTTP) that lets Claude, ChatGPT, Claude Code, Codex, Cursor, VS Code and other MCP apps plan and make Plotin videos inside a chat, showing the price before anything is sp
  name: Plotin MCP Server
  slug: plotin-mcp-server
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/plotin-io/mcp/plotin-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plotin-io-mcp.yml
- group: operate
  href: https://artifacts.apis.io/plotin-io/rate-limits/plotin-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plotin-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plotin-io/plans/plotin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plotin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plotin-io/rules/plotin-io-rules.yml
  title: ''
  type: Spectral
  url: rules/plotin-io-rules.yml
- group: design
  href: https://artifacts.apis.io/plotin-io/json-ld/plotin-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plotin-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/plotin-io/vocabulary/plotin-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plotin-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plotin-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plotin-io/data-model/plotin-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plotin-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/plotin-io/conventions/plotin-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plotin-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://plotin.io/terms.html
- group: auth
  href: https://artifacts.apis.io/plotin-io/authentication/plotin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plotin-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plotin-io/scopes/plotin-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plotin-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/plotin-io/lifecycle/plotin-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plotin-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plotin-io/errors/plotin-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plotin-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plotin-io/conformance/plotin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plotin-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plotin-io/llms/plotin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plotin-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/plotin-io/well-known/plotin-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plotin-io-security.txt
- group: agent
  href: https://artifacts.apis.io/plotin-io/well-known/plotin-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plotin-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/plotin-io/hosts/plotin-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plotin-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/plotin-io/integrations/plotin-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plotin-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/plotin-io/vendors/plotin-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plotin-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plotin-io/security/plotin-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plotin-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plotin-io/security/plotin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plotin-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plotin.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plotin.io/ui/developers
- group: docs
  title: ''
  type: Documentation
  url: https://plotin.io/ui/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://plotin.io/onboarding
- group: commercial
  title: ''
  type: Pricing
  url: https://plotin.io/#pricing
- group: start
  title: ''
  type: Login
  url: https://api.plotin.io/v1/auth/workos/start?next=%2Fui%2Fstudio&hint=sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plotin.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plotin.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://plotin.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.plotin.io/mcp
  - status: 200
    url: https://plotin.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'Plotin is an AI video studio for brands and creators: describe a video in one line or start from a product photo, and its assistant plans shots, script, look and sound, makes cheap drafts and renders the final in the formats you need - product ads, launch videos, vertical social posts, brand stories and multi-episode series. Developers can call a REST video-generation API (private beta, API keys from Settings) or connect AI assistants such as Claude, ChatGPT, Codex and Cursor to its remote MCP server with OAuth sign-in or an API key.'
image: https://plotin.io/ui/img/og-plot.jpg
json_schemas:
- name: PostV1VideosRequest
  property_count: 5
  slug: plotin-io-post-v1-videos-request
jsonld:
- class_count: 1
  name: Plotin Io Context
  property_count: 5
  slug: plotin-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.plotin.io over streamable HTTP requiring OAuth.
  name: Plotin MCP Server
  slug: plotin-mcp-server
modified: '2026-12-25'
name: Plotin
nav: Providers
network: true
overview: 'Plotin is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Video API, and 1 more. Tagged areas include Company, Video, Generative AI, Advertising, and Marketing.


  The Plotin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plotin''s developer surface includes authentication, documentation, getting-started guide, pricing, and 28 more developer resources.'
plans:
- name: Plotin Plans Pricing
  plan_count: 6
  slug: plotin-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Plotin Rate Limits
  slug: plotin-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Plotin API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: plotin-io-rules
scopes:
- name: Plotin Scopes
  scope_count: 1
  slug: plotin-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 17.9
      score: 41.9
      weight: 0.15
    base: 42.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.05
  coverage:
    artifact_dirs: 24
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 41.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Plotin Authentication
  slug: plotin-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Plotin Domain Security
  slug: plotin-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Plotin Vulnerability Disclosure
  slug: plotin-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: plotin-make-video-ad
  slug: plotin-io-make-video-ad
  url: https://artifacts.apis.io/plotin-io/skills/plotin-io-make-video-ad.md
slug: plotin-io
tags:
- Company
- Video
- Generative AI
- Advertising
- Marketing
- MCP
- Content Creation
website: https://plotin.io/
---
