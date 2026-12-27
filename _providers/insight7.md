---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/insight7/plans/insight7-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insight7-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/insight7/llms/insight7-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insight7-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insight7.io/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://insight7.io/help-center/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insight7.io/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://insight7.io/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://insight7.io/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://insight7.io/changelog/
- group: company
  title: ''
  type: Blog
  url: https://insight7.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://insight7.io/nigeria/onboarding-kyc-completion/
- group: other
  href: https://artifacts.apis.io/insight7/hosts/insight7-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/insight7-hosts.yml
- group: auth
  href: https://artifacts.apis.io/insight7/security/insight7-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insight7-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insight7.io
coverage:
  checked: '2026-12-23'
  detail: OpenAPI endpoint https://api.insight7.io/openapi.json returned no data, and no spec was discovered on the provider's documentation site.
  evidence:
  - status: no response
    url: https://api.insight7.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Insight7 provides an AI‑powered contact‑center platform that automates and augments customer interactions across calls, emails, and chats. Their solution scores, guides, and trains human agents, delivering real‑time insights and workflow automation to improve service quality and efficiency. The platform is built for enterprises seeking to enhance support operations with intelligent routing, sentiment analysis, and performance analytics.
image: https://insight7.io/wp-content/uploads/2026/10/Faces-·-glass-orbs-link-preview-1200×630@2x-1.webp?wsr
layout: provider
modified: '2026-12-04'
name: Insight7
nav: Providers
network: true
overview: 'Insight7 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Contact Center, Customer Service, Automation, and Enterprise.


  Insight7''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, and 8 more developer resources.'
plans:
- name: Insight7 Plans Pricing
  plan_count: 3
  slug: insight7-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 21.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.43
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 19.5
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insight7/insight7-2026-12-08T220731.png
security:
- kind: domain-security
  name: Insight7 Domain Security
  slug: insight7-domain-security
  summary_line: TLSv1.2 · DMARC
slug: insight7
tags:
- Artificial Intelligence
- Contact Center
- Customer Service
- Automation
- Enterprise
website: https://insight7.io
---
