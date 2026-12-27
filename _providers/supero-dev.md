---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    operation_distinctiveness: distinct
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.supero.dev
  baseurl_source: declared
  description: Supero API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Supero API
  slug: supero-dev-api
artifact_total: 14
common:
- group: auth
  href: https://artifacts.apis.io/supero-dev/well-known/supero-dev-supero-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supero-dev-supero-security.txt
- group: operate
  href: https://artifacts.apis.io/supero-dev/rate-limits/supero-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/supero-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/supero-dev/plans/supero-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supero-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/supero-dev/rules/supero-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/supero-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/supero-dev/json-ld/supero-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/supero-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/supero-dev/vocabulary/supero-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/supero-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/supero-dev/data-model/supero-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supero-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/supero-dev/conventions/supero-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/supero-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/supero-dev/authentication/supero-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supero-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/supero-dev/conformance/supero-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supero-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/supero-dev/llms/supero-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supero-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/supero-dev/well-known/supero-dev-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supero-dev-www-security.txt
- group: auth
  href: https://artifacts.apis.io/supero-dev/well-known/supero-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supero-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/supero-dev/well-known/supero-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supero-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/supero-dev/hosts/supero-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supero-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/supero-dev/vendors/supero-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supero-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.supero.dev/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.supero.dev/status/
- group: start
  href: https://app.supero.dev/register
  title: ''
  type: SignUp
  url: https://app.supero.dev/register?utm_content=platform
- group: auth
  title: ''
  type: Security
  url: https://www.supero.dev/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.supero.dev/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.supero.dev/pricing/
- group: other
  title: ''
  type: Leadership
  url: https://www.supero.dev/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/supero-platform
- group: company
  title: ''
  type: Blog
  url: https://www.supero.dev/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.supero.dev/developers/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.supero.dev/developers/mcp/build-an-app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.supero.dev/
- group: auth
  href: https://artifacts.apis.io/supero-dev/security/supero-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supero-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/supero-dev/security/supero-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supero-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supero.dev/
coverage:
  checked: '2026-11-26'
  detail: API reference pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.supero.dev/developers/api-reference/overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Supero provides a complete production platform for AI‑built applications, offering multi‑tenant back‑ends, authentication, role‑based access, workflows, connectors, and deployment options. It enables developers to focus on AI logic while Supero handles data storage, security, and scaling, targeting enterprises and developers building AI‑driven services.
image: https://www.supero.dev/assets/og/supero-og-1200x630.png?v=306ab37cae
json_schemas:
- name: GetApiV1DomainsAcmeSchemasResponse
  property_count: 9
  slug: supero-dev-get-api-v1-domains-acme-schemas-response
- name: GetApiV1SchemasSchemauuidCheckDependenciesResponse
  property_count: 8
  slug: supero-dev-get-api-v1-schemas-schemauuid-check-dependencies-response
- name: PostApiV1DomainsRegisterRequest
  property_count: 7
  slug: supero-dev-post-api-v1-domains-register-request
- name: PostApiV1DomainsRegisterResponse
  property_count: 4
  slug: supero-dev-post-api-v1-domains-register-response
- name: PostApiV1SchemasUploadRequest
  property_count: 3
  slug: supero-dev-post-api-v1-schemas-upload-request
- name: PostApiV1SchemasUploadResponse
  property_count: 7
  slug: supero-dev-post-api-v1-schemas-upload-response
jsonld:
- class_count: 23
  name: Supero Dev Context
  property_count: 51
  slug: supero-dev-context
layout: provider
modified: '2026-11-26'
name: Supero
nav: Providers
network: true
overview: 'Supero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Multi-Tenant, Backend, and Developers.


  The Supero catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Supero''s developer surface includes authentication, signup flow, pricing, engineering blog, API reference, getting-started guide, documentation, and 24 more developer resources.'
plans:
- name: Supero Plans Pricing
  plan_count: 6
  slug: supero-dev-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 6
  name: Supero Rate Limits
  slug: supero-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Supero API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: supero-dev-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 44.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.51
  coverage:
    artifact_dirs: 22
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 85.7
    operational_transparency: 57.1
  previous_composite: 46.5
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
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Supero Authentication
  slug: supero-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Supero Domain Security
  slug: supero-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Supero Vulnerability Disclosure
  slug: supero-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: supero-dev
tags:
- Artificial Intelligence
- Platform
- Multi-Tenant
- Backend
- Developers
website: https://supero.dev/
---
