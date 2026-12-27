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
  - '{''url'': ''https://www.code42.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.mimecast.com/products/incydr/ — a different registrable domain (code42.com -> mimecast.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: quarter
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Code42 Incydr's public REST API for insider risk management — actors, agents, alert rules, audit log, cases, departments, directory groups, file events, sessions, trusted activities, users, and watchl
  name: Code42 Incydr API
  slug: code42-incydr-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/code-42/security/code-42-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/code-42-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.code42.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.code42.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.code42.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.code42.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.code42.com/sdk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/code42
- group: company
  title: ''
  type: Blog
  url: https://www.code42.com/blog/
- group: start
  title: ''
  type: Login
  url: https://console.us.code42.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.code42.com/
- group: operate
  href: https://artifacts.apis.io/code-42/lifecycle/code-42-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/code-42-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/code-42/packages/code-42-packages.yml
  title: ''
  type: Packages
  url: packages/code-42-packages.yml
- group: build
  href: https://artifacts.apis.io/code-42/packages/code-42-packages.yml
  title: ''
  type: SDKs
  url: packages/code-42-packages.yml
- group: build
  href: https://artifacts.apis.io/code-42/cli/code-42-cli.yml
  title: ''
  type: CLI
  url: cli/code-42-cli.yml
- group: auth
  href: https://artifacts.apis.io/code-42/authentication/code-42-authentication.yml
  title: ''
  type: Authentication
  url: authentication/code-42-authentication.yml
- group: design
  href: https://artifacts.apis.io/code-42/conventions/code-42-conventions.yml
  title: ''
  type: Conventions
  url: conventions/code-42-conventions.yml
- group: design
  href: https://artifacts.apis.io/code-42/lifecycle/code-42-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/code-42-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/code-42/changelog/code-42-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/code-42-changelog.yml
- group: design
  href: https://artifacts.apis.io/code-42/conformance/code-42-conformance.yml
  title: ''
  type: Conformance
  url: conformance/code-42-conformance.yml
- group: design
  href: https://artifacts.apis.io/code-42/data-model/code-42-data-model.yml
  title: ''
  type: DataModel
  url: data-model/code-42-data-model.yml
- group: agent
  href: https://artifacts.apis.io/code-42/llms/code-42-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/code-42-llms.txt
created: '2026-07-17'
description: Code42 (now part of Mimecast) is a security software company whose Incydr product is a SaaS Insider Risk Management (IRM) platform that detects, and responds to data exfiltration and insider threats across endpoints, cloud, email, and browsers. Code42 exposes a public OAuth 2.0 REST API through its regional API gateways (api.us.code42.com and other regions) covering actors, agents, alert rules, audit log, cases, file events, sessions, users, and watchlists. Developers integrate via the official Incydr Python SDK, the incydr command-line interface, and the legacy py42 SDK. This profile was added to the API Evangelist network as a portfolio-company lead (backed by Accel) and has been enriched from Code42's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/code-42.png
layout: provider
modified: '2026-07-18'
name: Code 42
nav: Providers
network: true
overview: 'Code 42 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Insider Risk Management, Data Loss Prevention, and Data Security.


  Code 42''s developer surface includes documentation, API reference, getting-started guide, engineering blog, CLI, authentication, changelog, and 14 more developer resources.'
random_paper: 38
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 30.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.96
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 30.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/code-42/code-42-2026-07-25T205903.png
security:
- kind: authentication
  name: Code 42 Authentication
  slug: code-42-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Code 42 Domain Security
  slug: code-42-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: code-42
tags:
- Company
- Security
- Insider Risk Management
- Data Loss Prevention
- Data Security
- Endpoint Security
- Cybersecurity
- Software-as-a-Service
website: https://www.code42.com
---
