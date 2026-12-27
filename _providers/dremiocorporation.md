---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    cli: half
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
    operation_distinctiveness: na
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
  score: 17.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Dremiocorporation API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-10-24); not the provider''s own document.'
  name: Dremiocorporation API
  slug: dremiocorporation-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/dremiocorporation/capabilities/dremiocorporation-capability-edges.yml
  title: Dremiocorporation Business Capability Map
  type: CapabilityMap
  url: capabilities/dremiocorporation-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/dremiocorporation/well-known/dremiocorporation-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dremiocorporation-status-security.txt
- group: commercial
  href: https://artifacts.apis.io/dremiocorporation/plans/dremiocorporation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dremiocorporation-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dremiocorporation/rules/dremiocorporation-rules.yml
  title: ''
  type: Spectral
  url: rules/dremiocorporation-rules.yml
- group: design
  href: https://artifacts.apis.io/dremiocorporation/json-ld/dremiocorporation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dremiocorporation-context.jsonld
- group: design
  href: https://artifacts.apis.io/dremiocorporation/vocabulary/dremiocorporation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dremiocorporation-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dremiocorporation/data-model/dremiocorporation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dremiocorporation-data-model.yml
- group: build
  href: https://artifacts.apis.io/dremiocorporation/cli/dremiocorporation-cli.yml
  title: ''
  type: CLI
  url: cli/dremiocorporation-cli.yml
- group: operate
  href: https://artifacts.apis.io/dremiocorporation/changelog/dremiocorporation-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dremiocorporation-changelog.yml
- group: auth
  href: https://artifacts.apis.io/dremiocorporation/authentication/dremiocorporation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dremiocorporation-authentication.yml
- group: design
  href: https://artifacts.apis.io/dremiocorporation/conformance/dremiocorporation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dremiocorporation-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dremiocorporation/llms/dremiocorporation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dremiocorporation-llms.txt
- group: auth
  href: https://artifacts.apis.io/dremiocorporation/well-known/dremiocorporation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dremiocorporation-security.txt
- group: auth
  href: https://artifacts.apis.io/dremiocorporation/well-known/dremiocorporation-dremio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dremiocorporation-dremio-security.txt
- group: agent
  href: https://artifacts.apis.io/dremiocorporation/well-known/dremiocorporation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dremiocorporation-well-known.yml
- group: other
  href: https://artifacts.apis.io/dremiocorporation/hosts/dremiocorporation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dremiocorporation-hosts.yml
- group: other
  href: https://artifacts.apis.io/dremiocorporation/vendors/dremiocorporation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dremiocorporation-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.dremio.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dremio.com/legal/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.dremio.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dremio.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.dremio.com/sign-up/
- group: auth
  title: ''
  type: Security
  url: http://dremio.com/cloud/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dremio.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.dremio.com/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dremio-community
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.dremio.com/current/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://www.dremio.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dremio.com/current/reference/sql/commands/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dremio.com/current/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dremio.com/
- group: auth
  href: https://artifacts.apis.io/dremiocorporation/security/dremiocorporation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dremiocorporation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dremiocorporation/security/dremiocorporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dremiocorporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dremio.com
- group: commercial
  href: https://artifacts.apis.io/dremiocorporation/terms/dremiocorporation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dremiocorporation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dremiocorporation/compliance/dremiocorporation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dremiocorporation-compliance.yml
- group: other
  href: https://artifacts.apis.io/dremiocorporation/eligibility/dremiocorporation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dremiocorporation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dremiocorporation/ai-preferences/dremiocorporation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dremiocorporation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dremiocorporation/data-license/dremiocorporation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dremiocorporation-data-license.yml
coverage:
  checked: '2026-10-24'
  detail: The Dremio documentation site provides reference pages but no publicly available OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.dremio.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-24'
description: Dremio Corporation provides a modern data lakehouse platform that enables organizations to query, curate, and analyze data across clouds, on-premises, and SaaS sources. The platform combines self-service data catalog, accelerated query engine, and AI-driven analytics, supporting both cloud-native and enterprise deployments. Dremio is now part of SAP, extending its data fabric capabilities for AI and analytics use cases.
finops:
- has_sources: true
  method: derived
  name: Dremiocorporation Finops
  primary_unit: ''
  service_category: ''
  slug: dremiocorporation-finops
  template: true
image: https://www.dremio.com/wp-content/uploads/2025/12/Preview-1200x628px.webp
json_schemas:
- name: GetV0ProjectsProjectidEnginesResponse
  property_count: 16
  slug: dremiocorporation-get-v0-projects-projectid-engines-response
- name: GetV0ProjectsProjectidReflectionIdResponse
  property_count: 25
  slug: dremiocorporation-get-v0-projects-projectid-reflection-id-response
- name: PostApiv2LoginResponse
  property_count: 13
  slug: dremiocorporation-post-apiv2-login-response
- name: PostV0ProjectsProjectidEnginesRequest
  property_count: 11
  slug: dremiocorporation-post-v0-projects-projectid-engines-request
- name: PostV0ProjectsProjectidReflectionResponse
  property_count: 25
  slug: dremiocorporation-post-v0-projects-projectid-reflection-response
- name: PutV0ProjectsProjectidReflectionIdResponse
  property_count: 25
  slug: dremiocorporation-put-v0-projects-projectid-reflection-id-response
jsonld:
- class_count: 18
  name: Dremiocorporation Context
  property_count: 64
  slug: dremiocorporation-context
layout: provider
modified: '2026-10-24'
name: Dremiocorporation
nav: Providers
network: true
overview: 'Dremiocorporation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Lakehouse, Analytics, Artificial Intelligence, and SAP.


  The Dremiocorporation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dremiocorporation''s developer surface includes CLI, changelog, authentication, support, signup flow, pricing, engineering blog, and 32 more developer resources.'
plans:
- name: Dremiocorporation Plans Pricing
  plan_count: 2
  slug: dremiocorporation-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Dremiocorporation API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: dremiocorporation-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    base: 49.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.3
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 55.8
    discoverability: 76.8
    operational_transparency: 42.9
  previous_composite: 51.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dremiocorporation/dremiocorporation-2026-11-03T131038.png
security:
- kind: authentication
  name: Dremiocorporation Authentication
  slug: dremiocorporation-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dremiocorporation Domain Security
  slug: dremiocorporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dremiocorporation Vulnerability Disclosure
  slug: dremiocorporation-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dremiocorporation
tags:
- Data
- Lakehouse
- Analytics
- Artificial Intelligence
- SAP
website: https://www.dremio.com
---
