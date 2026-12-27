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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 21.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'GitHits API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GitHits API
  slug: githits-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/githits-com/capabilities/githits-com-capability-edges.yml
  title: GitHits Business Capability Map
  type: CapabilityMap
  url: capabilities/githits-com-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.githits.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.githits.com/
- group: design
  href: https://artifacts.apis.io/githits-com/rules/githits-com-rules.yml
  title: ''
  type: Spectral
  url: rules/githits-com-rules.yml
- group: design
  href: https://artifacts.apis.io/githits-com/json-ld/githits-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/githits-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/githits-com/vocabulary/githits-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/githits-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/githits-com/data-model/githits-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/githits-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/githits-com/cli/githits-com-cli.yml
  title: ''
  type: CLI
  url: cli/githits-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/githits-com/changelog/githits-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/githits-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/githits-com/authentication/githits-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/githits-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/githits-com/conformance/githits-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/githits-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/githits-com/llms/githits-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/githits-com-llms.txt
- group: other
  href: https://artifacts.apis.io/githits-com/a2a/githits-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/githits-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/githits-com/hosts/githits-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/githits-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://githits.com/support/
- group: auth
  title: ''
  type: Security
  url: https://githits.com/blog/tag/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/githits-com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.githits.com/changelog/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.githits.dev/v1/openapi.json
- group: auth
  href: https://artifacts.apis.io/githits-com/security/githits-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/githits-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://githits.com/
- group: company
  title: ''
  type: Blog
  url: https://githits.com/blog/
- group: operate
  title: ''
  type: FAQ
  url: https://githits.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://githits.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://githits.com/legal/privacy-policy/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/githits-com/githits-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/githits-com/agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/githits-com/benchmarks
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.githits.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.githits.com/.well-known/skills/index.json
coverage:
  checked: '2026-11-10'
  detail: The provider's documentation pages are HTML without machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://githits.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: GitHits provides a version‑aware index of open‑source code, documentation, and package data, enabling software factories and coding agents to discover, use, debug, and maintain dependencies through a single interface. It connects agents to the open‑source ecosystem, offering searchable code, package intelligence, and integration tools for AI‑driven development workflows.
image: https://githits.com/assets/brand/og/og-default-swf.webp
json_schemas:
- name: GetV1ExperimentalLicenseReportsIdResponse
  property_count: 3
  slug: githits-com-get-v1-experimental-license-reports-id-response
- name: GetV1PackageUpgradeReviewsResponse
  property_count: 11
  slug: githits-com-get-v1-package-upgrade-reviews-response
- name: GetV1PackagesNpmExpressDependenciesResponse
  property_count: 3
  slug: githits-com-get-v1-packages-npm-express-dependencies-response
- name: PostV1ExperimentalLockfileJobsResponse
  property_count: 6
  slug: githits-com-post-v1-experimental-lockfile-jobs-response
- name: PostV1ExperimentalSbomRequest
  property_count: 2
  slug: githits-com-post-v1-experimental-sbom-request
- name: PostV1PackageUpgradeReviewsResponse
  property_count: 11
  slug: githits-com-post-v1-package-upgrade-reviews-response
jsonld:
- class_count: 15
  name: Githits Com Context
  property_count: 30
  slug: githits-com-context
layout: provider
modified: '2026-11-10'
name: GitHits
nav: Providers
network: true
overview: 'GitHits is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Source, Artificial Intelligence, Coding Agents, Indexing, and Platform.


  The GitHits catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GitHits'' developer surface includes getting-started guide, documentation, CLI, changelog, authentication, support, engineering blog, and 23 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: GitHits API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: githits-com-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 34.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.33
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 55.1
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
screenshot: https://apis.io/screenshots/githits-com/githits-com-2026-12-08T212419.png
security:
- kind: authentication
  name: GitHits Authentication
  slug: githits-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: GitHits Domain Security
  slug: githits-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: githits-com
tags:
- Open Source
- Artificial Intelligence
- Coding Agents
- Indexing
- Platform
website: https://githits.com/
---
