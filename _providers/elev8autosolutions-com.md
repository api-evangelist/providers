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
  href: https://artifacts.apis.io/elev8autosolutions-com/plans/elev8autosolutions-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elev8autosolutions-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/elev8autosolutions-com/hosts/elev8autosolutions-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elev8autosolutions-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/elev8autosolutions-com/vendors/elev8autosolutions-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elev8autosolutions-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.elev8automotive.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.elev8automotive.com/template-info/changelog
- group: auth
  href: https://artifacts.apis.io/elev8autosolutions-com/security/elev8autosolutions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elev8autosolutions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elev8autosolutions.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.elev8automotive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.elev8automotive.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.elev8automotive.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.elev8automotive.com/plans
- group: operate
  title: ''
  type: Support
  url: https://www.elev8automotive.com/contact
created: '2026-10-25'
description: EAS Innovations Inc, operating under the brand Elev8, provides a comprehensive dealer management system for automotive dealerships. Their platform streamlines operations across accounting, inventory, CRM, loan servicing, and more, targeting independent auto dealers and finance companies. Elev8 offers real‑time data, integrated tools, and cloud‑based access to improve efficiency and growth.
layout: provider
modified: '2026-10-25'
name: EAS Innovations Inc
nav: Providers
network: true
overview: 'EAS Innovations Inc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Dealer Management, Software-as-a-Service, B2B, and Platform.


  EAS Innovations Inc''s developer surface includes changelog, documentation, getting-started guide, pricing, support, and 7 more developer resources.'
plans:
- name: EAS Innovations Inc Plans Pricing
  plan_count: 2
  slug: elev8autosolutions-com-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elev8autosolutions-com/elev8autosolutions-com-2026-11-03T131419.png
security:
- kind: domain-security
  name: EAS Innovations Inc Domain Security
  slug: elev8autosolutions-com-domain-security
  summary_line: TLSv1.3
slug: elev8autosolutions-com
tags:
- Automotive
- Dealer Management
- Software-as-a-Service
- B2B
- Platform
- Company
website: https://elev8autosolutions.com
---
