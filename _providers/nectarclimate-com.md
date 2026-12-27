---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 21.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Nectar platform providing utility management operations.
  name: Nectar API
  slug: nectar-api
- baseURL: https://external.nectarclimate.com
  baseurl_source: declared
  description: Nectar API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Nectar API
  slug: nectarclimate-com-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/nectarclimate-com/rules/nectarclimate-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nectarclimate-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nectarclimate-com/json-ld/nectarclimate-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nectarclimate-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nectarclimate-com/vocabulary/nectarclimate-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nectarclimate-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nectarclimate-com/data-model/nectarclimate-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nectarclimate-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nectarclimate-com/changelog/nectarclimate-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nectarclimate-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/nectarclimate-com/conventions/nectarclimate-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nectarclimate-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/nectarclimate-com/sandbox/nectarclimate-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nectarclimate-com-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://nectarclimate.com/terms
- group: design
  href: https://artifacts.apis.io/nectarclimate-com/conformance/nectarclimate-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nectarclimate-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nectarclimate-com/llms/nectarclimate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nectarclimate-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nectarclimate-com/a2a/nectarclimate-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nectarclimate-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/nectarclimate-com/well-known/nectarclimate-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nectarclimate-com-security.txt
- group: agent
  href: https://artifacts.apis.io/nectarclimate-com/well-known/nectarclimate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nectarclimate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nectarclimate-com/hosts/nectarclimate-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nectarclimate-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nectarclimate-com/vendors/nectarclimate-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nectarclimate-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nectarclimate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nectarclimate.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://nectarclimate.com/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://nectarclimate.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://nectarclimate.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://nectarclimate.com/docs/platform/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nectarclimate.com/
- group: auth
  href: https://artifacts.apis.io/nectarclimate-com/security/nectarclimate-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nectarclimate-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nectarclimate-com/security/nectarclimate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nectarclimate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nectarclimate.com
coverage:
  checked: '2026-12-23'
  detail: Documentation is publicly available but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or gRPC spec could be found.
  evidence:
  - status: 403
    url: https://nectarclimate.com/openapi.json
  - status: 0
    url: https://api.nectarclimate.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Nectar is an AI-native utility management platform for enterprises, offering automated utility bill collection, data completeness, audit trails, and AI-driven insights. It helps energy, finance, sustainability, and operations teams reduce costs, optimize rates, and meet ESG reporting requirements across multi‑site organizations. The platform integrates with ERP and ESG systems, provides benchmarking, and supports demand management and procurement advisory services.
image: https://nectarclimate.com/images/og/homepage.png
json_schemas:
- name: GetSiteSiteidResponse
  property_count: 9
  slug: nectarclimate-com-get-site-siteid-response
- name: GetV22CompanyResponse
  property_count: 11
  slug: nectarclimate-com-get-v22-company-response
- name: PatchAccountAccountidResponse
  property_count: 12
  slug: nectarclimate-com-patch-account-accountid-response
- name: PatchCompanyCompanyidRequest
  property_count: 9
  slug: nectarclimate-com-patch-company-companyid-request
- name: PatchCompanyCompanyidResponse
  property_count: 11
  slug: nectarclimate-com-patch-company-companyid-response
- name: PatchV22MeterMeteridResponse
  property_count: 19
  slug: nectarclimate-com-patch-v22-meter-meterid-response
jsonld:
- class_count: 19
  name: Nectarclimate Com Context
  property_count: 46
  slug: nectarclimate-com-context
layout: provider
modified: '2026-12-23'
name: Nectar
nav: Providers
network: true
overview: 'Nectar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Sustainability, Utility Management, and Artificial Intelligence.


  The Nectar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nectar''s developer surface includes changelog, sandbox, engineering blog, API reference, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Nectar API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: nectarclimate-com-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 13.2
      score: 21.0
      weight: 0.15
    base: 31.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.77
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 23.8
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nectar Domain Security
  slug: nectarclimate-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nectar Vulnerability Disclosure
  slug: nectarclimate-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nectarclimate-com
tags:
- Company
- Energy
- Sustainability
- Utility Management
- Artificial Intelligence
website: https://nectarclimate.com
---
