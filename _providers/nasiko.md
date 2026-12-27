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
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Nasiko API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Nasiko API
  slug: nasiko-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/nasiko/plans/nasiko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nasiko-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nasiko/rules/nasiko-rules.yml
  title: ''
  type: Spectral
  url: rules/nasiko-rules.yml
- group: design
  href: https://artifacts.apis.io/nasiko/json-ld/nasiko-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nasiko-context.jsonld
- group: design
  href: https://artifacts.apis.io/nasiko/vocabulary/nasiko-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nasiko-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nasiko/data-model/nasiko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nasiko-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nasiko/changelog/nasiko-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nasiko-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.nasiko.com/security
- group: auth
  href: https://artifacts.apis.io/nasiko/authentication/nasiko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nasiko-authentication.yml
- group: design
  href: https://artifacts.apis.io/nasiko/conformance/nasiko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nasiko-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nasiko/llms/nasiko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nasiko-llms.txt
- group: other
  href: https://artifacts.apis.io/nasiko/a2a/nasiko-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nasiko-a2a.yml
- group: auth
  href: https://artifacts.apis.io/nasiko/well-known/nasiko-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nasiko-security.txt
- group: agent
  href: https://artifacts.apis.io/nasiko/well-known/nasiko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nasiko-well-known.yml
- group: other
  href: https://artifacts.apis.io/nasiko/hosts/nasiko-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nasiko-hosts.yml
- group: other
  href: https://artifacts.apis.io/nasiko/vendors/nasiko-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nasiko-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nasiko.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nasiko.com
- group: auth
  title: ''
  type: Security
  url: https://www.nasiko.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nasiko.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nasiko.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nasiko-Labs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nasiko.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nasiko.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nasiko.com/reference/cli/overview
- group: auth
  href: https://artifacts.apis.io/nasiko/security/nasiko-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nasiko-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nasiko/security/nasiko-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nasiko-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nasiko/security/nasiko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nasiko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasiko.com/
created: '2026-12-23'
description: Nasiko provides an open runtime platform for AI agents, enabling enterprises to track and manage the cost, access permissions, and actions of agents across various models and providers. The service offers visibility into agent spend, usage analytics, and governance tools to ensure responsible AI deployment. By integrating with multiple AI providers, Nasiko helps organizations maintain control and accountability over their AI operations.
image: https://www.nasiko.com/assets/img/hero-map-light.webp
json_schemas:
- name: GetApiHitlIdResponse
  property_count: 11
  slug: nasiko-get-api-hitl-id-response
- name: GetApiSettingsResponse
  property_count: 12
  slug: nasiko-get-api-settings-response
- name: PostApiCapabilitiesGenerateResponse
  property_count: 3
  slug: nasiko-post-api-capabilities-generate-response
- name: PostApiFlowsFlowidStepsResponse
  property_count: 15
  slug: nasiko-post-api-flows-flowid-steps-response
- name: PostApiFlowsResponse
  property_count: 16
  slug: nasiko-post-api-flows-response
- name: PutApiSettingsRequest
  property_count: 7
  slug: nasiko-put-api-settings-request
jsonld:
- class_count: 99
  name: Nasiko Context
  property_count: 169
  slug: nasiko-context
layout: provider
modified: '2026-12-23'
name: Nasiko
nav: Providers
network: true
overview: 'Nasiko is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Runtime, Governance, Analytics, and Enterprise.


  The Nasiko catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nasiko''s developer surface includes changelog, authentication, pricing, getting-started guide, documentation, API reference, and 22 more developer resources.'
plans:
- name: Nasiko Plans Pricing
  plan_count: 4
  slug: nasiko-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Nasiko API Rules
  rule_count: 44
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 5
  slug: nasiko-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 43.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.3
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nasiko Authentication
  slug: nasiko-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nasiko Domain Security
  slug: nasiko-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Nasiko Vulnerability Disclosure
  slug: nasiko-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Nasiko Trust Center
  slug: nasiko-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: nasiko
tags:
- Artificial Intelligence
- Runtime
- Governance
- Analytics
- Enterprise
website: https://www.nasiko.com/
---
