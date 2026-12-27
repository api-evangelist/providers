---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://lotus.clicon.app
  baseurl_source: declared
  description: 'Lotus API endpoint documented on the CLICON bot-tracking docs: the Next.js middleware POSTs each detected AI-crawler hit (client_domain, bot_name, ...) to https://lotus.clicon.app/api/v1/track/bot-hit'
  name: Clicon Lotus Bot Tracking API
  slug: clicon-app-api
- description: Remote Model Context Protocol server (streamable-http) for CLICON LOTUS, the GEO intelligence engine, at https://lotus.clicon.app/mcp/ (trailing slash required), authenticated with an X-API-Key header
  name: Clicon Lotus MCP Server
  slug: clicon-lotus-mcp-server
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/clicon-app/rate-limits/clicon-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clicon-app-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/clicon-app/rules/clicon-app-rules.yml
  title: ''
  type: Spectral
  url: rules/clicon-app-rules.yml
- group: design
  href: https://artifacts.apis.io/clicon-app/json-ld/clicon-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clicon-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/clicon-app/vocabulary/clicon-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clicon-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clicon-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clicon-app/data-model/clicon-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clicon-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/clicon-app/conventions/clicon-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clicon-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clicon-app/authentication/clicon-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clicon-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/clicon-app/conformance/clicon-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clicon-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/clicon-app/overlays/clicon-app-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clicon-app-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clicon-app/llms/clicon-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clicon-app-llms.txt
- group: build
  href: https://artifacts.apis.io/clicon-app/mcp/clicon-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clicon-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clicon-app/well-known/clicon-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clicon-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/clicon-app/hosts/clicon-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clicon-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/clicon-app/integrations/clicon-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clicon-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clicon-app/vendors/clicon-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clicon-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clicon-app/security/clicon-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clicon-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clicon.app/
- group: docs
  title: ''
  type: Documentation
  url: https://clicon.app/en/docs/bot-tracking
- group: agent
  title: ''
  type: MCPServer
  url: https://clicon.app/en/integrations/mcp
- group: company
  title: ''
  type: Blog
  url: https://clicon.app/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/martinendara
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clicon.app/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clicon.app/en/legal/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:martin@clicon.app
- group: commercial
  href: https://artifacts.apis.io/clicon-app/terms/clicon-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clicon-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clicon-app/privacy/clicon-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clicon-app-privacy-policy.yml
created: '2026-11-04'
description: 'Clicon is Martín Endara''s studio in Palermo, Buenos Aires, Argentina: a factory of AI-powered business tools "built for people and ready for their agents." Its flagship product, CLICON LOTUS, is a GEO (generative engine optimization) intelligence engine that quantifies revenue at risk from LLM-driven search and generates code to recover it, with an MCP server integration for Claude Desktop, Cursor and VS Code and a Next.js bot-tracking middleware for monitoring AI crawler traffic. Operator, a Mac email-butler app for Gmail, is in development.'
image: https://clicon.app/favicon.svg
json_schemas:
- name: PostApiV1TrackBotHitResponse
  property_count: 1
  slug: clicon-app-post-api-v1-track-bot-hit-response
jsonld:
- class_count: 1
  name: Clicon App Context
  property_count: 1
  slug: clicon-app-context
layout: provider
mcp_servers:
- description: ''
  name: Clicon MCP Server
  slug: mcp
modified: '2026-11-04'
name: Clicon
nav: Providers
network: true
overview: 'Clicon is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Lotus Bot Tracking API, and 1 more. Tagged areas include Company, Artificial Intelligence, Generative Engine Optimization, MCP, and AI Crawlers.


  The Clicon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clicon''s developer surface includes authentication, documentation, engineering blog, support, and 23 more developer resources.'
plans:
- name: Clicon Plans Pricing
  plan_count: 0
  slug: clicon-app-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Clicon Rate Limits
  slug: clicon-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Clicon API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: clicon-app-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 29.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.07
  coverage:
    artifact_dirs: 28
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clicon Authentication
  slug: clicon-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Clicon Domain Security
  slug: clicon-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: track-ai-crawler-hits
  slug: clicon-app-track-ai-crawler-hits
  url: https://artifacts.apis.io/clicon-app/skills/clicon-app-track-ai-crawler-hits.md
slug: clicon-app
tags:
- Company
- Artificial Intelligence
- Generative Engine Optimization
- MCP
- AI Crawlers
- Analytics
- Business Tools
- SEO
website: https://clicon.app/
---
