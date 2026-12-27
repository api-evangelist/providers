---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    operation_distinctiveness: distinct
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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.buildbuddy.io
  baseurl_source: declared
  description: BuildBuddy API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: BuildBuddy API
  slug: buildbuddy-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/buildbuddy/plans/buildbuddy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buildbuddy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/buildbuddy/rules/buildbuddy-rules.yml
  title: ''
  type: Spectral
  url: rules/buildbuddy-rules.yml
- group: design
  href: https://artifacts.apis.io/buildbuddy/json-ld/buildbuddy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/buildbuddy-context.jsonld
- group: design
  href: https://artifacts.apis.io/buildbuddy/vocabulary/buildbuddy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/buildbuddy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/buildbuddy/data-model/buildbuddy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/buildbuddy-data-model.yml
- group: build
  href: https://artifacts.apis.io/buildbuddy/cli/buildbuddy-cli.yml
  title: ''
  type: CLI
  url: cli/buildbuddy-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.buildbuddy.io/security/
- group: auth
  href: https://artifacts.apis.io/buildbuddy/authentication/buildbuddy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buildbuddy-authentication.yml
- group: design
  href: https://artifacts.apis.io/buildbuddy/conformance/buildbuddy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buildbuddy-conformance.yml
- group: other
  href: https://artifacts.apis.io/buildbuddy/hosts/buildbuddy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buildbuddy-hosts.yml
- group: other
  href: https://artifacts.apis.io/buildbuddy/vendors/buildbuddy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buildbuddy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buildbuddy.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.buildbuddy.io
- group: auth
  title: ''
  type: Security
  url: https://www.buildbuddy.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buildbuddy.io/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.buildbuddy.io/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.buildbuddy.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.buildbuddy.io/docs/introduction
- group: auth
  href: https://artifacts.apis.io/buildbuddy/security/buildbuddy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/buildbuddy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/buildbuddy/security/buildbuddy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/buildbuddy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/buildbuddy/security/buildbuddy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildbuddy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buildbuddy.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.buildbuddy.io/docs/
- group: company
  title: ''
  type: Blog
  url: https://www.buildbuddy.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.buildbuddy.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buildbuddy-io
coverage:
  checked: '2026-12-13'
  detail: BuildBuddy docs are a JavaScript shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.buildbuddy.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: BuildBuddy provides an engineering acceleration platform built for Bazel, offering enterprise features such as remote execution, remote caching, analytics, and a collaborative UI. It helps teams build and test software up to ten times faster while reducing compute costs. The service includes a cloud‑hosted CI system, a powerful CLI, and integrations for large‑scale monorepos, targeting developers who need scalable, high‑performance builds.
image: https://www.buildbuddy.io/img/preview.png
json_schemas:
- name: PostApiV1GetactionRequest
  property_count: 1
  slug: buildbuddy-post-api-v1-getaction-request
- name: PostApiV1GetactionResponse
  property_count: 1
  slug: buildbuddy-post-api-v1-getaction-response
- name: PostApiV1GetauditlogRequest
  property_count: 2
  slug: buildbuddy-post-api-v1-getauditlog-request
- name: PostApiV1GetauditlogResponse
  property_count: 2
  slug: buildbuddy-post-api-v1-getauditlog-response
- name: PostApiV1RunRequest
  property_count: 1
  slug: buildbuddy-post-api-v1-run-request
- name: PostBuildbuddyIoBuildbuddyCiPlaygroundRequest
  property_count: 5
  slug: buildbuddy-post-buildbuddy-io-buildbuddy-ci-playground-request
jsonld:
- class_count: 16
  name: Buildbuddy Context
  property_count: 9
  slug: buildbuddy-context
layout: provider
modified: '2026-12-13'
name: BuildBuddy
nav: Providers
network: true
overview: 'BuildBuddy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Builds, CI/CD, Bazel, Remote Execution, and Cloud.


  The BuildBuddy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BuildBuddy''s developer surface includes CLI, authentication, changelog, getting-started guide, documentation, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: BuildBuddy Plans Pricing
  plan_count: 2
  slug: buildbuddy-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: BuildBuddy API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: buildbuddy-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.94
      facet: regulatory
      mean: 15.1
      score: 34.7
      weight: 0.15
    base: 41.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.52
  coverage:
    artifact_dirs: 19
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 44.2
    discoverability: 67.9
    operational_transparency: 42.9
  previous_composite: 44.5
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
    score: 34.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BuildBuddy Authentication
  slug: buildbuddy-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BuildBuddy Domain Security
  slug: buildbuddy-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: BuildBuddy Vulnerability Disclosure
  slug: buildbuddy-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: BuildBuddy Trust Center
  slug: buildbuddy-trust-center
  summary_line: SOC 2
slug: buildbuddy
tags:
- Builds
- CI/CD
- Bazel
- Remote Execution
- Cloud
website: https://buildbuddy.io
---
