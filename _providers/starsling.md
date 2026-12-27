---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://runners.starsling.dev
  baseurl_source: declared
  description: The StarSling control-plane API exposes what the platform knows about your GitHub Actions CI — workflow runs, jobs and attempts, server-side filtered logs, deterministic failure classification, wall-c
  name: StarSling API
  slug: starsling-api
artifact_total: 20
common:
- group: commercial
  href: https://artifacts.apis.io/starsling/plans/starsling-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/starsling-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/starsling/rules/starsling-rules.yml
  title: ''
  type: Spectral
  url: rules/starsling-rules.yml
- group: design
  href: https://artifacts.apis.io/starsling/json-ld/starsling-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/starsling-context.jsonld
- group: design
  href: https://artifacts.apis.io/starsling/vocabulary/starsling-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/starsling-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/starsling/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/starsling/data-model/starsling-data-model.yml
  title: ''
  type: DataModel
  url: data-model/starsling-data-model.yml
- group: build
  href: https://artifacts.apis.io/starsling/cli/starsling-cli.yml
  title: ''
  type: CLI
  url: cli/starsling-cli.yml
- group: operate
  href: https://artifacts.apis.io/starsling/changelog/starsling-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/starsling-changelog.yml
- group: design
  href: https://artifacts.apis.io/starsling/conventions/starsling-conventions.yml
  title: ''
  type: Conventions
  url: conventions/starsling-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.starsling.dev/security/compliance#responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/starsling/security/starsling-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/starsling-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/starsling/authentication/starsling-authentication.yml
  title: ''
  type: Authentication
  url: authentication/starsling-authentication.yml
- group: auth
  href: https://artifacts.apis.io/starsling/scopes/starsling-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/starsling-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.starsling.dev
- group: design
  href: https://artifacts.apis.io/starsling/lifecycle/starsling-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/starsling-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/starsling/errors/starsling-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/starsling-error-codes.yml
- group: design
  href: https://artifacts.apis.io/starsling/conformance/starsling-conformance.yml
  title: ''
  type: Conformance
  url: conformance/starsling-conformance.yml
- group: agent
  href: https://artifacts.apis.io/starsling/llms/starsling-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/starsling-llms.txt
- group: other
  href: https://artifacts.apis.io/starsling/hosts/starsling-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/starsling-hosts.yml
- group: build
  href: https://artifacts.apis.io/starsling/integrations/starsling-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/starsling-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/starsling/vendors/starsling-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/starsling-vendors.yml
- group: build
  href: https://artifacts.apis.io/starsling/packages/starsling-packages.yml
  title: ''
  type: SDKs
  url: packages/starsling-packages.yml
- group: build
  href: https://artifacts.apis.io/starsling/packages/starsling-packages.yml
  title: ''
  type: Packages
  url: packages/starsling-packages.yml
- group: auth
  href: https://artifacts.apis.io/starsling/security/starsling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starsling-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://starsling.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.starsling.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.starsling.dev/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.starsling.dev/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://starsling.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/starslingdev
- group: commercial
  title: ''
  type: Pricing
  url: https://starsling.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://runners.starsling.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://starsling.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://starsling.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://docs.starsling.dev/troubleshooting/common-issues
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://starsling.dev/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://docs.starsling.dev/security/compliance
created: '2026-12-23'
description: 'StarSling (Y Combinator-backed) builds AI-native, self-improving CI for GitHub Actions: drop-in Ubuntu runners (CPU and GPU sizes billed per second) that replace ubuntu-latest, persistent StarSling Disks storage, and AI agents that open optimization pull requests for your workflows. Its control-plane HTTP API at runners.starsling.dev, wrapped by the sling CLI, reports workflow runs, jobs, logs, failure diagnostics, timing, usage, cost and billing, and lets you manage Disks.'
image: https://starsling.dev/images/starsling-brand-og.jpg
json_schemas:
- name: GetApiDisksPresetsResponse
  property_count: 11
  slug: starsling-get-api-disks-presets-response
- name: GetApiLabelsResponse
  property_count: 7
  slug: starsling-get-api-labels-response
- name: GetApiOrgsUnclaimedInstallationsResponse
  property_count: 4
  slug: starsling-get-api-orgs-unclaimed-installations-response
- name: GetApiRunsResponse
  property_count: 2
  slug: starsling-get-api-runs-response
- name: GetApiTimeResponse
  property_count: 22
  slug: starsling-get-api-time-response
- name: PostApiAuthDeviceCodeResponse
  property_count: 6
  slug: starsling-post-api-auth-device-code-response
jsonld:
- class_count: 21
  name: Starsling Context
  property_count: 75
  slug: starsling-context
layout: provider
modified: '2026-12-23'
name: StarSling
nav: Providers
network: true
overview: 'StarSling is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CI/CD, GitHub Actions, Continuous Integration, and Runners.


  The StarSling catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StarSling''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 30 more developer resources.'
plans:
- name: StarSling Plans Pricing
  plan_count: 4
  slug: starsling-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: StarSling Rate Limits
  slug: starsling-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: StarSling API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: starsling-rules
scopes:
- name: StarSling Scopes
  scope_count: 4
  slug: starsling-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 15.1
      score: 47.6
      weight: 0.15
    base: 49.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.24
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 69.8
    discoverability: 73.2
    operational_transparency: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: StarSling Authentication
  slug: starsling-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: StarSling Domain Security
  slug: starsling-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: StarSling Vulnerability Disclosure
  slug: starsling-vulnerability-disclosure
  summary_line: contact published
skill_count: 5
skills:
- name: ci-score
  slug: starsling-ci-score
  url: https://artifacts.apis.io/starsling/skills/starsling-ci-score.md
- name: ci-secure
  slug: starsling-ci-secure
  url: https://artifacts.apis.io/starsling/skills/starsling-ci-secure.md
- name: ci-speedup
  slug: starsling-ci-speedup
  url: https://artifacts.apis.io/starsling/skills/starsling-ci-speedup.md
- name: ci-wrapped
  slug: starsling-ci-wrapped
  url: https://artifacts.apis.io/starsling/skills/starsling-ci-wrapped.md
- name: sling
  slug: starsling-sling
  url: https://artifacts.apis.io/starsling/skills/starsling-sling.md
slug: starsling
tags:
- Company
- CI/CD
- GitHub Actions
- Continuous Integration
- Runners
- DevOps
- Developer Tools
- AI Agents
website: https://starsling.dev
---
