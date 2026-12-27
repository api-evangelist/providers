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
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Access your organization's people, groups, documents, and document requests.
  name: ClearPolicy API
  slug: clearpolicy-api
- baseURL: https://api.clearpolicy.app/api/v1
  baseurl_source: declared
  description: Access your organization's people, groups, documents, and document requests. API tokens are organization-scoped and require an active trial or subscription. Owners and administrators can use all liste
  name: ClearPolicy API API
  slug: clearpolicy-api-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/clearpolicy-app/rules/clearpolicy-app-rules.yml
  title: ''
  type: Spectral
  url: rules/clearpolicy-app-rules.yml
- group: design
  href: https://artifacts.apis.io/clearpolicy-app/json-ld/clearpolicy-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clearpolicy-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/clearpolicy-app/vocabulary/clearpolicy-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clearpolicy-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clearpolicy-app/conformance/clearpolicy-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearpolicy-app-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/clearpolicy-app/plans/clearpolicy-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearpolicy-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clearpolicy-app/data-model/clearpolicy-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clearpolicy-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/clearpolicy-app/changelog/clearpolicy-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clearpolicy-app-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.clearpolicy.app/security/
- group: auth
  href: https://artifacts.apis.io/clearpolicy-app/authentication/clearpolicy-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clearpolicy-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/clearpolicy-app/errors/clearpolicy-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clearpolicy-app-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/clearpolicy-app/llms/clearpolicy-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearpolicy-app-llms.txt
- group: other
  href: https://artifacts.apis.io/clearpolicy-app/a2a/clearpolicy-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/clearpolicy-app-a2a.yml
- group: auth
  href: https://artifacts.apis.io/clearpolicy-app/well-known/clearpolicy-app-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clearpolicy-app-www-security.txt
- group: auth
  href: https://artifacts.apis.io/clearpolicy-app/well-known/clearpolicy-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clearpolicy-app-security.txt
- group: auth
  href: https://artifacts.apis.io/clearpolicy-app/well-known/clearpolicy-app-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clearpolicy-app-app-security.txt
- group: auth
  href: https://artifacts.apis.io/clearpolicy-app/well-known/clearpolicy-app-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clearpolicy-app-api-security.txt
- group: agent
  href: https://artifacts.apis.io/clearpolicy-app/well-known/clearpolicy-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clearpolicy-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/clearpolicy-app/hosts/clearpolicy-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clearpolicy-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/clearpolicy-app/vendors/clearpolicy-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clearpolicy-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clearpolicy.app/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://www.clearpolicy.app/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearpolicy.app/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.clearpolicy.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.clearpolicy.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.clearpolicy.app/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clearpolicy.app/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clearpolicy.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clearpolicy.app/api-reference/me/get-current-user
- group: auth
  href: https://artifacts.apis.io/clearpolicy-app/security/clearpolicy-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clearpolicy-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clearpolicy-app/security/clearpolicy-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clearpolicy-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clearpolicy-app/security/clearpolicy-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearpolicy-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clearpolicy.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clearpolicy.app/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.clearpolicy.app/support/
- group: commercial
  href: https://artifacts.apis.io/clearpolicy-app/terms/clearpolicy-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clearpolicy-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clearpolicy-app/privacy/clearpolicy-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clearpolicy-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clearpolicy-app/eligibility/clearpolicy-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clearpolicy-app-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clearpolicy-app/data-license/clearpolicy-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clearpolicy-app-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.clearpolicy.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.clearpolicy.app/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://clearpolicy.app/openapi.json
  - status: null
    url: https://app.clearpolicy.app/openapi.json
  - status: null
    url: https://docs.clearpolicy.app/openapi.json
  - status: null
    url: https://docs.clearpolicy.app/mcp
  - status: null
    url: https://www.clearpolicy.app/openapi.json
  - status: null
    url: https://api.clearpolicy.app/openapi.json
  reason: partner-login
  state: gated
created: '2026-11-03'
description: ClearPolicy provides policy acknowledgment and e‑signature software for small teams, nonprofits, churches, and volunteer‑led organizations. Users can upload policies, send them for signatures, and automatically follow up to ensure completion. The platform offers a 30‑day free trial and then a subscription at $29 per month, with unlimited people and documents. It emphasizes ease of use, compliance tracking, and secure proof of acknowledgment for businesses and community groups.
finops:
- has_sources: true
  method: derived
  name: ClearPolicy Finops
  primary_unit: seat
  service_category: ''
  slug: clearpolicy-app-finops
  template: false
image: https://www.clearpolicy.app/_astro/og-image.Do-T3NVu_Z1rQFsi.jpg
json_schemas:
- name: AddGroupPeopleRequest
  property_count: 1
  slug: clearpolicy-app-add-group-people-request
- name: AttestationRequest
  property_count: 21
  slug: clearpolicy-app-attestation-request
- name: CreateAttestationRequestBody
  property_count: 4
  slug: clearpolicy-app-create-attestation-request-body
- name: CreatePersonRequest
  property_count: 4
  slug: clearpolicy-app-create-person-request
- name: Me
  property_count: 4
  slug: clearpolicy-app-me
- name: Person
  property_count: 12
  slug: clearpolicy-app-person
jsonld:
- class_count: 17
  name: Clearpolicy App Context
  property_count: 57
  slug: clearpolicy-app-context
layout: provider
modified: '2026-11-03'
name: ClearPolicy
nav: Providers
network: true
overview: 'ClearPolicy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Policy, E-Signature, Software-as-a-Service, Small Business, and Non-Profit.


  The ClearPolicy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClearPolicy''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, API reference, pricing, and 33 more developer resources.'
plans:
- name: ClearPolicy Plans Pricing
  plan_count: 1
  slug: clearpolicy-app-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: ClearPolicy API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: clearpolicy-app-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.31
  coverage:
    artifact_dirs: 33
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 52.8
    discoverability: 83.9
    operational_transparency: 23.8
  previous_composite: 59.3
  provenance:
    conformance: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ClearPolicy Authentication
  slug: clearpolicy-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ClearPolicy Domain Security
  slug: clearpolicy-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ClearPolicy Vulnerability Disclosure
  slug: clearpolicy-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ClearPolicy Trust Center
  slug: clearpolicy-app-trust-center
  summary_line: trust center published
slug: clearpolicy-app
tags:
- Policy
- E-Signature
- Software-as-a-Service
- Small Business
- Non-Profit
website: https://clearpolicy.app/
---
