---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
api_count: 1
apis:
- description: WhatsApp bulk messaging platform API (REST) providing messaging, webhooks, and automation.
  name: uni-msg
  slug: uni-msg
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/uni-msg-com/plans/uni-msg-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uni-msg-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/uni-msg-com/llms/uni-msg-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uni-msg-com-llms.txt
- group: other
  href: https://artifacts.apis.io/uni-msg-com/hosts/uni-msg-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uni-msg-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/uni-msg-com/vendors/uni-msg-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uni-msg-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uni-msg.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.uni-msg.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uni-msg.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://uni-msg.com/login
- group: auth
  href: https://artifacts.apis.io/uni-msg-com/security/uni-msg-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uni-msg-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uni-msg.com/
- group: docs
  title: ''
  type: Documentation
  url: https://uni-msg.com/dashboard/docs
- group: company
  title: ''
  type: Blog
  url: https://uni-msg.com/blog
- group: commercial
  href: https://artifacts.apis.io/uni-msg-com/terms/uni-msg-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uni-msg-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uni-msg-com/privacy/uni-msg-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uni-msg-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uni-msg-com/eligibility/uni-msg-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uni-msg-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/uni-msg-com/ai-preferences/uni-msg-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/uni-msg-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/uni-msg-com/data-license/uni-msg-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uni-msg-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: Documentation pages are rendered via JavaScript and contain no machine‑readable OpenAPI or AsyncAPI spec.
  evidence:
  - status: 200
    url: https://uni-msg.com/dashboard/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-31'
description: uni-msg provides a WhatsApp bulk messaging platform with a unified inbox, AI conversation insights, a full REST API and webhooks, enabling users to connect their own numbers quickly without Meta approval, per‑message fees, or bans, and includes automation workflows, multi‑device support, and built‑in warm‑up controls.
image: https://uni-msg.com/icon.png
layout: provider
modified: '2026-10-31'
name: uni-msg-com
nav: Providers
network: true
overview: 'uni-msg-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Messaging, WhatsApp, Automation, and Bulk Messaging.


  uni-msg-com''s developer surface includes support, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: uni-msg-com Plans Pricing
  plan_count: 5
  slug: uni-msg-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 22.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.76
  coverage:
    artifact_dirs: 26
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    conformance: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uni-msg-com/uni-msg-com-2026-11-03T145417.png
security:
- kind: authentication
  name: uni-msg-com Authentication
  slug: uni-msg-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: uni-msg-com Domain Security
  slug: uni-msg-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uni-msg-com
tags:
- Messaging
- WhatsApp
- Automation
- Bulk Messaging
website: https://uni-msg.com/
---
