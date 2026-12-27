---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for YOUB endurance coaching platform
  name: YOUB API
  slug: youb-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/youb-app/plans/youb-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/youb-app-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/youb-app/security/youb-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/youb-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/youb-app/llms/youb-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/youb-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/youb-app/well-known/youb-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/youb-app-security.txt
- group: agent
  href: https://artifacts.apis.io/youb-app/well-known/youb-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/youb-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/youb-app/hosts/youb-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/youb-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/youb-app/vendors/youb-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/youb-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://youb.app/en/legal-notice/
- group: operate
  title: ''
  type: Support
  url: https://youb.app/en/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://youb.app/en/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://youb.app/en/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://youb.app/en/docs/
- group: company
  title: ''
  type: Blog
  url: https://youb.app/en/blog/
- group: auth
  href: https://artifacts.apis.io/youb-app/security/youb-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/youb-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/youb-app/security/youb-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youb-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://youb.app/
coverage:
  checked: '2026-11-29'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://youb.app/en/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: YOUB provides an AI-powered endurance coaching platform that adapts training plans to athletes' daily life, integrating data from wearables and apps like Garmin, Strava, and Whoop. The service offers personalized running, cycling, triathlon, and other sport plans, with real‑time adjustments based on sleep, HRV, and performance metrics. Users interact via chat to receive guidance, track progress, and access tools such as pace converters and gear calculators, all while ensuring GDPR compliance and data privacy.
image: https://youb.app/og-image-en-1200x630.jpg
layout: provider
modified: '2026-11-28'
name: YOUB
nav: Providers
network: true
overview: 'YOUB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Coaching, Endurance, Wearables, and Sports.


  YOUB''s developer surface includes support, pricing, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: YOUB Plans Pricing
  plan_count: 1
  slug: youb-app-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 20.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: YOUB Domain Security
  slug: youb-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: YOUB Vulnerability Disclosure
  slug: youb-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: youb-app
tags:
- Artificial Intelligence
- Coaching
- Endurance
- Wearables
- Sports
website: https://youb.app/
---
