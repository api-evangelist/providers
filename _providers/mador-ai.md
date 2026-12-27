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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://mador.ai/api/v1
  baseurl_source: declared
  description: Read-only Data API that returns the same AI-visibility measurements shown in the Mador customer area -- eight tables (projects, measurements, questions, presence, competitors, sources, todos, pages) u
  name: Mador Data API
  slug: mador-ai-api
- description: 'Remote, read-only MCP connector for Claude, ChatGPT, Perplexity, Grok, Mistral and Gemini at https://mador.ai/api/mcp, the same address for every assistant. It reads the signed-in account''s projects, '
  name: Mador MCP Connector
  slug: mador-ai-mcp
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/mador-ai/rate-limits/mador-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mador-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mador-ai/plans/mador-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mador-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mador-ai/rules/mador-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mador-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mador-ai/vocabulary/mador-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mador-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mador-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mador-ai/conventions/mador-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mador-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mador-ai/authentication/mador-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mador-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mador-ai/scopes/mador-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mador-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/mador-ai/lifecycle/mador-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mador-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mador-ai/lifecycle/mador-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mador-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mador-ai/errors/mador-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mador-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mador-ai/conformance/mador-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mador-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/mador-ai/overlays/mador-ai-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mador-ai-data-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mador-ai/llms/mador-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mador-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/mador-ai/mcp/mador-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mador-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mador-ai/mcp/mador-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mador-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mador-ai/well-known/mador-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mador-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mador-ai/hosts/mador-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mador-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/mador-ai/integrations/mador-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mador-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mador-ai/vendors/mador-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mador-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/mador-ai/packages/mador-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/mador-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/mador-ai/packages/mador-ai-packages.yml
  title: ''
  type: Packages
  url: packages/mador-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/mador-ai/security/mador-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mador-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mador.ai/
- group: docs
  title: Data API
  type: Documentation
  url: https://mador.ai/en/data/api
- group: company
  title: ''
  type: Blog
  url: https://mador.ai/en/blog
- group: company
  title: ''
  type: Newsroom
  url: https://mador.ai/en/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mador.ai/en/termini
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mador.ai/en/privacy
- group: auth
  title: ''
  type: Security
  url: https://mador.ai/en/security
- group: commercial
  title: ''
  type: LegalNotice
  url: https://mador.ai/en/nota-legale
- group: company
  title: ''
  type: Partners
  url: https://mador.ai/en/partner
- group: agent
  title: ''
  type: LlmsTxt
  url: https://mador.ai/llms.txt
- group: build
  title: ''
  type: WordPressPlugin
  url: https://wordpress.org/plugins/mador/
created: '2026-12-24'
description: Mador (mador.ai) is an AI-visibility service for local businesses, chains, agencies and tourism boards. It checks whether ChatGPT, Gemini, Claude, Perplexity and other assistants name a business when a customer asks for one like it, then its agents write and publish the pages needed to get the business named. It offers a free scan, paid Monitor and Growth plans, a WordPress plugin, a read-only Data API for reading project data from spreadsheets or your own software, an MCP connection for Claude and ChatGPT, and an open agent-directory JSON listing businesses reachable by AI agents through MCP and A2A. Mador is run by a self-employed individual based in Tenerife, Spain, and its site is available in Italian, English and Spanish.
examples:
- key_count: 3
  name: Mador Data Api Dictionary En
  slug: mador-ai-data-api-dictionary-en
- key_count: 4
  name: Mador Data Api Index
  slug: mador-ai-data-api-index
image: https://mador.ai/apple-icon.png
layout: provider
mcp_servers:
- description: 'Public, no-login directory of businesses (dentists, clinics, real estate agencies, lawyers, today in Italy and Spain) that chose to be reachable by AI assistants. An assistant finds a business, reads '
  name: Mador MCP servers
  slug: ai-mador-businesses
modified: '2026-12-24'
name: Mador
nav: Providers
network: true
overview: 'Mador is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Data API, and 1 more. Tagged areas include Company, AI Visibility, Generative Engine Optimization, Local Business, and Marketing.


  The Mador catalog on APIs.io includes 1 Spectral governance ruleset.


  Mador''s developer surface includes authentication, documentation, engineering blog, and 31 more developer resources.'
plans:
- name: Mador Plans Pricing
  plan_count: 7
  slug: mador-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Mador Rate Limits
  slug: mador-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Mador API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: mador-ai-rules
scopes:
- name: Mador Scopes
  scope_count: 1
  slug: mador-ai-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    base: 34.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.8
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 13.5
    developer_ergonomics: 32.0
    discoverability: 76.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mador Authentication
  slug: mador-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mador Domain Security
  slug: mador-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: read-ai-visibility-projects
  slug: mador-ai-read-ai-visibility-projects
  url: https://artifacts.apis.io/mador-ai/skills/mador-ai-read-ai-visibility-projects.md
slug: mador-ai
tags:
- Company
- AI Visibility
- Generative Engine Optimization
- Local Business
- Marketing
- AI Agents
- MCP
- WordPress
website: https://mador.ai/
---
