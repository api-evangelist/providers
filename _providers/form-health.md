---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Form Health Agentic Access
  operation_count: 25
  slug: form-health-agentic-access
  summary_line: 25 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.formhealth.co
  baseurl_source: declared
  description: The core API from Form Health, for core.
  name: Form Health Core API
  slug: form-health-core-api
- baseURL: https://api.formhealth.co
  baseurl_source: declared
  description: The mcp API from Form Health, for mcp.
  name: Form Health MCP API
  slug: form-health-mcp-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/form-health/conformance/form-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/form-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/form-health/agentic-access/form-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/form-health-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/form-health/rules/form-health-rules.yml
  title: ''
  type: Spectral
  url: rules/form-health-rules.yml
- group: design
  href: https://artifacts.apis.io/form-health/json-ld/form-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/form-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/form-health/vocabulary/form-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/form-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/form-health/data-model/form-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/form-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/form-health/errors/form-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/form-health-problem-types.yml
- group: other
  href: https://artifacts.apis.io/form-health/hosts/form-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/form-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/form-health/vendors/form-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/form-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.formhealth.co/legal/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.formhealth.co/
- group: start
  title: ''
  type: SignUp
  url: https://www.formhealth.co/learning-center/registered-dietitians-in-medical-weight-loss
- group: company
  title: ''
  type: Newsroom
  url: https://www.formhealth.co/press
- group: company
  title: ''
  type: Blog
  url: https://www.formhealth.co/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.formhealth.co/article/429-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://help.formhealth.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/formhealth
- group: auth
  href: https://artifacts.apis.io/form-health/authentication/form-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/form-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/form-health/security/form-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/form-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.formhealth.co/
created: '2026-12-16'
description: Form Health provides an online medical weight loss clinic that delivers personalized, physician‑led obesity and cardiometabolic care to individuals. It also offers employers, health plans, consultants and health providers access to obesity management medications and comprehensive care programs for their members or employees.
json_schemas:
- name: ClientErrorReport
  property_count: 7
  slug: form-health-client-error-report
- name: DryRunResult
  property_count: 4
  slug: form-health-dry-run-result
- name: FormResponse
  property_count: 15
  slug: form-health-form-response
- name: PageResponse
  property_count: 6
  slug: form-health-page-response
- name: ResourceMeta
  property_count: 23
  slug: form-health-resource-meta
- name: ShowResponse
  property_count: 10
  slug: form-health-show-response
jsonld:
- class_count: 51
  name: Form Health Context
  property_count: 223
  slug: form-health-context
layout: provider
modified: '2026-12-16'
name: Form Health
nav: Providers
network: true
overview: 'Form Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Core API and MCP API. Tagged areas include Weight Loss, Obesity Management, Health Plans, and Clinical Care.


  The Form Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Form Health''s developer surface includes signup flow, engineering blog, getting-started guide, documentation, authentication, and 15 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Form Health API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 5
  slug: form-health-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 12.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.88
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 36.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Form Health Authentication
  slug: form-health-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Form Health Domain Security
  slug: form-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: form-health
tags:
- Weight Loss
- Obesity Management
- Health Plans
- Clinical Care
website: https://www.formhealth.co/
---
