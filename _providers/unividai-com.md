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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  title: ''
  type: Support
  url: https://unividai.com/support
- group: commercial
  href: https://artifacts.apis.io/unividai-com/plans/unividai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unividai-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/unividai-com/llms/unividai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unividai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/unividai-com/well-known/unividai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unividai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unividai-com/hosts/unividai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unividai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unividai-com/vendors/unividai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unividai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unividai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unividai.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/unividai-com/security/unividai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unividai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unividai.com
- group: docs
  title: ''
  type: Documentation
  url: https://unividai.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://unividai.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://unividai.com/#studio
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://unividai.com/mcp
  - status: 200
    url: https://unividai.com
  reason: partner-login
  state: gated
created: '2026-12-23'
description: unividai.com offers an AI‑powered video editor that lets users upload a short product clip, swap the product, change colours, sets or packaging, and render up to six variations from a single take. The service provides a free preview frame, supports multiple languages, and includes a quick‑start studio interface for easy editing.
image: https://unividai.com/og.jpg
layout: provider
modified: '2026-12-23'
name: unividai.com
nav: Providers
network: true
overview: 'unividai.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Editing, Product, and Automation.


  unividai.com''s developer surface includes support, documentation, pricing, getting-started guide, and 9 more developer resources.'
plans:
- name: unividai.com Plans Pricing
  plan_count: 9
  slug: unividai-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.73
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: unividai.com Domain Security
  slug: unividai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unividai-com
tags:
- Artificial Intelligence
- Video
- Editing
- Product
- Automation
- Company
website: https://unividai.com
---
