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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/permitsnag-com/plans/permitsnag-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/permitsnag-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/permitsnag-com/llms/permitsnag-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/permitsnag-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/permitsnag-com/well-known/permitsnag-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/permitsnag-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/permitsnag-com/hosts/permitsnag-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/permitsnag-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/permitsnag-com/vendors/permitsnag-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/permitsnag-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://permitsnag.com/login
- group: other
  title: ''
  type: Leadership
  url: https://permitsnag.com/about/team
- group: auth
  href: https://artifacts.apis.io/permitsnag-com/security/permitsnag-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/permitsnag-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://permitsnag.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://permitsnag.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://permitsnag.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://permitsnag.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://permitsnag.com/developers
- group: operate
  title: ''
  type: Support
  url: https://permitsnag.com/help
coverage:
  checked: '2026-11-20'
  detail: Developer portal provides HTML docs but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found.
  evidence:
  - status: 200
    url: https://permitsnag.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PermitSnag provides real‑time cancellation alerts and availability monitoring for backcountry permits, campsites, and park reservations across the United States, Canada, New Zealand, and Australia. Users receive instant notifications via web, email, SMS, or push when a spot opens, helping them secure high‑demand permits quickly. The service also offers lottery odds calculators, price plans, and community tools for tracking and sharing outdoor adventures.
image: https://permitsnag.com/images/og/og-image.jpg
layout: provider
modified: '2026-11-20'
name: PermitSnag
nav: Providers
network: true
overview: 'PermitSnag is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Outdoors, Permits, Alerts, Camping, and Travel.


  PermitSnag''s developer surface includes pricing, documentation, support, and 11 more developer resources.'
plans:
- name: PermitSnag Plans Pricing
  plan_count: 6
  slug: permitsnag-com-plans-pricing
random_paper: 6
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
    base: 20.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.7
  coverage:
    artifact_dirs: 9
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
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PermitSnag Domain Security
  slug: permitsnag-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: permitsnag-com
tags:
- Outdoors
- Permits
- Alerts
- Camping
- Travel
website: https://permitsnag.com/
---
