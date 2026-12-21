---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-20'
api_count: 1
apis:
- baseURL: https://api.otobiz.ai
  baseurl_source: declared
  description: Otobiz API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Otobiz API
  slug: otobiz-ai-api
artifact_total: 15
asyncapis:
- description: ''
  name: Otobiz Ai Webhooks
  slug: otobiz-ai-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/otobiz-ai/rate-limits/otobiz-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/otobiz-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/otobiz-ai/plans/otobiz-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/otobiz-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/rules/otobiz-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/otobiz-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/json-ld/otobiz-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/otobiz-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/otobiz-ai/vocabulary/otobiz-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/otobiz-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/asyncapi/otobiz-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/otobiz-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/data-model/otobiz-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/otobiz-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/otobiz-ai/cli/otobiz-ai-cli.yml
  title: ''
  type: CLI
  url: cli/otobiz-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/conventions/otobiz-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/otobiz-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/conventions/otobiz-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/otobiz-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/security/otobiz-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/otobiz-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/authentication/otobiz-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/otobiz-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/otobiz-ai/conformance/otobiz-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/otobiz-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/otobiz-ai/llms/otobiz-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/otobiz-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/well-known/otobiz-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/otobiz-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/well-known/otobiz-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/otobiz-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/otobiz-ai/well-known/otobiz-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/otobiz-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/otobiz-ai/hosts/otobiz-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/otobiz-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/otobiz-ai/vendors/otobiz-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/otobiz-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://otobiz.ai/glossary/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://otobiz.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://otobiz.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://otobiz.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://otobiz.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://otobiz.ai/developers
- group: company
  title: ''
  type: Blog
  url: https://otobiz.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://otobiz.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/security/otobiz-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/otobiz-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/otobiz-ai/security/otobiz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otobiz-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otobiz.ai
- group: docs
  title: ''
  type: Documentation
  url: https://otobiz.ai/docs
coverage:
  checked: '2026-12-15'
  detail: Documentation pages are rendered as HTML with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://otobiz.ai/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Otobiz (otobiz.ai) provides agentic social media automation, enabling auto direct messages, scheduled posts, and a unified inbox across 13 channels including Instagram, TikTok, and others. Co‑founded by Shraddha Agarwal, the platform leverages AI to streamline engagement and marketing workflows for creators and brands.
image: https://otobiz.ai/og/en/home
json_schemas:
- name: GetV1AutomationsCatalogResponse
  property_count: 3
  slug: otobiz-ai-get-v1-automations-catalog-response
- name: PostApiV1CustomerEventsRequest
  property_count: 4
  slug: otobiz-ai-post-api-v1-customer-events-request
- name: PostCustomerEventsRequest
  property_count: 4
  slug: otobiz-ai-post-customer-events-request
- name: PostV1AutomationsTemplatesStoryReplyDmInstallRequest
  property_count: 4
  slug: otobiz-ai-post-v1-automations-templates-story-reply-dm-install-request
- name: PostV1AutomationsValidationsRequest
  property_count: 3
  slug: otobiz-ai-post-v1-automations-validations-request
- name: PostV1PostsRequest
  property_count: 3
  slug: otobiz-ai-post-v1-posts-request
jsonld:
- class_count: 21
  name: Otobiz Ai Context
  property_count: 29
  slug: otobiz-ai-context
layout: provider
modified: '2026-12-15'
name: Otobiz
nav: Providers
network: true
overview: 'Otobiz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media Automation, Unified Inbox, Creator Tools, Business Messaging, and AI Agents.


  The Otobiz catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Otobiz''s developer surface includes CLI, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 24 more developer resources.'
plans:
- name: Otobiz Plans Pricing
  plan_count: 4
  slug: otobiz-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Otobiz Rate Limits
  slug: otobiz-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Otobiz API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: otobiz-ai-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    base: 46.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.94
  coverage:
    artifact_dirs: 21
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 58.1
    discoverability: 83.9
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Otobiz Authentication
  slug: otobiz-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Otobiz Domain Security
  slug: otobiz-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Otobiz Vulnerability Disclosure
  slug: otobiz-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: otobiz-ai
tags:
- Social Media Automation
- Unified Inbox
- Creator Tools
- Business Messaging
- AI Agents
- Scheduler
website: https://otobiz.ai
---
