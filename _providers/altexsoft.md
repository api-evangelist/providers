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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/altexsoft/security/altexsoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altexsoft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.altexsoft.com/
- group: company
  title: ''
  type: Blog
  url: https://www.altexsoft.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.altexsoft.com/contact-us/
- group: agent
  href: https://artifacts.apis.io/altexsoft/llms/altexsoft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altexsoft-llms.txt
- group: agent
  href: https://artifacts.apis.io/altexsoft/well-known/altexsoft-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altexsoft-well-known.yml
- group: build
  href: https://artifacts.apis.io/altexsoft/packages/altexsoft-packages.yml
  title: ''
  type: Packages
  url: packages/altexsoft-packages.yml
created: '2025-02-24'
description: AltexSoft is a technology and solution consulting company that provides software development and IT consulting services to businesses across various industries. Specializing in travel and hospitality, healthcare, and finance sectors, AltexSoft helps companies design, build, and implement innovative technology solutions to improve operational efficiency, enhance customer experience, and drive business growth.
features:
- description: Specialized software development and consulting for online travel agencies, airlines, hospitality providers, and transportation management companies.
  name: Travel Technology Consulting
- description: Custom API integration development connecting GDS systems (Amadeus, Sabre, Travelport), OTA platforms, and travel data providers for clients.
  name: API Integration Development
- description: Machine learning and data science services for demand forecasting, price optimization, recommendation systems, and predictive analytics.
  name: Data Science Solutions
- description: End-to-end software product design, development, and maintenance for technology companies in travel, healthcare, and finance sectors.
  name: Software Product Development
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/altexsoft.png
integrations:
- description: GDS integration for flight search, booking, and airline inventory management using Amadeus APIs.
  name: Amadeus
- description: GDS integration for travel content, booking flows, and agent desktop systems using Sabre APIs.
  name: Sabre
- description: GDS integration for multi-source content aggregation and booking using Travelport Universal API.
  name: Travelport
layout: provider
modified: '2026-06-20'
name: AltexSoft
nav: Providers
network: true
overview: 'AltexSoft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, IT Consulting, Software Development, Travel, and Technology Solutions.


  AltexSoft''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/altexsoft/altexsoft-2026-07-25T195827.png
security:
- kind: domain-security
  name: AltexSoft Domain Security
  slug: altexsoft-domain-security
  summary_line: TLSv1.3 · DMARC
slug: altexsoft
tags:
- Hospitality
- IT Consulting
- Software Development
- Travel
- Technology Solutions
use_cases:
- description: Build online booking platforms, metasearch engines, and travel management systems leveraging GDS and OTA API integrations.
  name: Travel Platform Development
- description: Develop healthcare applications with EHR integration, telemedicine platforms, and medical data analytics solutions.
  name: Healthcare Technology
- description: Create fintech applications with payment processing, banking API integrations, and financial data analytics systems.
  name: Financial Technology
website: https://www.altexsoft.com/
---
