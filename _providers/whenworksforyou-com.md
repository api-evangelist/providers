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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/whenworksforyou-com/plans/whenworksforyou-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whenworksforyou-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/whenworksforyou-com/llms/whenworksforyou-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whenworksforyou-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/whenworksforyou-com/well-known/whenworksforyou-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whenworksforyou-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/whenworksforyou-com/hosts/whenworksforyou-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whenworksforyou-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/whenworksforyou-com/vendors/whenworksforyou-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whenworksforyou-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/whenworksforyou-com/security/whenworksforyou-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whenworksforyou-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whenworksforyou.com/
- group: docs
  title: ''
  type: Documentation
  url: https://whenworksforyou.com/help
- group: docs
  title: ''
  type: APIReference
  url: https://whenworksforyou.com/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://whenworksforyou.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whenworksforyou.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whenworksforyou.com/privacy
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are HTML rendered by JavaScript with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://whenworksforyou.com/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Piranga Consulting, LLC operates When Works For You, a free group scheduling poll service that lets users create polls to find optimal meeting dates without requiring accounts or group chat chaos. The platform offers both a free forever tier and paid autopilot features that handle invitations and reminders via email. It is owned by Piragua Consulting, LLC and provides transparent privacy and terms pages.
image: https://whenworksforyou.com/og-card.png
layout: provider
modified: '2026-11-28'
name: Piragua Consulting, LLC
nav: Providers
network: true
overview: 'Piragua Consulting, LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Piragua Consulting, LLC''s developer surface includes documentation, API reference, pricing, and 9 more developer resources.'
plans:
- name: Piragua Consulting, LLC Plans Pricing
  plan_count: 2
  slug: whenworksforyou-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Piragua Consulting, LLC Domain Security
  slug: whenworksforyou-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whenworksforyou-com
tags:
- Company
website: https://whenworksforyou.com/
---
