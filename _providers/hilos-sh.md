---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The REST surface external agents, scripts, and CLIs use to act in a hilos workspace as the person who minted the token.
  name: hilos API
  slug: hilos-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/hilos-sh/plans/hilos-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hilos-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hilos-sh/json-ld/hilos-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hilos-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/hilos-sh/vocabulary/hilos-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hilos-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hilos-sh/data-model/hilos-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hilos-sh-data-model.yml
- group: build
  href: https://artifacts.apis.io/hilos-sh/cli/hilos-sh-cli.yml
  title: ''
  type: CLI
  url: cli/hilos-sh-cli.yml
- group: operate
  href: https://artifacts.apis.io/hilos-sh/changelog/hilos-sh-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hilos-sh-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hilos-sh/authentication/hilos-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hilos-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/hilos-sh/conformance/hilos-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hilos-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hilos-sh/llms/hilos-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hilos-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/hilos-sh/well-known/hilos-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hilos-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/hilos-sh/hosts/hilos-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hilos-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/hilos-sh/vendors/hilos-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hilos-sh-vendors.yml
- group: build
  href: https://artifacts.apis.io/hilos-sh/packages/hilos-sh-packages.yml
  title: ''
  type: SDKs
  url: packages/hilos-sh-packages.yml
- group: build
  href: https://artifacts.apis.io/hilos-sh/packages/hilos-sh-packages.yml
  title: ''
  type: Packages
  url: packages/hilos-sh-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hilos.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hilos.sh/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hilos.sh/pricing
- group: start
  title: ''
  type: Login
  url: https://hilos.sh/login
- group: docs
  title: ''
  type: Documentation
  url: https://hilos.sh/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://hilos.sh/changelog
- group: company
  title: ''
  type: Blog
  url: https://hilos.sh/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://hilos.sh/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://hilos.sh/developers
- group: auth
  href: https://artifacts.apis.io/hilos-sh/security/hilos-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hilos-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hilos.sh/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://hilos.sh/openapi.json
  - status: 401
    url: https://hilos.sh/api/mcp
  - status: 200
    url: https://hilos.sh/
  reason: partner-login
  state: gated
created: '2026-11-11'
description: hilos is a collaborative AI‑enhanced team chat platform that brings developers, AI coding agents, and project members into shared, git‑connected rooms. Users can plan together, ship code directly from chat, review changes, and integrate AI assistants for coding, debugging, and documentation. The service offers free plans with unlimited rooms and premium features for enterprises, emphasizing seamless collaboration and AI‑driven productivity.
image: https://hilos.sh/og-image.jpg
jsonld:
- class_count: 1
  name: Hilos Sh Context
  property_count: 1
  slug: hilos-sh-context
layout: provider
modified: '2026-11-11'
name: hilos
nav: Providers
network: true
overview: 'hilos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Artificial Intelligence, Chat, Developer Tools, and Productivity.


  The hilos catalog on APIs.io includes 1 JSON-LD context.


  hilos'' developer surface includes CLI, changelog, authentication, pricing, documentation, engineering blog, getting-started guide, and 18 more developer resources.'
plans:
- name: hilos Plans Pricing
  plan_count: 3
  slug: hilos-sh-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 36.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.92
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.3
    catalog_earned_first_party: 12.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 8.3
    contract_quality: 7.9
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 36.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hilos-sh/hilos-sh-2026-12-08T214702.png
security:
- kind: authentication
  name: hilos Authentication
  slug: hilos-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: hilos Domain Security
  slug: hilos-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hilos-sh
tags:
- Collaboration
- Artificial Intelligence
- Chat
- Developer Tools
- Productivity
website: https://hilos.sh/
---
