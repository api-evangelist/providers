---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Privco Agentic Access
  operation_count: 20
  slug: privco-agentic-access
  summary_line: 20 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.privco.com/v3
  baseurl_source: declared
  description: The Contact API from Privco, for contact.
  name: Privco Contact API
  slug: privco-contact-api
- baseURL: https://api.privco.com/v3
  baseurl_source: declared
  description: The Finance API from Privco, for finance.
  name: Privco Finance API
  slug: privco-finance-api
- baseURL: https://api.privco.com/v3
  baseurl_source: declared
  description: The Identification API from Privco, for identification.
  name: Privco Identification API
  slug: privco-identification-api
- baseURL: https://api.privco.com/v3
  baseurl_source: declared
  description: The M&A Deals API from Privco, for m&a deals.
  name: Privco M&A Deals API
  slug: privco-m-a-deals-api
- baseURL: https://api.privco.com/v3
  baseurl_source: declared
  description: The People API from Privco, for people.
  name: Privco People API
  slug: privco-people-api
- baseURL: https://api.privco.com/v3
  baseurl_source: declared
  description: The Profile API from Privco, for profile.
  name: Privco Profile API
  slug: privco-profile-api
- baseURL: https://api.privco.com/v3
  baseurl_source: declared
  description: The Retirement plans API from Privco, for retirement plans.
  name: Privco Retirement plans API
  slug: privco-retirement-plans-api
- baseURL: https://api.privco.com/v3
  baseurl_source: declared
  description: The Search API from Privco, for search.
  name: Privco Search API
  slug: privco-search-api
- baseURL: https://api.privco.com/v3
  baseurl_source: declared
  description: The Usage & Logging API from Privco, for usage & logging.
  name: Privco Usage & Logging API
  slug: privco-usage-logging-api
- baseURL: https://api.privco.com/v3
  baseurl_source: declared
  description: The VC Deals API from Privco, for vc deals.
  name: Privco VC Deals API
  slug: privco-vc-deals-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/privco/agentic-access/privco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/privco-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/privco/rules/privco-rules.yml
  title: ''
  type: Spectral
  url: rules/privco-rules.yml
- group: design
  href: https://artifacts.apis.io/privco/json-ld/privco-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/privco-context.jsonld
- group: design
  href: https://artifacts.apis.io/privco/vocabulary/privco-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/privco-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/privco/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/privco/data-model/privco-data-model.yml
  title: ''
  type: DataModel
  url: data-model/privco-data-model.yml
- group: auth
  href: https://artifacts.apis.io/privco/authentication/privco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/privco-authentication.yml
- group: design
  href: https://artifacts.apis.io/privco/errors/privco-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/privco-problem-types.yml
- group: design
  href: https://artifacts.apis.io/privco/conformance/privco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/privco-conformance.yml
- group: agent
  href: https://artifacts.apis.io/privco/llms/privco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/privco-llms.txt
- group: other
  href: https://artifacts.apis.io/privco/hosts/privco-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/privco-hosts.yml
- group: other
  href: https://artifacts.apis.io/privco/vendors/privco-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/privco-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.privco.com/knowledge-bank/RegisteredAgent
- group: auth
  title: ''
  type: Security
  url: https://www.privco.com/knowledge-bank/Security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.privco.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.privco.com/knowledge-bank/Management
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/privco
- group: auth
  href: https://artifacts.apis.io/privco/security/privco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/privco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.privco.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.privco.com/api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.privco.com/downloads/privco-api-v3-openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.privco.com/api-documentation#quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.privco.com/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.privco.com/insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.privco.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.privco.com/privacy-policy
created: '2026-12-19'
description: Privco provides a financial intelligence platform offering detailed data on private companies in the United States, including revenue, ownership, M&A activity, and executive information. Users can search, filter, and export company profiles, and developers can access the data via a RESTful API for integration into applications and AI agents.
image: https://www.privco.com/images/header-image.png
json_schemas:
- name: CompanyInputDto
  property_count: 19
  slug: privco-company-input-dto
- name: CompanySearchRequestDto
  property_count: 4
  slug: privco-company-search-request-dto
- name: DealSearchRequestDto
  property_count: 4
  slug: privco-deal-search-request-dto
- name: FundingSearchRequestDto
  property_count: 4
  slug: privco-funding-search-request-dto
- name: PeopleSearchRequestDto
  property_count: 4
  slug: privco-people-search-request-dto
jsonld:
- class_count: 34
  name: Privco Context
  property_count: 91
  slug: privco-context
layout: provider
modified: '2026-12-19'
name: Privco
nav: Providers
network: true
overview: 'Privco publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Contact API, Finance API, Identification API, and 7 more. Tagged areas include Financial Data, Private Companies, Data Analytics, and Business Intelligence.


  The Privco catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Privco''s developer surface includes authentication, signup flow, pricing, documentation, API reference, getting-started guide, support, and 19 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Privco API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 6
  slug: privco-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.06
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 52.8
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Privco Authentication
  slug: privco-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Privco Domain Security
  slug: privco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: privco
tags:
- Financial Data
- Private Companies
- Data Analytics
- Business Intelligence
website: https://www.privco.com
---
