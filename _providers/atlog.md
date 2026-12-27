---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/atlog/llms/atlog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atlog-llms.txt
- group: other
  href: https://artifacts.apis.io/atlog/hosts/atlog-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlog-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlog/vendors/atlog-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlog-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.atlog.ai/
- group: start
  title: ''
  type: Login
  url: https://app.atlog.ai/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atlog.ai/privacy
- group: other
  title: ''
  type: CaseStudies
  url: https://www.atlog.ai/customers
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.atlog.ai/llms.txt
- group: other
  title: ''
  type: Email
  url: mailto:founders@atlog.ai
- group: auth
  href: https://artifacts.apis.io/atlog/security/atlog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlog-domain-security.yml
created: '2026-12-09'
description: Atlog is a Y Combinator-backed voice AI company (founded 2024) that automates outbound and inbound phone calls for collections, payment reminders, welcome calls, document follow-up, 24/7 reception and customer service. Its AI voice agents are built to operate within TCPA, FDCPA and state-level calling rules, and its 'promptless' approach compiles agent behavior from a company's existing policies and call recordings, with campaigns, call outcomes, call review and text follow-up managed in the app.atlog.ai web console. Atlog does not publish a public developer API or API documentation on its website.
image: https://www.atlog.ai/og-image.png
layout: provider
modified: '2026-12-09'
name: Atlog
nav: Providers
network: true
overview: Atlog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice AI, Artificial Intelligence, Collection, and Customer Service.
plans:
- name: Atlog Plans Pricing
  plan_count: 0
  slug: atlog-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Atlog Rate Limits
  slug: atlog-rate-limits
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 17.9
      score: 7.3
      weight: 0.15
    base: 9.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Atlog Domain Security
  slug: atlog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atlog
tags:
- Company
- Voice AI
- Artificial Intelligence
- Collection
- Customer Service
- Call Automation
- Compliance
- Y Combinator
website: https://www.atlog.ai/
---
