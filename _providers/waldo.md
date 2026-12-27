---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://www.waldo.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.tricentis.com/ — a different registrable domain (waldo.com -> tricentis.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: W3C WebDriver + Appium-compatible endpoint for creating sessions on Waldo cloud devices and driving native, hybrid, and mobile-web apps programmatically.
  name: Waldo Scripting (Core) API
  slug: waldo-scripting-core-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/waldo/security/waldo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waldo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.waldo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.waldo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.waldo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.waldo.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.waldo.com/docs/waldo-cli
- group: commercial
  title: ''
  type: Pricing
  url: https://www.waldo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.waldo.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/waldoapp
- group: start
  title: ''
  type: SignUp
  url: https://app.waldo.com/
- group: build
  href: https://artifacts.apis.io/waldo/packages/waldo-packages.yml
  title: ''
  type: Packages
  url: packages/waldo-packages.yml
- group: build
  href: https://artifacts.apis.io/waldo/packages/waldo-packages.yml
  title: ''
  type: SDKs
  url: packages/waldo-packages.yml
- group: build
  href: https://artifacts.apis.io/waldo/cli/waldo-cli.yml
  title: ''
  type: CLI
  url: cli/waldo-cli.yml
- group: auth
  href: https://artifacts.apis.io/waldo/authentication/waldo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/waldo-authentication.yml
- group: design
  href: https://artifacts.apis.io/waldo/conventions/waldo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/waldo-conventions.yml
- group: design
  href: https://artifacts.apis.io/waldo/conformance/waldo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/waldo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/waldo/well-known/waldo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/waldo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/waldo/llms/waldo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/waldo-llms.txt
created: '2026-07-17'
description: Waldo is a no-code mobile test automation platform for iOS and Android that lets any team member create, run, and maintain reliable end-to-end tests on a cloud of virtual devices (iOS simulators and Android emulators) with zero device setup. Its Scripting (Core) API exposes a W3C WebDriver and Appium-compatible endpoint at core.waldo.com so engineers can programmatically create sessions on cloud devices and drive native, hybrid, and mobile-web apps, capturing video replays, logs, and network calls. Build upload runs through a Go CLI, GitHub Actions, Bitrise, and a fastlane plugin. Waldo was acquired by Tricentis in July 2023 and is part of the Tricentis mobile testing portfolio.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/waldo.png
layout: provider
modified: '2026-07-21'
name: Waldo
nav: Providers
network: true
overview: 'Waldo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DevOps, Testing, Mobile, and Test Automation.


  Waldo''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, CLI, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 17.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.46
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 17.5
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
screenshot: https://apis.io/screenshots/waldo/waldo-2026-09-02T170405.png
security:
- kind: authentication
  name: Waldo Authentication
  slug: waldo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Waldo Domain Security
  slug: waldo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: waldo
tags:
- Company
- DevOps
- Testing
- Mobile
- Test Automation
- Quality Engineering
- WebDriver
- Appium
- CI/CD
website: https://www.waldo.com/
---
