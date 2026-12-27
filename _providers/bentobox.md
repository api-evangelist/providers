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
- group: auth
  href: https://artifacts.apis.io/bentobox/security/bentobox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bentobox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getbento.com/
- group: operate
  title: ''
  type: Support
  url: https://help.getbento.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.getbento.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getbento
- group: build
  title: BentoDev Local Theme Editor
  type: Tools
  url: https://github.com/getbento/bentodev
- group: build
  title: BentoDev (PyPI)
  type: SDKs
  url: https://pypi.org/project/bentodev/
- group: build
  title: BentoBox.js Site Library
  type: Tools
  url: https://github.com/getbento/bentoboxjs
- group: other
  title: ''
  type: ProductPage
  url: https://www.getbento.com/products/integrations/
created: '2026-06-02'
description: BentoBox is a restaurant marketing and commerce platform, part of Fiserv, that powers restaurant websites, online ordering, takeout and delivery, events, reservations, and digital presence for thousands of hospitality brands. While BentoBox runs a Technology Partners program and connects to 50+ third-party services across POS, reservations, delivery, payments, marketing, and shipping, it does not publish a public self-service developer API or API reference. Integrations are built through partnership rather than open documentation, and prospective technology partners are directed to contact the BentoBox partnerships team to integrate with the platform. As a Fiserv company, payments and commerce flows connect through Clover and Fiserv rails.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bentobox.png
layout: provider
modified: '2026-07-25'
name: BentoBox
nav: Providers
network: true
overview: 'BentoBox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Online Ordering, Websites, Commerce, and Integration.


  BentoBox''s developer surface includes support, engineering blog, tooling, and 6 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 8.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bentobox/bentobox-2026-06-20T173140.png
security:
- kind: domain-security
  name: BentoBox Domain Security
  slug: bentobox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bentobox
tags:
- Restaurant
- Online Ordering
- Websites
- Commerce
- Integration
- Payments
- Reservations
- Delivery
- Hospitality
website: https://www.getbento.com/
---
