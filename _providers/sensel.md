---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  - '{''url'': ''https://sensel.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.cirque.com/sensel — a different registrable domain (sensel.com -> cirque.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Sensel API is a C library for communicating with Sensel devices (Morph and Sensel sensor boards). It is a LOCAL DEVICE API, not an HTTP service: an application links LibSensel and LibSenselDecompr'
  name: Sensel API (LibSensel)
  slug: sensel-api-libsensel
artifact_total: 4
common:
- group: commercial
  title: MIT
  type: License
  url: https://github.com/sensel/sensel-api/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/sensel/security/sensel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sensel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://guide.sensel.com/
- group: docs
  title: ''
  type: APIReference
  url: https://guide.sensel.com/sensel_h.html
- group: start
  title: ''
  type: GettingStarted
  url: https://guide.sensel.com/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sensel
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/sensel/sensel-api
- group: operate
  title: ''
  type: Support
  url: https://github.com/sensel/sensel-api/issues
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cirque.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/sensel/packages/sensel-packages.yml
  title: ''
  type: Packages
  url: packages/sensel-packages.yml
- group: build
  href: https://artifacts.apis.io/sensel/packages/sensel-packages.yml
  title: ''
  type: SDKs
  url: packages/sensel-packages.yml
- group: design
  href: https://artifacts.apis.io/sensel/errors/sensel-status-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sensel-status-codes.yml
- group: design
  href: https://artifacts.apis.io/sensel/lifecycle/sensel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sensel-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/sensel/llms/sensel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sensel-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sensel/plans/sensel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sensel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sensel/rate-limits/sensel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sensel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sensel/terms/sensel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sensel-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/sensel/data-license/sensel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sensel-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Sensel's API is a local MIT-licensed C library (LibSensel) that talks to Morph/sensor hardware over USB/serial — guide.sensel.com and the sensel.h header on GitHub are fully readable by a human, but the provider publishes no OpenAPI, AsyncAPI, GraphQL SDL, Postman collection or JSON Schema anywhere, and there is no HTTP endpoint for one to describe.
  evidence:
  - status: 200
    url: https://guide.sensel.com/
  - status: 404
    url: https://guide.sensel.com/openapi.json
  - status: 404
    url: https://sensel.com/openapi.json
  - status: 404
    url: https://sensel.com/.well-known/agent-card.json
  - status: 301
    url: https://sensel.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-08-26'
description: 'Sensel is a Sunnyvale, California touch-input company founded in 2013 by Ilya Rosenberg and Aaron Zarraga, building high-resolution force-sensing hardware — the Morph pressure-sensitive input device and the force-sensing touchpad technology shipped in laptops such as Lenovo''s ThinkPad X1 Titanium Yoga. Its developer surface is not a web API: the Sensel API is an open-source, MIT-licensed C library (LibSensel) that talks to Sensel devices over USB/serial, published at github.com/sensel/sensel-api with C, C#, Python, Arduino, Processing, Max and Pure Data bindings and documented at guide.sensel.com. Sensel''s intellectual property, physical assets and trademarks were acquired by Cirque Corporation (an Alps Alpine company), and sensel.com now 301-redirects to cirque.com/sensel.'
image: https://guide.sensel.com/img/sensel-logo-blue.svg
layout: provider
modified: '2026-08-26'
name: Sensel
nav: Providers
network: true
overview: 'Sensel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Touch Input, Haptics, Sensors, and Hardware.


  Sensel''s developer surface includes documentation, API reference, getting-started guide, support, and 15 more developer resources.'
plans:
- name: Sensel Plans Pricing
  plan_count: 0
  slug: sensel-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Sensel Rate Limits
  slug: sensel-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.55
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sensel/sensel-2026-09-02T154902.png
security:
- kind: domain-security
  name: Sensel Domain Security
  slug: sensel-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sensel
tags:
- Company
- Touch Input
- Haptics
- Sensors
- Hardware
- Human Interface Devices
- Embedded
- Open Source
- Device SDK
- Music Technology
website: https://sensel.com/
---
