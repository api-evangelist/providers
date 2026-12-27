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
    cli: full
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
    operation_distinctiveness: na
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
  score: 44.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.peekrank.io
  baseurl_source: declared
  description: PeekRank's REST API, authenticated with a workspace API key sent as a Bearer token. Today it lists a workspace's active projects; the provider directs all other programmatic work (rankings, history, r
  name: PeekRank REST API
  slug: peekrank-rest-api
- description: 'PeekRank''s remote MCP server over Streamable HTTP, signed in with OAuth 2.1 (dynamic client registration, PKCE) or a workspace API key. Free tools read stored SEO and AI-visibility data, set-up tools '
  name: PeekRank MCP Server
  slug: peekrank-mcp-server
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/peekrank-io/rate-limits/peekrank-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peekrank-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peekrank-io/plans/peekrank-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peekrank-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peekrank-io/rules/peekrank-io-rules.yml
  title: ''
  type: Spectral
  url: rules/peekrank-io-rules.yml
- group: design
  href: https://artifacts.apis.io/peekrank-io/json-ld/peekrank-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peekrank-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/peekrank-io/vocabulary/peekrank-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peekrank-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peekrank-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peekrank-io/data-model/peekrank-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peekrank-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/peekrank-io/cli/peekrank-io-cli.yml
  title: ''
  type: CLI
  url: cli/peekrank-io-cli.yml
- group: design
  href: https://artifacts.apis.io/peekrank-io/conventions/peekrank-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peekrank-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/peekrank-io/authentication/peekrank-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peekrank-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peekrank-io/scopes/peekrank-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/peekrank-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/peekrank-io/errors/peekrank-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peekrank-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peekrank-io/conformance/peekrank-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peekrank-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/peekrank-io/overlays/peekrank-io-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/peekrank-io-rest-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/peekrank-io/llms/peekrank-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peekrank-io-llms.txt
- group: build
  href: https://artifacts.apis.io/peekrank-io/mcp/peekrank-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/peekrank-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/peekrank-io/mcp/peekrank-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peekrank-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/peekrank-io/well-known/peekrank-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peekrank-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/peekrank-io/hosts/peekrank-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peekrank-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/peekrank-io/integrations/peekrank-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/peekrank-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/peekrank-io/vendors/peekrank-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peekrank-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/peekrank-io/packages/peekrank-io-packages.yml
  title: ''
  type: SDKs
  url: packages/peekrank-io-packages.yml
- group: build
  href: https://artifacts.apis.io/peekrank-io/packages/peekrank-io-packages.yml
  title: ''
  type: Packages
  url: packages/peekrank-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/peekrank-io/security/peekrank-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peekrank-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peekrank.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.peekrank.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.peekrank.io/start/quick-start/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.peekrank.io/api/rest-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://peekrank.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peekrank.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.peekrank.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.peekrank.io/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/peekrank
- group: operate
  title: ''
  type: Support
  url: https://docs.peekrank.io/help/faq/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://peekrank.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://peekrank.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://peekrank.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.peekrank.io/mcp
  - status: 200
    url: https://peekrank.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'PeekRank is a pay-as-you-go SEO and AI-visibility web app: rank tracking on Google, keyword and competitor research, domain overviews, backlinks, site audits, and AI prompt tracking that checks whether ChatGPT, Gemini, Google AI Mode, Perplexity and Claude name a brand. Agents use it through a remote MCP server at app.peekrank.io/mcp (Streamable HTTP, OAuth or a workspace API key), a small REST API lists a workspace''s projects, and the peekrank npm CLI exposes every MCP tool as a command.'
image: https://peekrank.io/og/home.png
json_schemas:
- name: GetApiV1ProjectsResponse
  property_count: 2
  slug: peekrank-io-get-api-v1-projects-response
jsonld:
- class_count: 1
  name: Peekrank Io Context
  property_count: 2
  slug: peekrank-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.peekrank.io over streamable HTTP requiring OAuth; 52 tools listed.
  name: PeekRank MCP Server
  slug: io-peekrank-peekrank
modified: '2026-12-25'
name: PeekRank
nav: Providers
network: true
overview: 'PeekRank is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, SEO, Rank Tracking, Keyword Research, and Backlinks.


  The PeekRank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PeekRank''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, pricing, signup flow, and 30 more developer resources.'
plans:
- name: PeekRank Plans Pricing
  plan_count: 2
  slug: peekrank-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: PeekRank Rate Limits
  slug: peekrank-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: PeekRank API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: peekrank-io-rules
scopes:
- name: PeekRank Scopes
  scope_count: 4
  slug: peekrank-io-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    base: 45.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.12
  coverage:
    artifact_dirs: 26
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 67.4
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PeekRank Authentication
  slug: peekrank-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PeekRank Domain Security
  slug: peekrank-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: ai-visibility-check
  slug: peekrank-io-ai-visibility-check
  url: https://artifacts.apis.io/peekrank-io/skills/peekrank-io-ai-visibility-check.md
- name: competitor-gap
  slug: peekrank-io-competitor-gap
  url: https://artifacts.apis.io/peekrank-io/skills/peekrank-io-competitor-gap.md
- name: keyword-research
  slug: peekrank-io-keyword-research
  url: https://artifacts.apis.io/peekrank-io/skills/peekrank-io-keyword-research.md
- name: seo-weekly-review
  slug: peekrank-io-seo-weekly-review
  url: https://artifacts.apis.io/peekrank-io/skills/peekrank-io-seo-weekly-review.md
slug: peekrank-io
tags:
- Company
- SEO
- Rank Tracking
- Keyword Research
- Backlinks
- AI Visibility
- MCP
- Marketing
website: https://peekrank.io/
---
