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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/plugmotors-com/llms/plugmotors-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plugmotors-com-llms.txt
- group: other
  href: https://artifacts.apis.io/plugmotors-com/hosts/plugmotors-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plugmotors-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/plugmotors-com/vendors/plugmotors-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plugmotors-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plugmotors-com/security/plugmotors-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plugmotors-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plugmotors.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plugmotors.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plugmotors.com/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://plugmotors.com/faq
- group: commercial
  href: https://artifacts.apis.io/plugmotors-com/terms/plugmotors-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plugmotors-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plugmotors-com/privacy/plugmotors-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plugmotors-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plugmotors-com/eligibility/plugmotors-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plugmotors-com-eligibility.yml
created: '2026-10-24'
description: Plug is a platform that enables electric vehicle owners to sell their cars directly to dealers from the comfort of their homes. By entering a VIN or license plate, users receive instant cash offers, while Plug handles paperwork, payment, and vehicle pickup. The service streamlines the used EV market, offering transparent pricing and a convenient, fully digital experience for both sellers and dealers. Backed by Lightspeed Venture Partners, Plug aims to accelerate EV adoption by creating a seamless secondary market for electric vehicles.
image: https://cdn.prod.website-files.com/69fe0c3f4c779ad4c5453b7d/6a7b71064d50f4820feb24f2_OpenGraph%20-%20Sell.png
layout: provider
modified: '2026-10-24'
name: Plug
nav: Providers
network: true
overview: 'Plug is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Marketplace, Fintech, and Automotive.


  Plug''s developer surface includes FAQ and 10 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plugmotors-com/plugmotors-com-2026-11-03T141322.png
security:
- kind: domain-security
  name: Plug Domain Security
  slug: plugmotors-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plugmotors-com
tags:
- Company
- Electric Vehicles
- Marketplace
- Fintech
- Automotive
website: https://plugmotors.com/
---
