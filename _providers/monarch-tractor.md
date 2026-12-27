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
- group: company
  title: ''
  type: Website
  url: https://www.monarchtractor.com/
- group: company
  title: ''
  type: Blog
  url: https://www.monarchtractor.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.monarchtractor.com/en/kb
- group: operate
  title: ''
  type: Support
  url: https://www.monarchtractor.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.monarchtractor.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monarchtractor.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.monarchtractor.com/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Monarch-Tractor
- group: other
  title: ''
  type: Product
  url: https://www.monarchtractor.com/digital-solutions
- group: start
  title: ''
  type: Login
  url: https://wingspanai.com/login
- group: auth
  href: https://artifacts.apis.io/monarch-tractor/security/monarch-tractor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monarch-tractor-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/monarch-tractor/llms/monarch-tractor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monarch-tractor-llms.txt
coverage:
  checked: '2026-08-04'
  detail: Monarch ships software (WingspanAI) but publishes no developer surface at all — /developers, /api, /integrations and every /.well-known/ and spec path 404 on www.monarchtractor.com, and the only product endpoint it links, wingspanai.com/login, no longer resolves because all four of the domain's Route 53 nameservers answer REFUSED (lame delegation).
  evidence:
  - status: 404
    url: https://www.monarchtractor.com/developers
  - status: 404
    url: https://www.monarchtractor.com/.well-known/api-catalog
  - status: 404
    url: https://www.monarchtractor.com/openapi.json
  - status: 0
    url: https://wingspanai.com/login
  - status: 404
    url: https://api.monarchtractor.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-08-04'
description: Monarch Tractor is a Livermore, California agricultural-technology company that builds the MK-V, a fully electric, driver-optional smart tractor, together with WingspanAI (Wingspan Ag Intelligence) — an AWS-hosted farm-management and fleet-telemetry platform that collects in-field video, machine telemetry, energy and emissions data from connected tractors and presents it to growers through web and mobile apps. The company markets an "open ecosystem" in which third parties integrate with the MK-V and WingspanAI, and has pivoted toward selling autonomy as software and licensing its autonomy stack to other equipment makers. Monarch publishes no public developer portal, API reference, or machine-readable specification; the WingspanAI platform is reachable only through a customer login.
image: https://www.monarchtractor.com/hubfs/logo_horizontal_rgb.png
layout: provider
modified: '2026-08-04'
name: Monarch Tractor
nav: Providers
network: true
overview: 'Monarch Tractor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Robotics, and Autonomous Vehicles.


  Monarch Tractor''s developer surface includes engineering blog, documentation, support, and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 14.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.21
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/monarch-tractor/monarch-tractor-2026-08-07T184137.png
security:
- kind: domain-security
  name: Monarch Tractor Domain Security
  slug: monarch-tractor-domain-security
  summary_line: DMARC
slug: monarch-tractor
tags:
- Company
- Agriculture
- AgTech
- Robotics
- Autonomous Vehicles
- Electric Vehicles
- Farm Management
- Telemetry
- IoT
- Artificial Intelligence
website: https://www.monarchtractor.com/
---
