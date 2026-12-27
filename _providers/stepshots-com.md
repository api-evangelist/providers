---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Stepshots API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Stepshots API
  slug: stepshots-com-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/stepshots-com/rules/stepshots-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stepshots-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stepshots-com/vocabulary/stepshots-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stepshots-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/stepshots-com/cli/stepshots-com-cli.yml
  title: ''
  type: CLI
  url: cli/stepshots-com-cli.yml
- group: start
  href: https://artifacts.apis.io/stepshots-com/sandbox/stepshots-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/stepshots-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/stepshots-com/conformance/stepshots-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stepshots-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stepshots-com/llms/stepshots-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stepshots-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stepshots-com/well-known/stepshots-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stepshots-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stepshots-com/hosts/stepshots-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stepshots-com-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://stepshots.com/sandbox/6a7cd7ff3f7812ca0b16952e
- group: operate
  title: ''
  type: ChangeLog
  url: https://stepshots.com/changelog
- group: auth
  href: https://artifacts.apis.io/stepshots-com/security/stepshots-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stepshots-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stepshots.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stepshots.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://stepshots.com/docs/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://stepshots.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://stepshots.com/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://stepshots.com/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stepshots.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stepshots.com/legal/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://stepshots.com/mcp
  - status: 200
    url: https://stepshots.com/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Stepshots provides an interactive demo platform that lets product, sales, and support teams create, record, and share realistic walkthroughs of their software. Built with Rust and open‑source tooling, it offers a browser extension and CLI to capture UI flows, edit them visually, and embed the demos in docs, websites, or marketing pages. The service includes analytics on viewer engagement, versioning of demos, and integrations with CI pipelines to keep demos up‑to‑date as the product evolves.
image: https://stepshots.com/og-image.png
layout: provider
modified: '2026-11-26'
name: Stepshots
nav: Providers
network: true
overview: 'Stepshots is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Interactive Demos, Product Documentation, CI Verification, Guided Tours, and Viewer Analytics.


  The Stepshots catalog on APIs.io includes 1 Spectral governance ruleset.


  Stepshots'' developer surface includes CLI, sandbox, changelog, documentation, getting-started guide, engineering blog, pricing, and 12 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Stepshots API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: stepshots-com-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.2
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stepshots Domain Security
  slug: stepshots-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stepshots-com
tags:
- Interactive Demos
- Product Documentation
- CI Verification
- Guided Tours
- Viewer Analytics
website: https://stepshots.com/
---
