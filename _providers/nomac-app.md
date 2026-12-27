---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for NoMac cloud macOS environments
  name: NoMac API
  slug: nomac-api
- description: 'NoMac API as documented publicly: 67 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: NoMac API
  slug: nomac-app-api
artifact_total: 13
asyncapis:
- description: ''
  name: Nomac App Webhooks
  slug: nomac-app-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/nomac-app/plans/nomac-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nomac-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nomac-app/rules/nomac-app-rules.yml
  title: ''
  type: Spectral
  url: rules/nomac-app-rules.yml
- group: design
  href: https://artifacts.apis.io/nomac-app/json-ld/nomac-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nomac-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/nomac-app/vocabulary/nomac-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nomac-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nomac-app/asyncapi/nomac-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nomac-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nomac-app/data-model/nomac-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nomac-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/nomac-app/cli/nomac-app-cli.yml
  title: ''
  type: CLI
  url: cli/nomac-app-cli.yml
- group: start
  href: https://artifacts.apis.io/nomac-app/sandbox/nomac-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nomac-app-sandbox.yml
- group: design
  href: https://artifacts.apis.io/nomac-app/conformance/nomac-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nomac-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nomac-app/llms/nomac-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nomac-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/nomac-app/well-known/nomac-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nomac-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/nomac-app/hosts/nomac-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nomac-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/nomac-app/vendors/nomac-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nomac-app-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://nomac.app/status
- group: auth
  title: ''
  type: Security
  url: https://nomac.app/security
- group: commercial
  title: ''
  type: Pricing
  url: https://nomac.app/docs/pricing
- group: auth
  href: https://artifacts.apis.io/nomac-app/security/nomac-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nomac-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nomac.app/
- group: docs
  title: ''
  type: Documentation
  url: https://nomac.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nomac.app/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://nomac.app/install
- group: operate
  title: ''
  type: Support
  url: https://nomac.app/contact
- group: company
  title: ''
  type: Blog
  url: https://nomac.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nomac.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nomac.app/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://nomac.app/api/graphql
  - status: 401
    url: https://nomac.app/api/mcp
  - status: 200
    url: https://nomac.app/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: NoMac provides on-demand cloud macOS environments tailored for AI agents and developers, offering disposable macOS sessions, Xcode, iOS simulators, and CI capabilities billed per minute. Launched in 2026 by Gary Miklos, NoMac enables agents to build, test, and ship Apple platform applications without owning physical hardware, emphasizing security, isolation, and pay‑as‑you‑go pricing. The service includes a CLI, API, and open‑source simulator-use engine for seamless integration.
image: https://nomac.app/opengraph-image?bed6d68a869f93eb
json_schemas:
- name: GetMacCreditsResponse
  property_count: 7
  slug: nomac-app-get-mac-credits-response
- name: PostMacSessionsIdInputRequest
  property_count: 9
  slug: nomac-app-post-mac-sessions-id-input-request
- name: PostMacSessionsIdLinksRequest
  property_count: 6
  slug: nomac-app-post-mac-sessions-id-links-request
- name: PostProjectsIdTestflightRequest
  property_count: 5
  slug: nomac-app-post-projects-id-testflight-request
- name: PostPublishRequest
  property_count: 6
  slug: nomac-app-post-publish-request
- name: PostReportIssueRequest
  property_count: 4
  slug: nomac-app-post-report-issue-request
jsonld:
- class_count: 58
  name: Nomac App Context
  property_count: 123
  slug: nomac-app-context
layout: provider
modified: '2026-11-19'
name: NoMac
nav: Providers
network: true
overview: 'NoMac is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, macOS, Artificial Intelligence, CI, and On-Demand.


  The NoMac catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NoMac''s developer surface includes CLI, sandbox, pricing, documentation, API reference, getting-started guide, support, and 18 more developer resources.'
plans:
- name: NoMac Plans Pricing
  plan_count: 1
  slug: nomac-app-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: NoMac API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 4
  slug: nomac-app-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 40.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.06
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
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
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NoMac Domain Security
  slug: nomac-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nomac-app
tags:
- Cloud
- macOS
- Artificial Intelligence
- CI
- On-Demand
website: https://nomac.app/
---
