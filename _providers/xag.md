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
api_count: 1
apis:
- description: XAG's developer Open Platform (Chinese-language) integrating application management, device data authorization, secure data communication, and message subscription, offering APIs for retrieving device
  name: XAG Open Platform
  slug: xag-open-platform
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/xag/hosts/xag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xag-hosts.yml
- group: build
  href: https://artifacts.apis.io/xag/integrations/xag-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/xag-integration-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.xa.com/en/about-us/news
- group: auth
  href: https://artifacts.apis.io/xag/security/xag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xa.com/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.xa.com
- group: docs
  title: ''
  type: Documentation
  url: https://open.xa.com/platform/index
- group: docs
  title: ''
  type: APIReference
  url: https://open.xa.com/platform/index
- group: docs
  title: ''
  type: APIReference
  url: https://open.xa.com/platform/index
- group: start
  title: ''
  type: Login
  url: https://open.xa.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.xa.com/en/service/downloads
- group: company
  title: ''
  type: Blog
  url: https://www.xa.com/en/news
- group: start
  title: ''
  type: GettingStarted
  url: https://open.xa.com/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://open.xa.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xa.com/en/about/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xa.com/en/about/terms
- group: operate
  title: ''
  type: Contact
  url: https://www.xa.com/en/about/contacts
- group: agent
  href: https://artifacts.apis.io/xag/well-known/xag-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xag-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/xag/terms/xag-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xag-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xag/privacy/xag-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xag-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xag/eligibility/xag-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xag-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/xag/data-license/xag-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xag-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Documentation pages return HTML 404 shells with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://open.xa.com/swagger.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: 'XAG (Guangzhou, China) is an agricultural technology company building autonomous farming solutions: agricultural drones (P150 Max, P150, P100 Pro, P60), R100/R200 agricultural ground rovers, the APC2 AutoPilot console, and smart-farm IoT devices. Backed by SoftBank Vision Fund. XAG operates a Chinese-language developer Open Platform (open.xa.com) that integrates application management, device data authorization, secure data communication, and message subscription, providing APIs for second-party development on XAG products; public API documentation is still largely unpublished.'
image: https://www.xa.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: XAG
nav: Providers
network: true
overview: 'XAG is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Agriculture, Drones, and Robotics.


  XAG''s developer surface includes documentation, API reference, support, engineering blog, getting-started guide, pricing, and 16 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.46
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 21.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xag/xag-2026-09-02T171056.png
security:
- kind: domain-security
  name: XAG Domain Security
  slug: xag-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xag
tags:
- Company
- Frontier Tech
- Agriculture
- Drones
- Robotics
- IoT
- Precision Agriculture
- AgTech
website: https://www.xa.com/en
---
