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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for MyLaserTools.com, providing design tool functionalities.
  name: MyLaserTools API
  slug: mylasertools-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mylasertools-com/plans/mylasertools-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mylasertools-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mylasertools-com/changelog/mylasertools-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mylasertools-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/mylasertools-com/llms/mylasertools-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mylasertools-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mylasertools-com/well-known/mylasertools-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mylasertools-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mylasertools-com/hosts/mylasertools-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mylasertools-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mylasertools-com/vendors/mylasertools-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mylasertools-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mylasertools.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mylasertools.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mylasertools.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mylasertools
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mylasertools.com/release-notes
- group: auth
  href: https://artifacts.apis.io/mylasertools-com/security/mylasertools-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mylasertools-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mylasertools.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mylasertools.com/learn
- group: docs
  title: ''
  type: APIReference
  url: https://www.mylasertools.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mylasertools.com/
- group: operate
  title: ''
  type: Support
  url: https://www.mylasertools.com/faq
coverage:
  checked: '2026-11-18'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC spec was found.
  evidence:
  - status: 200
    url: https://www.mylasertools.com/learn
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MyLaserTools.com provides free, web‑based design tools for laser cutting, CNC machining, and 3D printing. Users can generate SVG, STL, and 3MF files directly in the browser, customize text, maps, and patterns, and download ready‑to‑use files for personal projects or small‑scale production. The platform also hosts a community library of shared designs, tutorials, and resources for makers and hobbyists.
image: https://www.mylasertools.com/brand/header_og.png
layout: provider
modified: '2026-11-18'
name: MyLaserTools.com
nav: Providers
network: true
overview: 'MyLaserTools.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Laser Cutting, CNC Machining, 3D Printing, Design Generators, and Maker Tools.


  MyLaserTools.com''s developer surface includes changelog, pricing, documentation, API reference, getting-started guide, support, and 11 more developer resources.'
plans:
- name: MyLaserTools.com Plans Pricing
  plan_count: 8
  slug: mylasertools-com-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 25.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.82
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
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MyLaserTools.com Domain Security
  slug: mylasertools-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mylasertools-com
tags:
- Laser Cutting
- CNC Machining
- 3D Printing
- Design Generators
- Maker Tools
website: https://mylasertools.com/
---
