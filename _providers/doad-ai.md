---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    idempotency: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://doad.ai/api
  baseurl_source: declared
  description: REST API behind the doad web app, for scripts and agents. It reads products, briefs, connected TikTok and Google ad accounts, campaigns with their ad groups, ads and moderation state, and campaign met
  name: doad REST API
  slug: doad-rest-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/doad-ai/rate-limits/doad-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doad-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doad-ai/plans/doad-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doad-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/doad-ai/rules/doad-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/doad-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/doad-ai/vocabulary/doad-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doad-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/doad-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/doad-ai/conventions/doad-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/doad-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/doad-ai/conventions/doad-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doad-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/doad-ai/authentication/doad-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doad-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/doad-ai/errors/doad-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doad-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/doad-ai/conformance/doad-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doad-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/doad-ai/overlays/doad-ai-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/doad-ai-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/doad-ai/llms/doad-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doad-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/doad-ai/mcp/doad-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/doad-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/doad-ai/mcp/doad-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/doad-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/doad-ai/well-known/doad-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doad-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/doad-ai/hosts/doad-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/doad-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/doad-ai/integrations/doad-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/doad-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/doad-ai/security/doad-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doad-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doad.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://doad.ai/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://doad.ai/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://doad.ai/docs/rest-api
- group: docs
  title: ''
  type: AgentDocumentation
  url: https://doad.ai/docs/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://doad.ai/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doad.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doad.ai/privacy
created: '2026-12-24'
description: doad runs TikTok and Google Ads campaigns for an app or website from a chat with an AI agent, or from your own AI agent over the Model Context Protocol (Streamable HTTP at https://doad.ai/mcp). The agent writes the brief and the media plan, and you decide when money is spent; doad charges zero fees on top of ad spend, with Meta support announced as coming soon. A REST API at https://doad.ai/api (the same API the doad web app uses) exposes products, briefs, connected ad accounts, campaigns, budgets and metrics, authenticated with lt_ API keys. doad is operated by VibeX LLC, a United States limited liability company.
image: https://doad.ai/og.png
layout: provider
mcp_servers:
- description: 'Official hosted doad MCP server over Streamable HTTP. An AI agent uses it to manage products, briefs, TikTok and Google ad accounts, campaigns, budgets, metrics, AI generation and the deposit wallet. '
  name: doad MCP server
  slug: doad-mcp-server
modified: '2026-12-24'
name: doad
nav: Providers
network: true
overview: 'doad is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Company, Advertising, Ad Campaigns, TikTok Ads, and Google Ads.


  The doad catalog on APIs.io includes 1 Spectral governance ruleset.


  doad''s developer surface includes authentication, documentation, getting-started guide, API reference, and 22 more developer resources.'
plans:
- name: doad Plans Pricing
  plan_count: 1
  slug: doad-ai-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: doad Rate Limits
  slug: doad-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: doad API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: doad-ai-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 33.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.63
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 13.5
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 28.6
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: doad Authentication
  slug: doad-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: doad Domain Security
  slug: doad-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: list-doad-campaigns
  slug: doad-ai-list-campaigns
  url: https://artifacts.apis.io/doad-ai/skills/doad-ai-list-campaigns.md
slug: doad-ai
tags:
- Company
- Advertising
- Ad Campaigns
- TikTok Ads
- Google Ads
- AI Agents
- MCP
- Marketing Automation
website: https://doad.ai/
---
