---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/quibbly-co/plans/quibbly-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quibbly-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/quibbly-co/llms/quibbly-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quibbly-co-llms.txt
- group: other
  href: https://artifacts.apis.io/quibbly-co/hosts/quibbly-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quibbly-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/quibbly-co/vendors/quibbly-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quibbly-co-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://quibbly.co/support
- group: start
  title: ''
  type: Login
  url: https://quibbly.co/login
- group: auth
  href: https://artifacts.apis.io/quibbly-co/security/quibbly-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quibbly-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quibbly.co/
- group: docs
  title: ''
  type: Documentation
  url: https://quibbly.co/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://quibbly.co/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quibbly.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quibbly.co/terms
coverage:
  checked: '2026-11-22'
  detail: Documentation pages exist but provide no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://quibbly.co/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Quibbly is a video messaging platform that integrates deeply with LinkedIn, offering tools for sending personalized video and voice notes, tracking engagement, and automating follow‑ups. Backed by Mucker Capital, it targets B2B sales teams with plans ranging from a free trial to enterprise tiers, providing inbox sync, AI assistants, and analytics to improve outreach efficiency.
image: https://quibbly.co/og/home
layout: provider
modified: '2026-11-22'
name: Quibbly
nav: Providers
network: true
overview: 'Quibbly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video Messaging, LinkedIn Integration, Sales Enablement, B2B SaaS, and AI Assistant.


  Quibbly''s developer surface includes support, documentation, pricing, and 9 more developer resources.'
plans:
- name: Quibbly Plans Pricing
  plan_count: 3
  slug: quibbly-co-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 17.9
      score: 9.6
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quibbly Domain Security
  slug: quibbly-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quibbly-co
tags:
- Video Messaging
- LinkedIn Integration
- Sales Enablement
- B2B SaaS
- AI Assistant
website: https://quibbly.co/
---
