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
  href: https://artifacts.apis.io/seaready-net/plans/seaready-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seaready-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/seaready-net/llms/seaready-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seaready-net-llms.txt
- group: other
  href: https://artifacts.apis.io/seaready-net/hosts/seaready-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seaready-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/seaready-net/vendors/seaready-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seaready-net-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://seaready.net/login
- group: auth
  href: https://artifacts.apis.io/seaready-net/security/seaready-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seaready-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seaready.net/
- group: docs
  title: ''
  type: Documentation
  url: https://seaready.net/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://seaready.net/demos
- group: operate
  title: ''
  type: Support
  url: https://seaready.net/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seaready.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seaready.net/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://seaready.net/buy
created: '2026-11-23'
description: SeaReady provides a digital platform for maritime inspection readiness, offering tools for SIRE 2.0, RightShip, CDI, OVID, and other class and port state control surveys. Ship owners and managers can license the service per vessel, access AI‑driven inspection checklists, dashboards, and compliance guidance, helping them stay audit‑ready and reduce downtime.
image: https://seaready.net/og.png
layout: provider
modified: '2026-11-23'
name: SeaReady
nav: Providers
network: true
overview: 'SeaReady is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Maritime, Inspection, Compliance, and Software-as-a-Service.


  SeaReady''s developer surface includes documentation, getting-started guide, support, pricing, and 9 more developer resources.'
plans:
- name: SeaReady Plans Pricing
  plan_count: 9
  slug: seaready-net-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 23.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.34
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: SeaReady Domain Security
  slug: seaready-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seaready-net
tags:
- Company
- Maritime
- Inspection
- Compliance
- Software-as-a-Service
website: https://seaready.net/
---
