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
    idempotency: documented
    markdown_negotiation: true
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
  score: 32.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.somewhere.cloud
  baseurl_source: declared
  description: 'Somewhere HQ, Inc. API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Somewhere HQ, Inc. API
  slug: somewhere-tech-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/somewhere-tech/plans/somewhere-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/somewhere-tech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/somewhere-tech/rules/somewhere-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/somewhere-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/somewhere-tech/json-ld/somewhere-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/somewhere-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/somewhere-tech/vocabulary/somewhere-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/somewhere-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/somewhere-tech/data-model/somewhere-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/somewhere-tech-data-model.yml
- group: design
  href: https://artifacts.apis.io/somewhere-tech/conventions/somewhere-tech-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/somewhere-tech-conventions.yml
- group: design
  href: https://artifacts.apis.io/somewhere-tech/conventions/somewhere-tech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/somewhere-tech-conventions.yml
- group: auth
  href: https://artifacts.apis.io/somewhere-tech/authentication/somewhere-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/somewhere-tech-authentication.yml
- group: design
  href: https://artifacts.apis.io/somewhere-tech/conformance/somewhere-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/somewhere-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/somewhere-tech/llms/somewhere-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/somewhere-tech-llms.txt
- group: auth
  href: https://artifacts.apis.io/somewhere-tech/well-known/somewhere-tech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/somewhere-tech-security.txt
- group: agent
  href: https://artifacts.apis.io/somewhere-tech/well-known/somewhere-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/somewhere-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/somewhere-tech/hosts/somewhere-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/somewhere-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/somewhere-tech/vendors/somewhere-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/somewhere-tech-vendors.yml
- group: build
  href: https://artifacts.apis.io/somewhere-tech/packages/somewhere-tech-packages.yml
  title: ''
  type: SDKs
  url: packages/somewhere-tech-packages.yml
- group: build
  href: https://artifacts.apis.io/somewhere-tech/packages/somewhere-tech-packages.yml
  title: ''
  type: Packages
  url: packages/somewhere-tech-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://somewhere.cloud/support
- group: auth
  title: ''
  type: Security
  url: https://somewhere.cloud/security
- group: start
  title: ''
  type: Login
  url: https://somewhere.cloud/app/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://somewhere.cloud/start.txt
- group: auth
  href: https://artifacts.apis.io/somewhere-tech/security/somewhere-tech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/somewhere-tech-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/somewhere-tech/security/somewhere-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/somewhere-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/somewhere-tech/security/somewhere-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/somewhere-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://somewhere.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://somewhere.cloud/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://somewhere.cloud/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://somewhere.cloud/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://somewhere.cloud/terms
created: '2026-11-25'
description: Somewhere HQ, Inc. provides a cloud platform that enables AI agents to build, deploy, and manage applications with minimal configuration. The service offers managed databases, authentication, payments, storage, real‑time messaging, and AI model integration, all accessible via a unified API. It emphasizes an agent‑first approach, allowing developers to focus on product logic while the platform handles infrastructure, security, and scaling. Documentation, pricing, and quick‑start guides are publicly available, and the platform operates under a transparent privacy and terms policy.
image: https://somewhere.cloud/og-image.png
json_schemas:
- name: GetV1AuthTempCreateResponse
  property_count: 1
  slug: somewhere-tech-get-v1-auth-temp-create-response
- name: GetV1DeployResponse
  property_count: 3
  slug: somewhere-tech-get-v1-deploy-response
- name: PostV1AuthTempCreateRequest
  property_count: 1
  slug: somewhere-tech-post-v1-auth-temp-create-request
- name: PostV1AuthTempCreateResponse
  property_count: 1
  slug: somewhere-tech-post-v1-auth-temp-create-response
- name: PostV1DeployRequest
  property_count: 3
  slug: somewhere-tech-post-v1-deploy-request
- name: PostV1DeployResponse
  property_count: 1
  slug: somewhere-tech-post-v1-deploy-response
jsonld:
- class_count: 6
  name: Somewhere Tech Context
  property_count: 9
  slug: somewhere-tech-context
layout: provider
modified: '2026-11-25'
name: Somewhere HQ, Inc.
nav: Providers
network: true
overview: 'Somewhere HQ, Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Artificial Intelligence, Platform, Deployment, and Automation.


  The Somewhere HQ, Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Somewhere HQ, Inc.''s developer surface includes authentication, support, getting-started guide, documentation, pricing, and 23 more developer resources.'
plans:
- name: Somewhere HQ, Inc. Plans Pricing
  plan_count: 5
  slug: somewhere-tech-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Somewhere HQ, Inc. API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: somewhere-tech-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    base: 41.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.95
  coverage:
    artifact_dirs: 20
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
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
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Somewhere HQ, Inc. Authentication
  slug: somewhere-tech-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Somewhere HQ, Inc. Domain Security
  slug: somewhere-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Somewhere HQ, Inc. Vulnerability Disclosure
  slug: somewhere-tech-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Somewhere HQ, Inc. Trust Center
  slug: somewhere-tech-trust-center
  summary_line: trust center published
slug: somewhere-tech
tags:
- Cloud
- Artificial Intelligence
- Platform
- Deployment
- Automation
website: https://somewhere.cloud/
---
