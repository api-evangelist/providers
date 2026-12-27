---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for live polling and quiz features; all endpoints are under https://sparka.io and use JSON payloads.
  name: Sparka API
  slug: sparka-api
- description: Sparka API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Sparka API
  slug: sparka-io-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/sparka-io/plans/sparka-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sparka-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sparka-io/rules/sparka-io-rules.yml
  title: ''
  type: Spectral
  url: rules/sparka-io-rules.yml
- group: design
  href: https://artifacts.apis.io/sparka-io/vocabulary/sparka-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sparka-io-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/sparka-io/authentication/sparka-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sparka-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/sparka-io/conformance/sparka-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sparka-io-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sparka-io/well-known/sparka-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sparka-io-security.txt
- group: agent
  href: https://artifacts.apis.io/sparka-io/well-known/sparka-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sparka-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sparka-io/hosts/sparka-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sparka-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparka-io/vendors/sparka-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sparka-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://sparka.io/security
- group: start
  title: ''
  type: GettingStarted
  url: https://sparka.io/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/sparka-io/security/sparka-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sparka-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sparka-io/security/sparka-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparka-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparka.io/
- group: docs
  title: ''
  type: Documentation
  url: https://sparka.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://sparka.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sparka.io/sign-in
- group: operate
  title: ''
  type: Support
  url: https://sparka.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparka.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparka.io/privacy
coverage:
  checked: '2026-12-24'
  detail: Documentation provides API reference but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec.
  evidence:
  - status: 200
    url: https://sparka.io/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Sparka provides live polling and quiz features that can be embedded into AI‑generated presentation decks. Users join via a simple 6‑digit PIN on their phones, without needing to install an app or create an account. The platform integrates with popular AI assistants such as Claude, ChatGPT, Cursor, VS Code, and Gemini CLI, allowing presenters to add interactive elements like polls, quizzes, and word clouds directly within their slides. Sparka offers a free tier for small groups up to 15 participants and paid plans for larger audiences. The service emphasizes privacy, storing answers anonymously and only collecting nicknames. Developers can access the functionality through a REST API, and the company supplies documentation, pricing details, and support resources on its website.
image: https://sparka.io/og.png
layout: provider
modified: '2026-12-24'
name: Sparka
nav: Providers
network: true
overview: 'Sparka is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Live Polling, AI Integration, Interactive Presentations, and Developer API.


  The Sparka catalog on APIs.io includes 1 Spectral governance ruleset.


  Sparka''s developer surface includes authentication, getting-started guide, documentation, pricing, signup flow, support, and 14 more developer resources.'
plans:
- name: Sparka Plans Pricing
  plan_count: 2
  slug: sparka-io-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Sparka API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: sparka-io-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 31.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.28
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 37.2
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sparka Authentication
  slug: sparka-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sparka Domain Security
  slug: sparka-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sparka Vulnerability Disclosure
  slug: sparka-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sparka-io
tags:
- Company
- Live Polling
- AI Integration
- Interactive Presentations
- Developer API
website: https://sparka.io/
---
