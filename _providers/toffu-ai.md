---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://async-api.toffu.ai
  baseurl_source: declared
  description: Toffu AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Toffu AI API
  slug: toffu-ai-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/toffu-ai/plans/toffu-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toffu-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/toffu-ai/rules/toffu-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/toffu-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/toffu-ai/json-ld/toffu-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toffu-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/toffu-ai/vocabulary/toffu-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toffu-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toffu-ai/data-model/toffu-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toffu-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/toffu-ai/conformance/toffu-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toffu-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toffu-ai/llms/toffu-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toffu-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/toffu-ai/a2a/toffu-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/toffu-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/toffu-ai/well-known/toffu-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toffu-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/toffu-ai/hosts/toffu-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toffu-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/toffu-ai/vendors/toffu-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toffu-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://toffu.ai/tools/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toffu.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.toffu.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://toffu.ai/academy/getting-started
- group: auth
  href: https://artifacts.apis.io/toffu-ai/security/toffu-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toffu-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toffu.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://toffu.ai/pricing
- group: auth
  title: ''
  type: TrustCenter
  url: https://toffu.ai/trust-center
- group: company
  title: ''
  type: Blog
  url: https://toffu.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://toffu.ai/account/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toffu.ai/privacy
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are HTML with no machine‑readable OpenAPI or other contract discovered.
  evidence:
  - status: 200
    url: https://toffu.ai/academy/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Toffu AI provides an AI‑powered paid‑media automation platform for agencies. It monitors client campaigns across major ad networks, executes optimizations approved by teams, and generates ready‑to‑share reports. The service integrates with Google Ads, Meta Ads, Bing Ads, TikTok, LinkedIn, and more, offering workflow automation, performance insights, and a centralized AI assistant to streamline media operations for agencies and marketers.
image: https://toffu.ai/og.png
json_schemas:
- name: PostSendMessageRequest
  property_count: 1
  slug: toffu-ai-post-send-message-request
jsonld:
- class_count: 1
  name: Toffu Ai Context
  property_count: 1
  slug: toffu-ai-context
layout: provider
modified: '2026-11-26'
name: Toffu AI
nav: Providers
network: true
overview: 'Toffu AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Artificial Intelligence, Marketing, Automation, and Paid Media.


  The Toffu AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Toffu AI''s developer surface includes getting-started guide, pricing, engineering blog, support, and 18 more developer resources.'
plans:
- name: Toffu AI Plans Pricing
  plan_count: 5
  slug: toffu-ai-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Toffu AI API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: toffu-ai-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 31.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.2
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 19.2
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toffu AI Domain Security
  slug: toffu-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toffu-ai
tags:
- Advertising
- Artificial Intelligence
- Marketing
- Automation
- Paid Media
website: https://toffu.ai/
---
