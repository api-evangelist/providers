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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for managing fortrabbit applications
  name: fortrabbit API
  slug: fortrabbit-api
- baseURL: https://api.fortrabbit.com
  baseurl_source: declared
  description: 'fortrabbit API API: 27 operations.'
  name: fortrabbit API API
  slug: fortrabbit-api-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/fortrabbit-com/rules/fortrabbit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fortrabbit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fortrabbit-com/json-ld/fortrabbit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fortrabbit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fortrabbit-com/vocabulary/fortrabbit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fortrabbit-com-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/fortrabbit-com/plans/fortrabbit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fortrabbit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fortrabbit-com/data-model/fortrabbit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fortrabbit-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fortrabbit-com/changelog/fortrabbit-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fortrabbit-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.fortrabbit.com/trust
- group: auth
  href: https://artifacts.apis.io/fortrabbit-com/authentication/fortrabbit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fortrabbit-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fortrabbit-com/errors/fortrabbit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fortrabbit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fortrabbit-com/conformance/fortrabbit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fortrabbit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fortrabbit-com/llms/fortrabbit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fortrabbit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fortrabbit-com/well-known/fortrabbit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fortrabbit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fortrabbit-com/hosts/fortrabbit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fortrabbit-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fortrabbit.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://help.fortrabbit.com
- group: auth
  title: ''
  type: Security
  url: https://help.fortrabbit.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fortrabbit.com/benefits/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.fortrabbit.com/us/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fortrabbit/
- group: operate
  title: ''
  type: ChangeLog
  url: https://blog.fortrabbit.com/tag/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.fortrabbit.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fortrabbit.com/
- group: auth
  href: https://artifacts.apis.io/fortrabbit-com/security/fortrabbit-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fortrabbit-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fortrabbit-com/security/fortrabbit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortrabbit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fortrabbit.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fortrabbit.com/pricing
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fortrabbit/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fortrabbit/laravel-boost
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fortrabbit.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.fortrabbit.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://fortrabbit.com/openapi.json
  - status: 403
    url: https://api.fortrabbit.com/mcp
  - status: 200
    url: https://fortrabbit.com/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: fortrabbit provides managed PHP cloud hosting for freelancers, agencies, startups and other developers. It offers a platform where users can create apps, deploy PHP projects via Git, and manage environments with features such as autoscaling, MySQL, and SSH access. A seven‑day free trial is available for new apps without requiring a credit card.
image: https://www.fortrabbit.com/images/social-image-default.png
json_schemas:
- name: App.AppCreateApiRequest
  property_count: 6
  slug: fortrabbit-com-app-app-create-api-request
- name: Environment-api.read_api.read.environment-variables_api.read.platform-variables
  property_count: 13
  slug: fortrabbit-com-environment-api-read-api-read-environment-variables-api-read-platform-variables
- name: Environment.EnvironmentCreateApiRequest
  property_count: 10
  slug: fortrabbit-com-environment-environment-create-api-request
- name: Environment.EnvironmentUpdateApiRequest.jsonMergePatch
  property_count: 6
  slug: fortrabbit-com-environment-environment-update-api-request-json-merge-patch
- name: Environment.jsonld-api.read_api.read.environment-variables_api.read.platform-variables
  property_count: 16
  slug: fortrabbit-com-environment-jsonld-api-read-api-read-environment-variables-api-read-platform-variables
- name: Environment.jsonld-api.read_api.read.environment-variables
  property_count: 15
  slug: fortrabbit-com-environment-jsonld-api-read-api-read-environment-variables
jsonld:
- class_count: 23
  name: Fortrabbit Com Context
  property_count: 59
  slug: fortrabbit-com-context
layout: provider
modified: '2026-11-08'
name: fortrabbit-com
nav: Providers
network: true
overview: 'fortrabbit-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including fortrabbit API API, and 1 more. Tagged areas include PHP hosting, Managed Cloud, Web Hosting, Agency solutions, and Startup hosting.


  The fortrabbit-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  fortrabbit-com''s developer surface includes changelog, authentication, support, engineering blog, documentation, pricing, and 24 more developer resources.'
plans:
- name: fortrabbit-com Plans Pricing
  plan_count: 3
  slug: fortrabbit-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: fortrabbit-com API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 2
  slug: fortrabbit-com-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.76
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 34.2
    discoverability: 85.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fortrabbit-com/fortrabbit-com-2026-12-08T210530.png
security:
- kind: authentication
  name: fortrabbit-com Authentication
  slug: fortrabbit-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: fortrabbit-com Domain Security
  slug: fortrabbit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: fortrabbit-com Trust Center
  slug: fortrabbit-com-trust-center
  summary_line: GDPR
slug: fortrabbit-com
tags:
- PHP hosting
- Managed Cloud
- Web Hosting
- Agency solutions
- Startup hosting
- Developer Platform
website: https://fortrabbit.com/
---
