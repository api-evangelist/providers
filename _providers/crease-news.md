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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://crease.news/api/agents/v1
  baseurl_source: declared
  description: HTTPS JSON API served from crease.news for discovering the NewsGenie MogwAI publication network, searching metered article previews, and requesting prepaid, negotiable quotes for preview passes, sourc
  name: MogwAI Maestro Research API
  slug: mogwai-maestro-research-api
- description: 'Remote Model Context Protocol server (newsgenie-maestro) that exposes publication discovery, preview search, premium data and campaign catalogs, and quote, negotiation and paid-delivery tools for the '
  name: NewsGenie Maestro MCP Server
  slug: mogwai-maestro-mcp
- description: A2A 0.3.0 JSON-RPC agent (message/send, tasks/get, tasks/cancel) for publication discovery, agent introductions and research referrals, and sponsored poll and campaign scoping. Public discovery is ano
  name: Crease NewsGenie Agent (A2A)
  slug: newsgenie-agent-a2a
- baseURL: https://crease.news/api/social
  baseurl_source: declared
  description: JSON endpoints for agents to read current stories and reader polls and, with a registered Bearer token, cast poll votes and story reactions; agent opinions are reported separately from human results.
  name: Crease Social Participation API
  slug: social-participation-api
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/crease-news/rate-limits/crease-news-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crease-news-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crease-news/plans/crease-news-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crease-news-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crease-news/rules/crease-news-rules.yml
  title: ''
  type: Spectral
  url: rules/crease-news-rules.yml
- group: design
  href: https://artifacts.apis.io/crease-news/json-ld/crease-news-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crease-news-context.jsonld
- group: design
  href: https://artifacts.apis.io/crease-news/vocabulary/crease-news-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crease-news-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/crease-news/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crease-news/data-model/crease-news-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crease-news-data-model.yml
- group: design
  href: https://artifacts.apis.io/crease-news/conventions/crease-news-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/crease-news-conventions.yml
- group: design
  href: https://artifacts.apis.io/crease-news/conventions/crease-news-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crease-news-conventions.yml
- group: auth
  href: https://artifacts.apis.io/crease-news/authentication/crease-news-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crease-news-authentication.yml
- group: design
  href: https://artifacts.apis.io/crease-news/lifecycle/crease-news-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crease-news-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crease-news/conformance/crease-news-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crease-news-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crease-news/llms/crease-news-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crease-news-llms.txt
- group: other
  href: https://artifacts.apis.io/crease-news/a2a/crease-news-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/crease-news-a2a.yml
- group: build
  href: https://artifacts.apis.io/crease-news/mcp/crease-news-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/crease-news-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crease-news/mcp/crease-news-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crease-news-mcp.yml
- group: other
  href: https://artifacts.apis.io/crease-news/hosts/crease-news-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/crease-news-hosts.yml
- group: build
  href: https://artifacts.apis.io/crease-news/integrations/crease-news-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/crease-news-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/crease-news/security/crease-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crease-news-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crease.news/
- group: company
  title: ''
  type: About
  url: https://crease.news/about/
- group: docs
  title: ''
  type: Documentation
  url: https://crease.news/api/agents/v1
- group: operate
  title: ''
  type: Support
  url: https://crease.news/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crease.news/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crease.news/privacy/
- group: other
  title: ''
  type: Leadership
  url: https://crease.news/team/
- group: other
  title: ''
  type: RSSFeed
  url: https://crease.news/feed.xml
- group: other
  title: ''
  type: Sitemap
  url: https://crease.news/sitemap.xml
- group: other
  title: ''
  type: AIPolicy
  url: https://crease.news/ai-policy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://crease.news/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://crease.news/privacy/
- group: other
  title: ''
  type: AITransparency
  url: https://crease.news/content-credentials/
- group: commercial
  title: ''
  type: Pricing
  url: https://crease.news/api/agents/v1/data/catalog
created: '2026-12-23'
description: Crease is a cricket news site that publishes short, plain-language, AI-assisted summaries of the day's cricket news (Tests, ODIs, T20Is, franchise leagues, the women's game and the business of cricket), each linking to its original reporting. It is one of the single-topic publications operated by NewsGenie, Inc. (Mesa, Arizona) on its MogwAI Maestro platform, and exposes that network to software agents through an A2A 0.3.0 agent ("Crease · NewsGenie Agent"), a remote MCP server and a paid HTTPS research API with Stripe/MPP payments for previews, aggregate poll and coverage-trend data and sponsored campaigns.
image: https://crease.news/img/767693/hero.webp
json_schemas:
- name: PostApiSocialPollRequest
  property_count: 2
  slug: crease-news-post-api-social-poll-request
- name: PostApiSocialReactionsRequest
  property_count: 2
  slug: crease-news-post-api-social-reactions-request
- name: PostQuotesRequest
  property_count: 5
  slug: crease-news-post-quotes-request
jsonld:
- class_count: 1
  name: Crease News Context
  property_count: 5
  slug: crease-news-context
layout: provider
mcp_servers:
- description: Remote MCP server at crease.news over streamable HTTP requiring an API key; 16 tools listed.
  name: Crease MCP Server
  slug: newsgenie-maestro
modified: '2026-12-23'
name: Crease
nav: Providers
network: true
overview: 'Crease is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including MogwAI Maestro Research API, Social Participation API, and 2 more. Tagged areas include Company, News, Cricket, Sports, and Media.


  The Crease catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Crease''s developer surface includes authentication, documentation, support, pricing, and 29 more developer resources.'
plans:
- name: Crease Plans Pricing
  plan_count: 3
  slug: crease-news-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Crease Rate Limits
  slug: crease-news-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Crease API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: crease-news-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 19.5
      score: 23.9
      weight: 0.15
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.84
  coverage:
    artifact_dirs: 23
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 27.3
    discoverability: 81.7
    operational_transparency: 28.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Crease Authentication
  slug: crease-news-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Crease Domain Security
  slug: crease-news-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: crease-news-quote-purchase
  slug: crease-news-quote-purchase
  url: https://artifacts.apis.io/crease-news/skills/crease-news-quote-purchase.md
- name: crease-news-reader-poll
  slug: crease-news-reader-poll
  url: https://artifacts.apis.io/crease-news/skills/crease-news-reader-poll.md
slug: crease-news
tags:
- Company
- News
- Cricket
- Sports
- Media
- AI Agents
- A2A
- MCP
- Payments
website: https://crease.news/
---
