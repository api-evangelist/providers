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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Awesomic provides on‑demand senior design talent via a subscription model.
  name: Awesomic API
  slug: awesomic-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/awesomic/plans/awesomic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awesomic-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/awesomic/llms/awesomic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awesomic-llms.txt
- group: auth
  href: https://artifacts.apis.io/awesomic/well-known/awesomic-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/awesomic-support-security.txt
- group: agent
  href: https://artifacts.apis.io/awesomic/well-known/awesomic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/awesomic-well-known.yml
- group: other
  href: https://artifacts.apis.io/awesomic/hosts/awesomic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awesomic-hosts.yml
- group: other
  href: https://artifacts.apis.io/awesomic/vendors/awesomic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/awesomic-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.awesomic.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.awesomic.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.awesomic.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.awesomic.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.awesomic.com/blog
- group: auth
  href: https://artifacts.apis.io/awesomic/security/awesomic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awesomic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.awesomic.com/?ref=yc
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found at https://api.awesomic.com (connection failed)
  evidence:
  - status: failed
    url: https://api.awesomic.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Awesomic provides on‑demand senior design talent through a subscription model, matching vetted human designers with businesses for fixed‑monthly design tasks. Clients receive dedicated designers who own the work, with rapid turnaround and a focus on branding, UI/UX, marketing assets, and AI‑enhanced creative tools. Backed by Y Combinator, Awesomic aims to streamline the design workflow for startups and enterprises alike, offering transparent pricing and a curated talent pool.
image: https://www.awesomic.com/images/og-image.jpg
layout: provider
modified: '2026-12-10'
name: Awesomic
nav: Providers
network: true
overview: 'Awesomic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Subscription, AI Tools, and Marketplace.


  Awesomic''s developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Awesomic Plans Pricing
  plan_count: 7
  slug: awesomic-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 20.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 21.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Awesomic Domain Security
  slug: awesomic-domain-security
  summary_line: TLSv1.3 · HSTS
slug: awesomic
tags:
- Company
- Design
- Subscription
- AI Tools
- Marketplace
website: https://www.awesomic.com/?ref=yc
---
