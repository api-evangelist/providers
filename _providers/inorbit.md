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
- description: REST APIs for InOrbit platform providing robot fleet monitoring, data access, and integration tools.
  name: InOrbit API
  slug: inorbit-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/inorbit/hosts/inorbit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inorbit-hosts.yml
- group: other
  href: https://artifacts.apis.io/inorbit/vendors/inorbit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inorbit-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inorbit.ai/terms.html
- group: operate
  title: ''
  type: Support
  url: https://www.inorbit.ai/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inorbit.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inorbit.ai/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.inorbit.ai/pricing-dev?hsLang=en
- group: company
  title: ''
  type: Newsroom
  url: https://www.inorbit.ai/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inorbit-ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.inorbit.ai/?hsLang=en
- group: company
  title: ''
  type: Blog
  url: https://www.inorbit.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.inorbit.ai/
- group: auth
  href: https://artifacts.apis.io/inorbit/security/inorbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inorbit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inorbit.ai
coverage:
  checked: '2026-12-04'
  detail: Developer portal provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://developer.inorbit.ai/docs?hsLang=en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: InOrbit provides a robotics operations platform that enables enterprises to monitor, manage, and optimize fleets of autonomous robots at scale. Their solutions include real‑time monitoring, AI‑driven insights, RobOps Copilot, RTLS integration, and tools for developers to integrate robot data via REST APIs, SDKs, and edge services. InOrbit aims to create a world where humans, robots and AI work together to boost productivity and unlock new capabilities across industries.
image: https://www.inorbit.ai/hubfs/preview%20image_home.png
layout: provider
modified: '2026-12-04'
name: InOrbit
nav: Providers
network: true
overview: 'InOrbit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Automation, Artificial Intelligence, Fleet Management, and Platform.


  InOrbit''s developer surface includes support, pricing, engineering blog, documentation, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 19.0
  previous_composite: 17.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inorbit/inorbit-2026-12-08T220700.png
security:
- kind: domain-security
  name: InOrbit Domain Security
  slug: inorbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inorbit
tags:
- Robotics
- Automation
- Artificial Intelligence
- Fleet Management
- Platform
website: https://www.inorbit.ai
---
