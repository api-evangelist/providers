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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: self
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
  score: 41.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Organisations and people in the Galactica Entity Standard v1
  name: Data Galactica API
  slug: data-galactica-api
- baseURL: https://api.datagalactica.com
  baseurl_source: declared
  description: Organisations and people in the Galactica Entity Standard v1 (https://datagalactica.com/standard), each with a permanent
  name: Data Galactica API API
  slug: data-galactica-api-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/datagalactica-com/rules/datagalactica-com-rules.yml
  title: ''
  type: Spectral
  url: rules/datagalactica-com-rules.yml
- group: design
  href: https://artifacts.apis.io/datagalactica-com/json-ld/datagalactica-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datagalactica-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/datagalactica-com/vocabulary/datagalactica-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datagalactica-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datagalactica-com/conformance/datagalactica-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datagalactica-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/datagalactica-com/plans/datagalactica-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datagalactica-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datagalactica-com/data-model/datagalactica-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datagalactica-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/datagalactica-com/conventions/datagalactica-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datagalactica-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://datagalactica.com/terms
- group: auth
  href: https://artifacts.apis.io/datagalactica-com/authentication/datagalactica-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datagalactica-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/datagalactica-com/errors/datagalactica-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datagalactica-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/datagalactica-com/llms/datagalactica-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datagalactica-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/datagalactica-com/well-known/datagalactica-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datagalactica-com-security.txt
- group: agent
  href: https://artifacts.apis.io/datagalactica-com/well-known/datagalactica-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datagalactica-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/datagalactica-com/hosts/datagalactica-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datagalactica-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/datagalactica-com/vendors/datagalactica-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datagalactica-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datagalactica.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datagalactica.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://datagalactica.com/people/function/media
- group: start
  title: ''
  type: Login
  url: https://datagalactica.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://datagalactica.com/blog/data-galactica-api-quickstart
- group: auth
  href: https://artifacts.apis.io/datagalactica-com/security/datagalactica-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/datagalactica-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datagalactica-com/security/datagalactica-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datagalactica-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datagalactica.com/
- group: docs
  title: ''
  type: APIReference
  url: https://datagalactica.com/api/docs
- group: docs
  title: ''
  type: Documentation
  url: https://datagalactica.com/api/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://datagalactica.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://datagalactica.com/pricing
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://datagalactica.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://datagalactica.com/mcp
  - status: 401
    url: https://api.datagalactica.com/mcp
  - status: 200
    url: https://datagalactica.com/
  reason: partner-login
  state: gated
created: '2026-11-04'
description: Data Galactica provides a permanent ID registry for every person and company, enabling verification, prospecting, and data enrichment across industries. The platform offers searchable databases, API access, and tools for confirming corporate identities, tracking company information, and integrating Galactica IDs into applications for reliable entity resolution.
finops:
- has_sources: true
  method: derived
  name: Data Galactica Finops
  primary_unit: ''
  service_category: ''
  slug: datagalactica-com-finops
  template: true
image: https://datagalactica.com/og/home.png
json_schemas:
- name: Contribution
  property_count: 9
  slug: datagalactica-com-contribution
- name: Decision
  property_count: 6
  slug: datagalactica-com-decision
- name: Hit
  property_count: 11
  slug: datagalactica-com-hit
- name: Organization
  property_count: 34
  slug: datagalactica-com-organization
- name: Person
  property_count: 34
  slug: datagalactica-com-person
- name: Verification
  property_count: 7
  slug: datagalactica-com-verification
jsonld:
- class_count: 19
  name: Datagalactica Com Context
  property_count: 89
  slug: datagalactica-com-context
layout: provider
modified: '2026-11-04'
name: Data Galactica
nav: Providers
network: true
overview: 'Data Galactica publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Data, Identity, Registry, and Prospecting.


  The Data Galactica catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Data Galactica''s developer surface includes authentication, getting-started guide, API reference, documentation, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: Data Galactica Plans Pricing
  plan_count: 3
  slug: datagalactica-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Data Galactica API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: datagalactica-com-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.09
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 48.1
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.1
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Data Galactica Authentication
  slug: datagalactica-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Data Galactica Domain Security
  slug: datagalactica-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Data Galactica Vulnerability Disclosure
  slug: datagalactica-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: datagalactica-com
tags:
- Data
- Identity
- Registry
- Prospecting
website: https://datagalactica.com/
---
