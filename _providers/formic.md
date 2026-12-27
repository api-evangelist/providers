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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/formic/security/formic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formic.co
- group: company
  title: ''
  type: About
  url: https://formic.co/about
- group: other
  title: ''
  type: Palletizers
  url: https://formic.co/products/formic-palletizers
- group: other
  title: ''
  type: CasePacking
  url: https://formic.co/formic-case-packing
- group: commercial
  title: ''
  type: Pricing
  url: https://formic.co/products/formic-palletizers/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://formic.co/getting-started-with-robots-as-a-service-raas
- group: other
  title: ''
  type: FormicCore
  url: https://formic.co/core
- group: other
  title: ''
  type: Software
  url: https://formic.co/robotic-automation-software
- group: other
  title: ''
  type: CustomerStories
  url: https://formic.co/resources/customer-stories
- group: other
  title: ''
  type: Articles
  url: https://formic.co/resources/articles
- group: company
  title: ''
  type: Press
  url: https://formic.co/resources/press
- group: operate
  title: ''
  type: Contact
  url: https://formic.co/contact/get-a-quote
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Formic-Technologies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goformic
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/goformic
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@goformic
created: '2026-05-24'
description: Formic is a Chicago, Illinois-based Robotics-as-a-Service (RaaS) company founded in 2020 by Saman Farid that delivers full-service industrial automation to American manufacturers on a pay-per-hour, fixed monthly subscription model with no capital expenditure. Formic specializes in end-of-line manufacturing operations — palletizing, case packing, and robotic pallet wrapping — and pairs deployed robots with a 24/7 remote monitoring, support, and field-service operation. The company's software stack includes Formic Core, an embedded operating system that abstracts motion, vision, sensing, and real-time coordination across heterogeneous industrial robot hardware (Fanuc, ABB, Kuka, Doosan) behind unified control interfaces; Formic Cortex; the Colony 2.0 fleet dashboard; FAST configuration tools; and Formic Production Intelligence (FPI), a manufacturer-facing analytics surface. Formic has raised more than $86M across rounds led by Lux Capital, Blackhorn Ventures, and other investors,
  and works through a network of 100+ system-integrator partners with 500+ systems deployed. Formic's revenue model is the RaaS subscription itself; there is no public developer API, no published SDKs, and no public customer-portal API documentation. Formic Core's "unified APIs" are internal abstractions used by Formic engineers and integrator partners to drive robot hardware — they are not exposed to manufacturers or third-party developers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/formic.png
jsonld:
- class_count: 6
  name: Formic Context
  property_count: 9
  slug: formic-context
layout: provider
modified: '2026-05-24'
name: Formic
nav: Providers
network: true
overview: 'Formic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Robotics as a Service, RaaS, Industrial Automation, and Manufacturing.


  The Formic catalog on APIs.io includes 1 JSON-LD context.


  Formic''s developer surface includes pricing, getting-started guide, GitHub presence, YouTube channel, and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 13.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.3
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formic/formic-2026-06-20T181432.png
security:
- kind: domain-security
  name: Formic Domain Security
  slug: formic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: formic
tags:
- Robotics
- Robotics as a Service
- RaaS
- Industrial Automation
- Manufacturing
- Palletizing
- Case Packing
- End Of Line
- Robot Fleet Management
- Robot Operating System
- Production Intelligence
- Hardware
website: https://formic.co
---
