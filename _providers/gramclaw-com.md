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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Disabled-by-default, workspace-scoped API for eligible internal Telegram accounts.
  name: GramClaw Telegram API
  slug: gramclaw-telegram-api
- baseURL: https://gramclaw.com/api/v1
  baseurl_source: declared
  description: Disabled-by-default, workspace-scoped API for eligible internal Telegram accounts. It supports scoped reads, gated CRM/Pipeline operations, username start-chat, idempotent text or one-file message sen
  name: GramClaw Telegram API API
  slug: gramclaw-telegram-api-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/gramclaw-com/rules/gramclaw-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gramclaw-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gramclaw-com/json-ld/gramclaw-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gramclaw-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gramclaw-com/vocabulary/gramclaw-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gramclaw-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gramclaw-com/conventions/gramclaw-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gramclaw-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/gramclaw-com/conventions/gramclaw-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gramclaw-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/gramclaw-com/conformance/gramclaw-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gramclaw-com-conformance.yml
- group: operate
  href: https://artifacts.apis.io/gramclaw-com/rate-limits/gramclaw-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gramclaw-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gramclaw-com/plans/gramclaw-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gramclaw-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gramclaw-com/data-model/gramclaw-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gramclaw-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gramclaw-com/authentication/gramclaw-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gramclaw-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/gramclaw-com/errors/gramclaw-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gramclaw-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/gramclaw-com/llms/gramclaw-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gramclaw-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gramclaw-com/hosts/gramclaw-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gramclaw-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gramclaw.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://gramclaw.com/en/help
- group: auth
  title: ''
  type: Security
  url: https://gramclaw.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gramclaw.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gramclaw.com/en/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://gramclaw.com/en/docs/api
- group: company
  title: ''
  type: Blog
  url: https://gramclaw.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://gramclaw.com/en/help/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://gramclaw.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/gramclaw-com/security/gramclaw-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gramclaw-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gramclaw-com/security/gramclaw-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gramclaw-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gramclaw.com/
created: '2026-11-10'
description: GramClaw is a Telegram outreach platform that lets you run personalized campaigns and broadcasts from your own accounts, manage replies in a unified CRM inbox, and automate workflows using the Telegram MCP for Claude. It offers features such as campaign management, broadcast messaging, reply handling, and integration with AI tools, targeting businesses seeking to engage audiences on Telegram.
image: https://gramclaw.com/og-default.png
json_schemas:
- name: AttachmentSendRequest
  property_count: 4
  slug: gramclaw-com-attachment-send-request
- name: CreateCampaignRequest
  property_count: 9
  slug: gramclaw-com-create-campaign-request
- name: ReadStateRequest
  property_count: 2
  slug: gramclaw-com-read-state-request
- name: SendRequest
  property_count: 3
  slug: gramclaw-com-send-request
- name: StartChatRequest
  property_count: 2
  slug: gramclaw-com-start-chat-request
jsonld:
- class_count: 6
  name: Gramclaw Com Context
  property_count: 17
  slug: gramclaw-com-context
layout: provider
modified: '2026-11-10'
name: GramClaw
nav: Providers
network: true
overview: 'GramClaw publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Telegram API API, and 1 more. Tagged areas include Telegram, Outreach, Marketing, Automation, and MCP.


  The GramClaw catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GramClaw''s developer surface includes authentication, support, pricing, documentation, engineering blog, getting-started guide, API reference, and 18 more developer resources.'
plans:
- name: GramClaw Plans Pricing
  plan_count: 2
  slug: gramclaw-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: GramClaw Rate Limits
  slug: gramclaw-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: GramClaw API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 3
  slug: gramclaw-com-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.81
  coverage:
    artifact_dirs: 23
    catalog_earned: 73.8
    catalog_earned_first_party: 16.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 28.6
  previous_composite: 47.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gramclaw-com/gramclaw-com-2026-12-08T213108.png
security:
- kind: authentication
  name: GramClaw Authentication
  slug: gramclaw-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: GramClaw Domain Security
  slug: gramclaw-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GramClaw Vulnerability Disclosure
  slug: gramclaw-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: gramclaw-com
tags:
- Telegram
- Outreach
- Marketing
- Automation
- MCP
website: https://gramclaw.com/
---
