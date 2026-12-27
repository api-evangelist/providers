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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Pebl Agentic Access
  operation_count: 58
  slug: pebl-agentic-access
  summary_line: 58 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.hellopebl.com
  baseurl_source: declared
  description: Get recommended and alternate benefit plans.
  name: Pebl Benefits API
  slug: pebl-benefits-api
- baseURL: https://api.hellopebl.com
  baseurl_source: declared
  description: Retrieve approved compensation records for an employment.
  name: Pebl Compensation API
  slug: pebl-compensation-api
- baseURL: https://api.hellopebl.com
  baseurl_source: declared
  description: Create, retrieve, and update employee profile data.
  name: Pebl Employee Profile API
  slug: pebl-employee-profile-api
- baseURL: https://api.hellopebl.com
  baseurl_source: declared
  description: The Health Check API from Pebl, for health check.
  name: Pebl Health Check API
  slug: pebl-health-check-api
- baseURL: https://api.hellopebl.com
  baseurl_source: declared
  description: Create and list leads representing contacts who have consented to be contacted about Pebl EOR services.
  name: Pebl Lead Generation API
  slug: pebl-lead-generation-api
- baseURL: https://api.hellopebl.com
  baseurl_source: declared
  description: Submit resignation and termination requests for employees, look up the reasons that can be used, and track each request.
  name: Pebl Offboarding API
  slug: pebl-offboarding-api
- baseURL: https://api.hellopebl.com
  baseurl_source: declared
  description: Generate, approve, and send employment offers to candidates.
  name: Pebl Offer Generation API
  slug: pebl-offer-generation-api
- baseURL: https://api.hellopebl.com
  baseurl_source: declared
  description: The Options API from Pebl, for options.
  name: Pebl Options API
  slug: pebl-options-api
- baseURL: https://api.hellopebl.com
  baseurl_source: declared
  description: Generate cost estimates for employing people in specific countries before committing to a hire.
  name: Pebl Quote Generation API
  slug: pebl-quote-generation-api
- baseURL: https://api.hellopebl.com
  baseurl_source: declared
  description: Submit time off requests on behalf of employees and manage approvals.
  name: Pebl Time Off API
  slug: pebl-time-off-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/pebl/agentic-access/pebl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pebl-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pebl/rules/pebl-rules.yml
  title: ''
  type: Spectral
  url: rules/pebl-rules.yml
- group: design
  href: https://artifacts.apis.io/pebl/json-ld/pebl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pebl-context.jsonld
- group: design
  href: https://artifacts.apis.io/pebl/vocabulary/pebl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pebl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pebl/data-model/pebl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pebl-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://hellopebl.com/platform/security/
- group: design
  href: https://artifacts.apis.io/pebl/errors/pebl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pebl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pebl/conformance/pebl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pebl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pebl/llms/pebl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pebl-llms.txt
- group: other
  href: https://artifacts.apis.io/pebl/hosts/pebl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pebl-hosts.yml
- group: other
  href: https://artifacts.apis.io/pebl/vendors/pebl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pebl-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hellopebl.com/legal/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://help.hellopebl.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hellopebl.com/
- group: auth
  title: ''
  type: Security
  url: https://hellopebl.com/platform/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hellopebl.com/legal/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://hellopebl.com/company/news/
- group: company
  title: ''
  type: Blog
  url: https://hellopebl.com/resources/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.hellopebl.com/getting-started/api-key
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hellopebl.com/
- group: auth
  href: https://artifacts.apis.io/pebl/authentication/pebl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pebl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pebl/security/pebl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pebl-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pebl/security/pebl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pebl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hellopebl.com
created: '2026-12-14'
description: Pebl provides a global HR platform and employer of record services, enabling companies to hire, pay, and support talent across more than 185 countries. Leveraging AI-powered tools, Pebl simplifies international payroll, compliance, and employee benefits, offering a unified solution for managing a distributed workforce. The platform includes features such as automated tax calculations, local labor law adherence, and integrated benefits administration, aiming to reduce administrative overhead for businesses expanding globally.
image: https://cdn.sanity.io/images/pvl3ftbb/production/d6cea737f660427d2e13a917034299f1281f74c4-1200x675.jpg?rect=0,23,1200,630&w=1200&h=630&fit=crop
json_schemas:
- name: cancelTimeOffGetResponse
  property_count: 7
  slug: pebl-cancel-time-off-get-response
- name: employmentEndRequestGetResponse
  property_count: 42
  slug: pebl-employment-end-request-get-response
- name: employmentEndRequestPostRequest
  property_count: 10
  slug: pebl-employment-end-request-post-request
- name: offersListResponse
  property_count: 2
  slug: pebl-offers-list-response
- name: reviewTimeOffGetResponse
  property_count: 7
  slug: pebl-review-time-off-get-response
- name: timeOffBalanceGetResponse
  property_count: 3
  slug: pebl-time-off-balance-get-response
jsonld:
- class_count: 103
  name: Pebl Context
  property_count: 169
  slug: pebl-context
layout: provider
modified: '2026-12-14'
name: Pebl
nav: Providers
network: true
overview: 'Pebl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Benefits API, Compensation API, Employee Profile API, and 7 more. Tagged areas include Human Resources, Payroll, Global Workforce, Employer of Record, and Artificial Intelligence.


  The Pebl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pebl''s developer surface includes support, engineering blog, getting-started guide, documentation, authentication, and 19 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Pebl API Rules
  rule_count: 69
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 12
  slug: pebl-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.63
      facet: regulatory
      mean: 18.8
      score: 29.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.97
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pebl Authentication
  slug: pebl-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Pebl Domain Security
  slug: pebl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Pebl Trust Center
  slug: pebl-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: pebl
tags:
- Human Resources
- Payroll
- Global Workforce
- Employer of Record
- Artificial Intelligence
website: https://hellopebl.com
---
