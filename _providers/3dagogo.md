---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OAuth 2.0 protected REST API for the AstroPrint cloud 3D printing platform. Manage printers, designs, and print jobs. Confirmed live: https://api.astroprint.com/v2/printers returns HTTP 401 without a '
  name: AstroPrint Cloud API
  slug: astroprint-cloud-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.astroprint.com/feed/
- group: auth
  href: https://artifacts.apis.io/3dagogo/security/3dagogo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3dagogo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.astroprint.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.astroprint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://astroprint.github.io/3d-print-api-sample/
- group: docs
  title: ''
  type: APIReference
  url: https://astroprint.github.io/3d-print-api-sample/
- group: company
  title: ''
  type: Blog
  url: https://blog.astroprint.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/astroprint
- group: operate
  title: ''
  type: Support
  url: https://astroprint.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: Forum
  url: https://forum.astroprint.com/
- group: start
  title: ''
  type: SignUp
  url: https://cloud.astroprint.com/account/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.astroprint.com/plans-and-pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://astroprint.statuspage.io
- group: build
  href: https://artifacts.apis.io/3dagogo/packages/3dagogo-packages.yml
  title: ''
  type: Packages
  url: packages/3dagogo-packages.yml
- group: build
  href: https://artifacts.apis.io/3dagogo/packages/3dagogo-packages.yml
  title: ''
  type: SDKs
  url: packages/3dagogo-packages.yml
- group: agent
  href: https://artifacts.apis.io/3dagogo/llms/3dagogo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3dagogo-llms.txt
created: '2026-07-17'
description: 3DaGoGo, Inc. is a San Diego based technology company and the maker of AstroPrint, a cloud platform for consumer and professional 3D printing. AstroPrint provides browser-based cloud slicing, AI-powered model generation from text prompts, remote WiFi printer control, live video print monitoring, print-queue management, multi-user access controls, and analytics, serving more than 260,000 users across 130+ countries with over 5 million objects printed. AstroPrint exposes an OAuth 2.0 protected REST API (api.astroprint.com/v2) plus a client-side 3D Print API so third parties can build applications on top of the platform. 3DaGoGo was surfaced as a portfolio company of 500 Global and has been enriched from its public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/3dagogo.png
layout: provider
modified: '2026-10-06'
name: 3DaGoGo
nav: Providers
network: true
overview: '3DaGoGo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Cloud, Manufacturing, and IoT.


  3DaGoGo''s developer surface includes documentation, API reference, engineering blog, support, signup flow, pricing, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 26.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.46
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 25.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/3dagogo/3dagogo-2026-07-25T181146.png
security:
- kind: authentication
  name: 3DaGoGo Authentication
  slug: 3dagogo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: 3DaGoGo Domain Security
  slug: 3dagogo-domain-security
  summary_line: TLSv1.2 · DMARC
slug: 3dagogo
tags:
- Company
- 3D Printing
- Cloud
- Manufacturing
- IoT
- Developer API
- OAuth
- Authentication
website: https://www.astroprint.com
---
