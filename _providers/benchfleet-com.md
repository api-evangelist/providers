---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: BenchFleet provides a control hub for real Android phones, both USB‑connected and cloud‑based, enabling developers to manage devices via its platform.
  name: BenchFleet API
  slug: benchfleet-api
- baseURL: https://benchfleet.com
  baseurl_source: declared
  description: BenchFleet API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: BenchFleet API
  slug: benchfleet-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/benchfleet-com/plans/benchfleet-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/benchfleet-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/benchfleet-com/rules/benchfleet-com-rules.yml
  title: ''
  type: Spectral
  url: rules/benchfleet-com-rules.yml
- group: design
  href: https://artifacts.apis.io/benchfleet-com/json-ld/benchfleet-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/benchfleet-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/benchfleet-com/vocabulary/benchfleet-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/benchfleet-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/benchfleet-com/data-model/benchfleet-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/benchfleet-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/benchfleet-com/conformance/benchfleet-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/benchfleet-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/benchfleet-com/llms/benchfleet-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/benchfleet-com-llms.txt
- group: other
  href: https://artifacts.apis.io/benchfleet-com/hosts/benchfleet-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/benchfleet-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/benchfleet-com/vendors/benchfleet-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/benchfleet-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://benchfleet.com/terms
- group: operate
  title: ''
  type: Support
  url: https://benchfleet.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://benchfleet.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://benchfleet.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://benchfleet.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://benchfleet.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://benchfleet.com/adb/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/benchfleet
- group: auth
  href: https://artifacts.apis.io/benchfleet-com/security/benchfleet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benchfleet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://benchfleet.com/
- group: docs
  title: ''
  type: Documentation
  url: https://benchfleet.com/docs/
coverage:
  checked: '2026-12-20'
  detail: Documentation pages exist but no OpenAPI or other machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://benchfleet.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: BenchFleet provides a control hub for real Android phones, both USB‑connected and cloud‑based, enabling people and AI agents to manage, automate, and interact with devices. The platform runs as a desktop application on Windows, macOS, and Linux, offering features such as live phone fleets, workflow automation, AI integration via MCP, approvals, audit logs, and secure access controls. It supports developers, test teams, and AI workflows needing direct phone interaction, with options for free and paid plans.
image: https://benchfleet.com/og.png
json_schemas:
- name: GetApiV1TasksTskResponse
  property_count: 6
  slug: benchfleet-com-get-api-v1-tasks-tsk-response
- name: PostApiCloudV1RentalsRequest
  property_count: 2
  slug: benchfleet-com-post-api-cloud-v1-rentals-request
- name: PostApiV1TasksIdCancelResponse
  property_count: 1
  slug: benchfleet-com-post-api-v1-tasks-id-cancel-response
- name: PostApiV1TasksRequest
  property_count: 3
  slug: benchfleet-com-post-api-v1-tasks-request
- name: PostRentalsIdExtendRequest
  property_count: 1
  slug: benchfleet-com-post-rentals-id-extend-request
- name: PostRentalsRequest
  property_count: 4
  slug: benchfleet-com-post-rentals-request
jsonld:
- class_count: 6
  name: Benchfleet Com Context
  property_count: 14
  slug: benchfleet-com-context
layout: provider
modified: '2026-12-20'
name: BenchFleet
nav: Providers
network: true
overview: 'BenchFleet is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Android, Cloud Phones, Device Lab, Automation, and AI Agents.


  The BenchFleet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BenchFleet''s developer surface includes support, pricing, changelog, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: BenchFleet Plans Pricing
  plan_count: 10
  slug: benchfleet-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: BenchFleet API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: benchfleet-com-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 35.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.01
  coverage:
    artifact_dirs: 17
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BenchFleet Domain Security
  slug: benchfleet-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: benchfleet-com
tags:
- Android
- Cloud Phones
- Device Lab
- Automation
- AI Agents
- MCP
- App Testing
website: https://benchfleet.com/
---
