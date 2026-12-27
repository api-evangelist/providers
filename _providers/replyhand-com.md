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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI agent for WhatsApp, Instagram, Messenger, website chat and phone calls
  name: Replyhand API
  slug: replyhand-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/replyhand-com/llms/replyhand-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replyhand-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/replyhand-com/well-known/replyhand-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/replyhand-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/replyhand-com/hosts/replyhand-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/replyhand-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/replyhand-com/vendors/replyhand-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/replyhand-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/replyhand-com/security/replyhand-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replyhand-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://replyhand.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://replyhand.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://replyhand.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://replyhand.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://replyhand.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://replyhand.com/signup
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://replyhand.com/mcp
  - status: 200
    url: https://replyhand.com/
  reason: partner-login
  state: gated
created: '2026-11-23'
description: Replyhand provides an AI-powered customer communication platform that automates responses across WhatsApp, Instagram, Messenger, website chat, and phone calls. It learns a business’s products, prices, and policies from its website and catalog, enabling instant, personalized replies 24/7. The service helps sales and support teams handle inquiries, capture leads, and maintain conversation histories, while offering a no‑code setup that connects channels in minutes. Replyhand aims to improve response speed, increase conversions, and reduce support workload for e‑commerce merchants.
image: https://replyhand.com/brand/replyhand/og-image-en.png?v=2
layout: provider
modified: '2026-11-23'
name: Replyhand
nav: Providers
network: true
overview: 'Replyhand is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Customer Service, E-Commerce, Automation, and Messaging.


  Replyhand''s developer surface includes pricing, support, signup flow, and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Replyhand Domain Security
  slug: replyhand-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: replyhand-com
tags:
- Artificial Intelligence
- Customer Service
- E-Commerce
- Automation
- Messaging
website: https://replyhand.com/
---
