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
  href: https://artifacts.apis.io/transfix/security/transfix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transfix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transfix.io
- group: other
  title: ''
  type: Solutions
  url: https://transfix.io/solutions
- group: other
  title: ''
  type: GetStarted
  url: https://transfix.io/get-started
- group: start
  title: ''
  type: Login
  url: https://transfix.io/log-in
- group: other
  title: ''
  type: Insights
  url: https://transfix.io/insights
- group: build
  title: ''
  type: FreightAPIIntegrations
  url: https://transfix.io/insights/why-freight-api-integrations-are-the-key-to-scalable-pricing-and-coverage
- group: company
  title: ''
  type: Press
  url: https://transfix.io/press
- group: other
  title: ''
  type: NFIAcquisitionAnnouncement
  url: https://transfix.io/press/nfi-buys-brokerage-business-unit-of-transfix
- group: operate
  title: ''
  type: NextGenTMSLaunch
  url: https://transfix.io/press/kl6a8bkqk0tzxfzzydgf7f351e29lb
- group: operate
  title: ''
  type: FAQ
  url: https://transfix.io/faqs
- group: operate
  title: ''
  type: Support
  url: mailto:support@transfix.io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/transfix-inc-
- group: company
  title: ''
  type: Blog
  url: https://transfix.io/press
created: '2026-05-25'
description: Transfix is a New York-based freight technology company that, since divesting its brokerage operation to NFI Industries in June 2024, operates as a SaaS and data company providing AI-powered Transportation Management System (TMS) software to freight brokers, third-party logistics providers (3PLs), shippers, and carriers across the United States. The Transfix TMS unifies pricing, planning, execution, and billing in a single platform, with feature areas covering Smart Pricing and Quoting, RFP Management and Collaboration, Coverage and Carrier Management, Streamlined Scheduling, Operations and Automation, Invoicing and Payments, and Reporting and Insights. Core AI capabilities include the Custom Rate Prediction Suite for spot and contract pricing across Dry Van, Reefer, and Flatbed equipment, and the RFP Workflow with a Smart Upload feature that structures bid data from heterogeneous file formats. Transfix markets integrations with existing TMS, carrier networks, and data sources,
  and references freight API integrations in marketing material, but does not publish a public developer portal, API reference, OpenAPI specification, SDKs, or open-source repositories. NFI Industries is the platform's anchor third-party customer following the brokerage divestiture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transfix.png
layout: provider
modified: '2026-05-25'
name: Transfix
nav: Providers
network: true
overview: 'Transfix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Freight, Freight Technology, Freight Brokerage, Transportation Management System, and TMS.


  Transfix''s developer surface includes FAQ, support, engineering blog, and 11 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 20.4
      score: 2.9
      weight: 0.15
    base: 8.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.9
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transfix/transfix-2026-06-20T195545.png
security:
- kind: domain-security
  name: Transfix Domain Security
  slug: transfix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transfix
tags:
- Freight
- Freight Technology
- Freight Brokerage
- Transportation Management System
- TMS
- Logistics
- Trucking
- Supply Chain
- Software-as-a-Service
- AI Pricing
- Rate Prediction
- RFP
- 3PL
- Shippers
- Carrier
website: https://transfix.io
---
