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
  href: https://artifacts.apis.io/nippy-host/plans/nippy-host-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nippy-host-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nippy-host/llms/nippy-host-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nippy-host-llms.txt
- group: agent
  href: https://artifacts.apis.io/nippy-host/well-known/nippy-host-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nippy-host-well-known.yml
- group: other
  href: https://artifacts.apis.io/nippy-host/hosts/nippy-host-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nippy-host-hosts.yml
- group: other
  href: https://artifacts.apis.io/nippy-host/vendors/nippy-host-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nippy-host-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nippy-host/security/nippy-host-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nippy-host-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nippy.host/
- group: start
  title: ''
  type: Login
  url: https://nippy.host/login
- group: commercial
  title: ''
  type: Pricing
  url: https://nippy.host/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nippy.host/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nippy.host/terms
- group: operate
  title: ''
  type: Support
  url: https://nippy.host/help
coverage:
  checked: '2026-11-19'
  detail: Homepage loads JavaScript and provides no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://nippy.host
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Nippy.host is a web hosting service that lets users publish HTML sites, images, and files quickly. It offers a free tier for basic uploads and paid plans for larger storage, custom domains, and advanced features. The platform emphasizes simplicity, privacy, and no advertising, collecting only necessary data to operate the service. Users can manage their content via a web UI or API, with support resources and clear pricing.
image: https://nippy.host/og/home.png
layout: provider
modified: '2026-11-19'
name: Nippy.host
nav: Providers
network: true
overview: 'Nippy.host is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, File Sharing, Web Service, Cloud, and Free Tier.


  Nippy.host''s developer surface includes pricing, support, and 10 more developer resources.'
plans:
- name: Nippy.host Plans Pricing
  plan_count: 4
  slug: nippy-host-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.67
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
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
  name: Nippy.host Domain Security
  slug: nippy-host-domain-security
  summary_line: TLSv1.3
slug: nippy-host
tags:
- Hosting
- File Sharing
- Web Service
- Cloud
- Free Tier
website: https://nippy.host/
---
