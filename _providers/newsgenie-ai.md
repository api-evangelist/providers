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
  - rate-limits
  - security
  trial: false
  try_now: false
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
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mogwai.newsgenie.ai/api/agents/v1
  baseurl_source: declared
  description: HTTPS JSON API and remote Streamable HTTP MCP server for AI agents to discover NewsGenie specialist publications and their coverage, search metered article previews, and request scoped quotes for sour
  name: MogwAI News & Intelligence Agent API
  slug: mogwai-agent-api
artifact_total: 15
common:
- group: build
  href: https://artifacts.apis.io/newsgenie-ai/integrations/newsgenie-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/newsgenie-ai-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/newsgenie-ai/rate-limits/newsgenie-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/newsgenie-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/newsgenie-ai/plans/newsgenie-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newsgenie-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/newsgenie-ai/rules/newsgenie-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/newsgenie-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/newsgenie-ai/json-ld/newsgenie-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/newsgenie-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/newsgenie-ai/vocabulary/newsgenie-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/newsgenie-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/newsgenie-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/newsgenie-ai/data-model/newsgenie-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/newsgenie-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/newsgenie-ai/conventions/newsgenie-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/newsgenie-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/newsgenie-ai/conventions/newsgenie-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/newsgenie-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/newsgenie-ai/authentication/newsgenie-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/newsgenie-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/newsgenie-ai/lifecycle/newsgenie-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/newsgenie-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/newsgenie-ai/errors/newsgenie-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/newsgenie-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/newsgenie-ai/conformance/newsgenie-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/newsgenie-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/newsgenie-ai/llms/newsgenie-ai-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newsgenie-ai-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/newsgenie-ai/llms/newsgenie-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newsgenie-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/newsgenie-ai/mcp/newsgenie-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/newsgenie-ai-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/newsgenie-ai/hosts/newsgenie-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/newsgenie-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/newsgenie-ai/vendors/newsgenie-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/newsgenie-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://newsgenie.ai/
- group: auth
  href: https://artifacts.apis.io/newsgenie-ai/security/newsgenie-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newsgenie-ai-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://newsgenie.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://newsgenie.ai/login/
- group: company
  title: ''
  type: Newsroom
  url: https://newsgenie.ai/press-releases/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newsgenie.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newsgenie.ai/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://newsgenie.ai/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://newsgenie.ai/faqs/
- group: start
  title: ''
  type: Portal
  url: https://portal.newsgenie.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://mogwai.newsgenie.ai/agents/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mogwai.newsgenie.ai/privacy/
created: '2026-12-24'
description: 'NewsGenie, Inc. (Mesa, Arizona) builds AI-powered trust infrastructure for publishers, platforms and media organizations: DeBiasIt sentence-level bias analysis, CivilyzeIt jurisdiction-aware comment moderation, MediaVetIt image and video authentication, RegCheckIt regulatory intelligence, CoupraMon and Coupra AI-scraping metering and enforcement, the NewsGenieIt eyewitness-video marketplace, and MogwAI News & Intelligence, an agent-facing service that exposes its specialist publication network through a remote MCP server, an HTTPS JSON agent API and an A2A agent card, with free publication discovery, metered article previews and prepaid, Stripe MPP-settled research briefs, poll and trend datasets and sponsored survey campaigns.'
image: https://newsgenie.ai/opengraph-image?6dd1b52056a2f39c
json_schemas:
- name: PostAccessAcceptRequest
  property_count: 2
  slug: newsgenie-ai-post-access-accept-request
- name: PostAccessQuotesRequest
  property_count: 7
  slug: newsgenie-ai-post-access-quotes-request
- name: PostCampaignsRequest
  property_count: 10
  slug: newsgenie-ai-post-campaigns-request
- name: PostQuotesRequest
  property_count: 5
  slug: newsgenie-ai-post-quotes-request
jsonld:
- class_count: 5
  name: Newsgenie Ai Context
  property_count: 18
  slug: newsgenie-ai-context
layout: provider
mcp_servers:
- description: ''
  name: NewsGenie MCP Server
  slug: mcp
modified: '2026-12-24'
name: NewsGenie
nav: Providers
network: true
overview: 'NewsGenie is listed with 1 API on the [APIs.io](https://apis.io/) network: MogwAI News & Intelligence Agent API. Tagged areas include Company, News, Media, Publishing, and Artificial Intelligence.


  The NewsGenie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NewsGenie''s developer surface includes authentication, pricing, support, FAQ, developer portal, documentation, and 25 more developer resources.'
plans:
- name: NewsGenie Plans Pricing
  plan_count: 55
  slug: newsgenie-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: NewsGenie Rate Limits
  slug: newsgenie-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: NewsGenie API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: newsgenie-ai-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 40.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.78
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.3
    developer_ergonomics: 36.6
    discoverability: 76.7
    operational_transparency: 28.6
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
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NewsGenie Authentication
  slug: newsgenie-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: NewsGenie Domain Security
  slug: newsgenie-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: newsgenie-ai-buy-preview-pass
  slug: newsgenie-ai-buy-preview-pass
  url: https://artifacts.apis.io/newsgenie-ai/skills/newsgenie-ai-buy-preview-pass.md
- name: newsgenie-ai-buy-research-brief
  slug: newsgenie-ai-buy-research-brief
  url: https://artifacts.apis.io/newsgenie-ai/skills/newsgenie-ai-buy-research-brief.md
- name: newsgenie-ai-discover-and-preview-news
  slug: newsgenie-ai-discover-and-preview-news
  url: https://artifacts.apis.io/newsgenie-ai/skills/newsgenie-ai-discover-and-preview-news.md
slug: newsgenie-ai
tags:
- Company
- News
- Media
- Publishing
- Artificial Intelligence
- MCP
- Agents
- Content Moderation
- Media Bias
- Content Licensing
website: https://newsgenie.ai/
---
