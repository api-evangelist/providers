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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 19.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Preqin Agentic Access
  operation_count: 40
  slug: preqin-agentic-access
  summary_line: 40 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.preqin.com
  baseurl_source: declared
  description: Information relating to a user's API subscription
  name: Preqin Active User Subscription Info API
  slug: preqin-active-user-subscription-info-api
- baseURL: https://api.preqin.com
  baseurl_source: declared
  description: Acquire access tokens for the Operational API using your username and API key.
  name: Preqin Connect API
  slug: preqin-connect-api
- baseURL: https://api.preqin.com
  baseurl_source: declared
  description: Access Preqin Deal data, including deal details and service provider information.
  name: Preqin Deal API
  slug: preqin-deal-api
- baseURL: https://api.preqin.com
  baseurl_source: declared
  description: Fund data, including lookups by service provider and investor.
  name: Preqin Fund API
  slug: preqin-fund-api
- baseURL: https://api.preqin.com
  baseurl_source: declared
  description: Endpoints for accessing Preqin Fund Manager data, including firm details, contacts, and deals.
  name: Preqin Fund Manager API
  slug: preqin-fund-manager-api
- baseURL: https://api.preqin.com
  baseurl_source: declared
  description: Fund Performance data for various asset classes.
  name: Preqin Fund Performance API
  slug: preqin-fund-performance-api
- baseURL: https://api.preqin.com
  baseurl_source: declared
  description: Investment Consultant data and related information
  name: Preqin Investment Consultant API
  slug: preqin-investment-consultant-api
- baseURL: https://api.preqin.com
  baseurl_source: declared
  description: Retrieve investor profiles, preferences, and allocation details.
  name: Preqin Investor API
  slug: preqin-investor-api
- baseURL: https://api.preqin.com
  baseurl_source: declared
  description: Retrieve investor commitment data, including commitment sizes and the funds and managers to which investors have committed.
  name: Preqin Investor Commitment (Add-on) API
  slug: preqin-investor-commitment-add-on-api
- baseURL: https://api.preqin.com
  baseurl_source: declared
  description: Investor News data
  name: Preqin News API
  slug: preqin-news-api
- baseURL: https://api.preqin.com
  baseurl_source: declared
  description: Information about Service Providers, their deals, funds, contacts, and addresses.
  name: Preqin Service Provider API
  slug: preqin-service-provider-api
artifact_total: 44
common:
- group: other
  href: https://artifacts.apis.io/preqin/capabilities/preqin-capability-edges.yml
  title: Preqin Business Capability Map
  type: CapabilityMap
  url: capabilities/preqin-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/preqin/agentic-access/preqin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/preqin-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/preqin/rules/preqin-rules.yml
  title: ''
  type: Spectral
  url: rules/preqin-rules.yml
- group: design
  href: https://artifacts.apis.io/preqin/json-ld/preqin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/preqin-context.jsonld
- group: design
  href: https://artifacts.apis.io/preqin/vocabulary/preqin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/preqin-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/preqin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/preqin/data-model/preqin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/preqin-data-model.yml
- group: operate
  href: https://artifacts.apis.io/preqin/changelog/preqin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/preqin-changelog.yml
- group: design
  href: https://artifacts.apis.io/preqin/errors/preqin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/preqin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/preqin/conformance/preqin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/preqin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/preqin/well-known/preqin-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/preqin-help-security.txt
- group: agent
  href: https://artifacts.apis.io/preqin/well-known/preqin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/preqin-well-known.yml
- group: other
  href: https://artifacts.apis.io/preqin/hosts/preqin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/preqin-hosts.yml
- group: other
  href: https://artifacts.apis.io/preqin/vendors/preqin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/preqin-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.preqin.com/policies/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.preqin.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://www.preqin.com/registerinterest/demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.preqin.com/policies/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://developer.preqin.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/preqin
- group: auth
  href: https://artifacts.apis.io/preqin/authentication/preqin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/preqin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/preqin/security/preqin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preqin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.preqin.com/
created: '2026-11-09'
description: Preqin provides data, analytics and insights on alternative assets and private markets. It serves investors, fund managers and service providers with comprehensive research, benchmarks, performance data, fundraising information, and deal flow across private equity, hedge funds, real estate, infrastructure, private debt and natural resources. The platform offers tools for market intelligence, portfolio analysis and strategic decision‑making, helping clients navigate the complex landscape of private capital.
image: https://images.ctfassets.net/zf87m07ner47/2IXh2VFCSRumesciJ1Mhoh/73ae2b52b3bc33113c22c86e12883a93/Preqin-logo_1__1_.svg
json_schemas:
- name: DocumentOfContactsResponse
  property_count: 2
  slug: preqin-document-of-contacts-response
- name: DocumentOfDealByFundManagerResponse
  property_count: 2
  slug: preqin-document-of-deal-by-fund-manager-response
- name: DocumentOfDealServiceProviderLookupResponse
  property_count: 2
  slug: preqin-document-of-deal-service-provider-lookup-response
- name: DocumentOfFundInvestorLookupResponse
  property_count: 2
  slug: preqin-document-of-fund-investor-lookup-response
- name: DocumentOfFundManagersResponse
  property_count: 2
  slug: preqin-document-of-fund-managers-response
- name: DocumentOfFundMetricsResponse
  property_count: 2
  slug: preqin-document-of-fund-metrics-response
- name: DocumentOfFundPerformanceAUMResponse
  property_count: 2
  slug: preqin-document-of-fund-performance-aumresponse
- name: DocumentOfFundPerformanceCashFlowResponse
  property_count: 2
  slug: preqin-document-of-fund-performance-cash-flow-response
- name: DocumentOfFundPerformanceResponsePE
  property_count: 2
  slug: preqin-document-of-fund-performance-response-pe
- name: DocumentOfFundPerformanceResponse
  property_count: 2
  slug: preqin-document-of-fund-performance-response
- name: DocumentOfFundServiceProviderLookupResponse
  property_count: 2
  slug: preqin-document-of-fund-service-provider-lookup-response
- name: DocumentOfFundsResponse
  property_count: 2
  slug: preqin-document-of-funds-response
- name: DocumentOfHFFundResponse
  property_count: 2
  slug: preqin-document-of-hffund-response
- name: DocumentOfInvestmentConsultantAddressResponse
  property_count: 2
  slug: preqin-document-of-investment-consultant-address-response
- name: DocumentOfInvestmentConsultantContactResponse
  property_count: 2
  slug: preqin-document-of-investment-consultant-contact-response
- name: DocumentOfInvestmentConsultantKnownClientsResponse
  property_count: 2
  slug: preqin-document-of-investment-consultant-known-clients-response
- name: DocumentOfInvestorCommitmentHFResponse
  property_count: 2
  slug: preqin-document-of-investor-commitment-hfresponse
- name: DocumentOfInvestorCommitmentINFResponse
  property_count: 2
  slug: preqin-document-of-investor-commitment-infresponse
- name: DocumentOfInvestorCommitmentNRResponse
  property_count: 2
  slug: preqin-document-of-investor-commitment-nrresponse
- name: DocumentOfInvestorCommitmentPDResponse
  property_count: 2
  slug: preqin-document-of-investor-commitment-pdresponse
- name: DocumentOfInvestorCommitmentPEResponse
  property_count: 2
  slug: preqin-document-of-investor-commitment-peresponse
- name: DocumentOfInvestorCommitmentREResponse
  property_count: 2
  slug: preqin-document-of-investor-commitment-reresponse
- name: DocumentOfInvestorsAddressResponse
  property_count: 2
  slug: preqin-document-of-investors-address-response
- name: DocumentOfInvestorsResponse
  property_count: 2
  slug: preqin-document-of-investors-response
- name: DocumentOfNewsResponse
  property_count: 2
  slug: preqin-document-of-news-response
- name: DocumentOfServiceProviderFundsLookupResponse
  property_count: 2
  slug: preqin-document-of-service-provider-funds-lookup-response
- name: RefreshTokenResponse
  property_count: 6
  slug: preqin-refresh-token-response
jsonld:
- class_count: 87
  name: Preqin Context
  property_count: 1060
  slug: preqin-context
layout: provider
modified: '2026-11-09'
name: Preqin
nav: Providers
network: true
overview: 'Preqin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Active User Subscription Info API, Connect API, Deal API, and 8 more. Tagged areas include Company, Alternative Assets, Data, Analytics, and Private Markets.


  The Preqin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Preqin''s developer surface includes changelog, support, signup flow, API reference, authentication, and 18 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Preqin API Rules
  rule_count: 61
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 14
  slug: preqin-rules
score:
  band: developing
  composite: 42.5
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
    base: 41.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.54
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 18.0
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Preqin Authentication
  slug: preqin-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Preqin Domain Security
  slug: preqin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: preqin-auth-token
  slug: preqin-auth-token
  url: https://artifacts.apis.io/preqin/skills/preqin-auth-token.md
slug: preqin
tags:
- Company
- Alternative Assets
- Data
- Analytics
- Private Markets
- Research
website: https://www.preqin.com/
---
