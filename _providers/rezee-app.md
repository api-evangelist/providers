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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.rezee.app
  baseurl_source: declared
  description: 'Rezee API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Rezee API
  slug: rezee-app-api
artifact_total: 10
asyncapis:
- description: ''
  name: Rezee App Webhooks
  slug: rezee-app-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/rezee-app/plans/rezee-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rezee-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rezee-app/rules/rezee-app-rules.yml
  title: ''
  type: Spectral
  url: rules/rezee-app-rules.yml
- group: design
  href: https://artifacts.apis.io/rezee-app/json-ld/rezee-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rezee-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/rezee-app/vocabulary/rezee-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rezee-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rezee-app/asyncapi/rezee-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rezee-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rezee-app/data-model/rezee-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rezee-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/rezee-app/cli/rezee-app-cli.yml
  title: ''
  type: CLI
  url: cli/rezee-app-cli.yml
- group: operate
  href: https://artifacts.apis.io/rezee-app/changelog/rezee-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rezee-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/rezee-app/authentication/rezee-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rezee-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/rezee-app/conformance/rezee-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rezee-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rezee-app/llms/rezee-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rezee-app-llms.txt
- group: other
  href: https://artifacts.apis.io/rezee-app/hosts/rezee-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rezee-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/rezee-app/vendors/rezee-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rezee-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rezee.app/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://rezee.app/status
- group: auth
  title: ''
  type: Security
  url: https://rezee.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rezee.app/privacy
- group: start
  title: ''
  type: Login
  url: https://work.rezee.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://rezee.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://rezee.app/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/rezee-app/security/rezee-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rezee-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rezee-app/security/rezee-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rezee-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rezee-app/security/rezee-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rezee-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rezee.app/
- group: docs
  title: ''
  type: Documentation
  url: https://rezee.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://rezee.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://rezee.app/blog
created: '2026-11-23'
description: Rezee provides a unified workspace for teams and their AI agents, combining specs, issue tracking, CI/CD, error monitoring, chat, and documentation in one platform. It enables collaborative development with features like component libraries, design reviews, outcome tracking, playbooks, stacked pull requests, pipeline triggers, release notes, organized conversations, and integrated monitoring. Teams can manage projects, automate workflows, and gain insights through metrics and dashboards, all within a secure, SaaS‑based environment.
image: https://rezee.app/og/home.png
json_schemas:
- name: PatchUsersIdRequest
  property_count: 1
  slug: rezee-app-patch-users-id-request
jsonld:
- class_count: 1
  name: Rezee App Context
  property_count: 1
  slug: rezee-app-context
layout: provider
modified: '2026-11-23'
name: Rezee
nav: Providers
network: true
overview: 'Rezee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Project Management, Software-as-a-Service, and Productivity.


  The Rezee catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rezee''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Rezee Plans Pricing
  plan_count: 2
  slug: rezee-app-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Rezee API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: rezee-app-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 43.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.66
  coverage:
    artifact_dirs: 24
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 27.3
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.7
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
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rezee Authentication
  slug: rezee-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rezee Domain Security
  slug: rezee-app-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Rezee Vulnerability Disclosure
  slug: rezee-app-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Rezee Trust Center
  slug: rezee-app-trust-center
  summary_line: trust center published
slug: rezee-app
tags:
- Company
- Collaboration
- Project Management
- Software-as-a-Service
- Productivity
website: https://rezee.app/
---
