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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: 3GPP Scout Agentic Access
  operation_count: 82
  slug: 3gppscout-com-agentic-access
  summary_line: 82 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The analysis API from 3GPP Scout — 2 operation(s) for analysis.
  name: 3GPP Scout Analysis API
  slug: 3gppscout-com-analysis-api
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The documents API from 3GPP Scout — 2 operation(s) for documents.
  name: 3GPP Scout Documents API
  slug: 3gppscout-com-documents-api
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The follow API from 3GPP Scout — 8 operation(s) for follow.
  name: 3GPP Scout Follow API
  slug: 3gppscout-com-follow-api
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The images API from 3GPP Scout — 1 operation(s) for images.
  name: 3GPP Scout Images API
  slug: 3gppscout-com-images-api
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The meetings API from 3GPP Scout — 4 operation(s) for meetings.
  name: 3GPP Scout Meetings API
  slug: 3gppscout-com-meetings-api
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The news API from 3GPP Scout — 1 operation(s) for news.
  name: 3GPP Scout News API
  slug: 3gppscout-com-news-api
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The organizations API from 3GPP Scout — 2 operation(s) for organizations.
  name: 3GPP Scout Organizations API
  slug: 3gppscout-com-organizations-api
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The positions API from 3GPP Scout — 2 operation(s) for positions.
  name: 3GPP Scout Positions API
  slug: 3gppscout-com-positions-api
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The rfcs API from 3GPP Scout — 2 operation(s) for rfcs.
  name: 3GPP Scout Rfcs API
  slug: 3gppscout-com-rfcs-api
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The search API from 3GPP Scout — 3 operation(s) for search.
  name: 3GPP Scout Search API
  slug: 3gppscout-com-search-api
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The sections API from 3GPP Scout — 6 operation(s) for sections.
  name: 3GPP Scout Sections API
  slug: 3gppscout-com-sections-api
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The system API from 3GPP Scout — 1 operation(s) for system.
  name: 3GPP Scout System API
  slug: 3gppscout-com-system-api
- baseURL: https://api.3gppscout.com
  baseurl_source: declared
  description: The tdocs API from 3GPP Scout — 5 operation(s) for tdocs.
  name: 3GPP Scout Tdocs API
  slug: 3gppscout-com-tdocs-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/3gppscout-com/agentic-access/3gppscout-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/3gppscout-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/3gppscout-com/rules/3gppscout-com-rules.yml
  title: ''
  type: Spectral
  url: rules/3gppscout-com-rules.yml
- group: design
  href: https://artifacts.apis.io/3gppscout-com/json-ld/3gppscout-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/3gppscout-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/3gppscout-com/vocabulary/3gppscout-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/3gppscout-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/3gppscout-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/3gppscout-com/data-model/3gppscout-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/3gppscout-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/3gppscout-com/authentication/3gppscout-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/3gppscout-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/3gppscout-com/errors/3gppscout-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/3gppscout-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/3gppscout-com/conformance/3gppscout-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/3gppscout-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/3gppscout-com/llms/3gppscout-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3gppscout-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/3gppscout-com/well-known/3gppscout-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/3gppscout-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/3gppscout-com/hosts/3gppscout-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/3gppscout-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/3gppscout-com/vendors/3gppscout-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/3gppscout-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://3gppscout.com/terms
- group: operate
  title: ''
  type: Support
  url: https://3gppscout.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://3gppscout.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://3gppscout.com/newsroom/
- group: docs
  title: ''
  type: Documentation
  url: https://api.3gppscout.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.3gppscout.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://api.3gppscout.com/redoc
- group: auth
  href: https://artifacts.apis.io/3gppscout-com/security/3gppscout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3gppscout-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://3gppscout.com/
- group: commercial
  href: https://artifacts.apis.io/3gppscout-com/terms/3gppscout-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/3gppscout-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/3gppscout-com/privacy/3gppscout-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3gppscout-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/3gppscout-com/eligibility/3gppscout-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/3gppscout-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/3gppscout-com/ai-preferences/3gppscout-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/3gppscout-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/3gppscout-com/data-license/3gppscout-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/3gppscout-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.3gppscout.com/openapi.json
  - status: 401
    url: https://api.3gppscout.com/mcp
  - status: 200
    url: https://3gppscout.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: 3GPP Scout provides a hosted 3GPP MCP server and REST API that enables semantic search across the full 3GPP TS/TR corpus from Release 15 through Release 20. Users can query standards documents, receive exact release, section, and source text citations, and integrate the service via AI agents. The free Explorer plan offers 150 API/MCP requests per month without requiring a credit card.
json_schemas:
- name: CombinedSearchRequest
  property_count: 15
  slug: 3gppscout-com-combined-search-request
- name: CreateTrackerRequest
  property_count: 9
  slug: 3gppscout-com-create-tracker-request
- name: DocumentInfo
  property_count: 13
  slug: 3gppscout-com-document-info
- name: HealthResponse
  property_count: 4
  slug: 3gppscout-com-health-response
- name: ImageSearchRequest
  property_count: 8
  slug: 3gppscout-com-image-search-request
- name: PositionSearchRequest
  property_count: 6
  slug: 3gppscout-com-position-search-request
- name: ProposalComparisonRequest
  property_count: 4
  slug: 3gppscout-com-proposal-comparison-request
- name: ProposalComparisonResponse
  property_count: 7
  slug: 3gppscout-com-proposal-comparison-response
- name: RfcSearchRequest
  property_count: 7
  slug: 3gppscout-com-rfc-search-request
- name: SectionResult
  property_count: 25
  slug: 3gppscout-com-section-result
- name: SectionWindow
  property_count: 26
  slug: 3gppscout-com-section-window
- name: TdocSearchRequest
  property_count: 7
  slug: 3gppscout-com-tdoc-search-request
- name: TdocsBatchRequest
  property_count: 4
  slug: 3gppscout-com-tdocs-batch-request
- name: TextSearchRequest
  property_count: 15
  slug: 3gppscout-com-text-search-request
jsonld:
- class_count: 50
  name: 3Gppscout Com Context
  property_count: 219
  slug: 3gppscout-com-context
layout: provider
modified: '2026-10-31'
name: 3GPP Scout
nav: Providers
network: true
overview: '3GPP Scout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Analysis API, Documents API, Follow API, and 10 more. Tagged areas include 3GPP, Standards, Search, and Artificial Intelligence.


  The 3GPP Scout catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  3GPP Scout''s developer surface includes authentication, support, documentation, API reference, and 23 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: 3GPP Scout API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: 3gppscout-com-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 39.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.12
  coverage:
    artifact_dirs: 26
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 61.6
    developer_ergonomics: 43.5
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/3gppscout-com/3gppscout-com-2026-12-08T090540.png
security:
- kind: authentication
  name: 3GPP Scout Authentication
  slug: 3gppscout-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: 3GPP Scout Domain Security
  slug: 3gppscout-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: basic
  slug: 3gppscout-com-basic
  url: https://artifacts.apis.io/3gppscout-com/skills/3gppscout-com-basic.md
slug: 3gppscout-com
tags:
- 3GPP
- Standards
- Search
- Artificial Intelligence
website: https://3gppscout.com/
---
