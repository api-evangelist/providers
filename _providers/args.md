---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: documented
    agentic_access: derived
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
    pagination_ratio: partial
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 0
  name: args Agentic Access
  operation_count: 107
  slug: args-agentic-access
  summary_line: 107 operations · 63 acting
api_count: 1
apis:
- description: Protocol buffer definitions for the args git server (blob, commit, ref, repository and smart-HTTP services) published in the open-source args-git-proto crate. This is the internal service contract bet
  name: args Git Server gRPC
  slug: args-git-grpc
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The auth API from args, for auth.
  name: args Auth API
  slug: args-auth-api
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The bug API from args, for bug.
  name: args Bug API
  slug: args-bug-api
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The build API from args, for build.
  name: args Build API
  slug: args-build-api
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The metrics API from args, for metrics.
  name: args Metrics API
  slug: args-metrics-api
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The migration API from args, for migration.
  name: args Migration API
  slug: args-migration-api
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The organization API from args, for organization.
  name: args Organization API
  slug: args-organization-api
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The question API from args, for question.
  name: args Question API
  slug: args-question-api
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The repository API from args, for repository.
  name: args Repository API
  slug: args-repository-api
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The review API from args, for review.
  name: args Review API
  slug: args-review-api
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The runner API from args, for runner.
  name: args Runner API
  slug: args-runner-api
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The task API from args, for task.
  name: args Task API
  slug: args-task-api
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The user API from args, for user.
  name: args User API
  slug: args-user-api
- baseURL: https://api.args.io
  baseurl_source: declared
  description: The webhook API from args, for webhook.
  name: args Webhook API
  slug: args-webhook-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/args/capabilities/args-capability-edges.yml
  title: args Business Capability Map
  type: CapabilityMap
  url: capabilities/args-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/args/integrations/args-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/args-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/args/agentic-access/args-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/args-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/args/plans/args-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/args-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/args/rules/args-rules.yml
  title: ''
  type: Spectral
  url: rules/args-rules.yml
- group: design
  href: https://artifacts.apis.io/args/json-ld/args-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/args-context.jsonld
- group: design
  href: https://artifacts.apis.io/args/vocabulary/args-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/args-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/args/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/args/data-model/args-data-model.yml
  title: ''
  type: DataModel
  url: data-model/args-data-model.yml
- group: build
  href: https://artifacts.apis.io/args/cli/args-cli.yml
  title: ''
  type: CLI
  url: cli/args-cli.yml
- group: design
  href: https://artifacts.apis.io/args/conventions/args-conventions.yml
  title: ''
  type: Conventions
  url: conventions/args-conventions.yml
- group: design
  href: https://artifacts.apis.io/args/lifecycle/args-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/args-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/args/conformance/args-conformance.yml
  title: ''
  type: Conformance
  url: conformance/args-conformance.yml
- group: other
  href: https://artifacts.apis.io/args/hosts/args-hosts.yml
  title: ''
  type: Hosts
  url: hosts/args-hosts.yml
- group: other
  href: https://artifacts.apis.io/args/vendors/args-vendors.yml
  title: ''
  type: Vendors
  url: vendors/args-vendors.yml
- group: build
  href: https://artifacts.apis.io/args/packages/args-packages.yml
  title: ''
  type: Packages
  url: packages/args-packages.yml
- group: auth
  href: https://artifacts.apis.io/args/authentication/args-authentication.yml
  title: ''
  type: Authentication
  url: authentication/args-authentication.yml
- group: auth
  href: https://artifacts.apis.io/args/security/args-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/args-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://args.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://args.io/privacy
- group: operate
  title: ''
  type: FAQ
  url: https://args.io/faq
- group: company
  title: ''
  type: Blog
  url: https://args.io/weeks
- group: docs
  title: ''
  type: Documentation
  url: https://args.io/designs
- group: build
  title: ''
  type: SourceCode
  url: https://args.io/bkdevs/args
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bkdevs
created: '2026-12-09'
description: args (A Remote Git Server, previously known as gitdot) is an open-source, Apache-licensed alternative to GitHub built by Async Inc., a two-person team in Brooklyn backed by Y Combinator. It hosts git repositories and is building a Rust git server, a stacked-diff code review tool, bugs and questions tracking, webhooks, GitHub migration and a locally testable CI/CD platform, with a command-line client (args-cli) and Claude Code / Codex plugins. Its HTTP API at api.args.io is defined by the first-party args-api Rust crate.
json_schemas:
- name: BugResource
  property_count: 13
  slug: args-bug-resource
- name: CurrentUserResource
  property_count: 10
  slug: args-current-user-resource
- name: MigrationResource
  property_count: 12
  slug: args-migration-resource
- name: QuestionResource
  property_count: 14
  slug: args-question-resource
- name: ReviewCommentResource
  property_count: 17
  slug: args-review-comment-resource
- name: ReviewResource
  property_count: 14
  slug: args-review-resource
jsonld:
- class_count: 104
  name: Args Context
  property_count: 149
  slug: args-context
layout: provider
modified: '2026-12-09'
name: args
nav: Providers
network: true
overview: 'args publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Auth API, Bug API, Build API, and 11 more. Tagged areas include Company, Version Control, Source Code Hosting, Code Review, and Developer Tools.


  The args catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  args'' developer surface includes CLI, authentication, FAQ, engineering blog, documentation, and 20 more developer resources.'
plans:
- name: args Plans Pricing
  plan_count: 1
  slug: args-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: args Rate Limits
  slug: args-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: args API Rules
  rule_count: 51
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 3
  slug: args-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 39.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.6
  coverage:
    artifact_dirs: 29
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 61.4
    developer_ergonomics: 46.5
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 42.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: args Authentication
  slug: args-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: args Domain Security
  slug: args-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: commit
  slug: args-commit
  url: https://artifacts.apis.io/args/skills/args-commit.md
- name: revise
  slug: args-revise
  url: https://artifacts.apis.io/args/skills/args-revise.md
slug: args
tags:
- Company
- Version Control
- Source Code Hosting
- Code Review
- Developer Tools
- CI/CD
- Open Source
website: https://args.io/
---
