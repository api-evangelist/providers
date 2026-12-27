---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Noun Project Agentic Access
  operation_count: 11
  slug: noun-project-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 5
apis:
- baseURL: https://api.thenounproject.com
  baseurl_source: declared
  description: Suggest search terms based on a query prefix.
  name: Noun Project Autocomplete API
  slug: noun-project-autocomplete-api
- baseURL: https://api.thenounproject.com
  baseurl_source: declared
  description: Manage per-client blocklists for icon IDs, collection IDs, and terms.
  name: Noun Project Blocklist API
  slug: noun-project-blocklist-api
- baseURL: https://api.thenounproject.com
  baseurl_source: declared
  description: Search and retrieve curated icon collections (icon sets).
  name: Noun Project Collection API
  slug: noun-project-collection-api
- baseURL: https://api.thenounproject.com
  baseurl_source: declared
  description: Search, filter, retrieve, and download icons from the Noun Project library.
  name: Noun Project Icon API
  slug: noun-project-icon-api
- baseURL: https://api.thenounproject.com
  baseurl_source: declared
  description: Inspect current API key usage against documented quotas.
  name: Noun Project Usage API
  slug: noun-project-usage-api
artifact_total: 68
collections:
- collection_type: open
  name: Noun Project API V2 Autocomplete API
  slug: open-noun-project-autocomplete-api
- collection_type: open
  name: Noun Project API V2 Autocomplete Blocklist API
  slug: open-noun-project-blocklist-api
- collection_type: open
  name: Noun Project API V2 Autocomplete Collection API
  slug: open-noun-project-collection-api
- collection_type: open
  name: Noun Project API V2 Autocomplete Icon API
  slug: open-noun-project-icon-api
- collection_type: open
  name: Noun Project API V2 Autocomplete Usage API
  slug: open-noun-project-usage-api
- collection_type: open
  name: Noun Project API V2
  slug: open-noun-project
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/noun-project/overview
- group: agent
  href: https://artifacts.apis.io/noun-project/agentic-access/noun-project-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/noun-project-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/noun-project/security/noun-project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noun-project-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/noun-project/authentication/noun-project-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noun-project-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://thenounproject.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://thenounproject.com/api/
- group: start
  title: ''
  type: Signup
  url: https://thenounproject.com/developers/apps/
- group: operate
  title: ''
  type: Support
  url: https://thenounproject.zendesk.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.thenounproject.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TheNounProject
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thenounproject.com/legal/api-terms-of-use/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/noun-project/plans/noun-project-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noun-project-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/noun-project/rate-limits/noun-project-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/noun-project-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/noun-project/finops/noun-project-finops.yml
  title: ''
  type: FinOps
  url: finops/noun-project-finops.yml
- group: design
  href: https://artifacts.apis.io/noun-project/vocabulary/noun-project-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/noun-project-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/noun-project/rules/noun-project-rules.yml
  title: ''
  type: SpectralRules
  url: rules/noun-project-rules.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.thenounproject.com/feed/
created: '2026-05-28'
description: The Noun Project is a visual language platform providing access to nearly 10 million royalty-free PNG and SVG icons through an OAuth 1.0a-secured REST API. The v2 API supports icon search with style and line-weight filtering, similar-icon lookup, collection browsing, custom recoloring, autocomplete, per-client blocklists, and usage telemetry. Built on AWS, it serves more than 300 million requests per month at 99.99% uptime.
examples:
- key_count: 2
  name: Noun Project Autocomplete Response Example
  slug: noun-project-autocomplete-response-example
- key_count: 4
  name: Noun Project Blocklist Example
  slug: noun-project-blocklist-example
- key_count: 2
  name: Noun Project Blocklist Id Request Example
  slug: noun-project-blocklist-id-request-example
- key_count: 2
  name: Noun Project Blocklist Response Example
  slug: noun-project-blocklist-response-example
- key_count: 2
  name: Noun Project Blocklist Term Request Example
  slug: noun-project-blocklist-term-request-example
- key_count: 13
  name: Noun Project Collection Example
  slug: noun-project-collection-example
- key_count: 2
  name: Noun Project Collection Response Example
  slug: noun-project-collection-response-example
- key_count: 5
  name: Noun Project Collection Search Response Example
  slug: noun-project-collection-search-response-example
- key_count: 7
  name: Noun Project Icon Creator Example
  slug: noun-project-icon-creator-example
- key_count: 25
  name: Noun Project Icon Example
  slug: noun-project-icon-example
- key_count: 2
  name: Noun Project Icon Response Example
  slug: noun-project-icon-response-example
- key_count: 5
  name: Noun Project Icon Search Response Example
  slug: noun-project-icon-search-response-example
- key_count: 2
  name: Noun Project Tag Example
  slug: noun-project-tag-example
- key_count: 3
  name: Noun Project Usage Example
  slug: noun-project-usage-example
- key_count: 2
  name: Noun Project Usage Response Example
  slug: noun-project-usage-response-example
- key_count: 6
  name: Noun Project Usage Window Example
  slug: noun-project-usage-window-example
finops:
- has_sources: true
  method: generated
  name: Noun Project Finops
  primary_unit: ''
  service_category: Design Assets
  slug: noun-project-finops
  template: false
image: https://thenounproject.com/icon.png
json_schemas:
- name: AutocompleteResponse
  property_count: 2
  slug: noun-project-autocomplete-response
- name: BlocklistIdRequest
  property_count: 2
  slug: noun-project-blocklist-id-request
- name: BlocklistResponse
  property_count: 2
  slug: noun-project-blocklist-response
- name: Blocklist
  property_count: 4
  slug: noun-project-blocklist
- name: BlocklistTermRequest
  property_count: 2
  slug: noun-project-blocklist-term-request
- name: CollectionResponse
  property_count: 2
  slug: noun-project-collection-response
- name: Collection
  property_count: 13
  slug: noun-project-collection
- name: CollectionSearchResponse
  property_count: 5
  slug: noun-project-collection-search-response
- name: IconCreator
  property_count: 7
  slug: noun-project-icon-creator
- name: IconResponse
  property_count: 2
  slug: noun-project-icon-response
- name: Icon
  property_count: 25
  slug: noun-project-icon
- name: IconSearchResponse
  property_count: 5
  slug: noun-project-icon-search-response
- name: Tag
  property_count: 2
  slug: noun-project-tag
- name: UsageResponse
  property_count: 2
  slug: noun-project-usage-response
- name: Usage
  property_count: 3
  slug: noun-project-usage
- name: UsageWindow
  property_count: 6
  slug: noun-project-usage-window
json_structures:
- name: Noun Project Autocomplete Response Structure
  property_count: 2
  slug: noun-project-autocomplete-response-structure
- name: Noun Project Blocklist Id Request Structure
  property_count: 2
  slug: noun-project-blocklist-id-request-structure
- name: Noun Project Blocklist Response Structure
  property_count: 2
  slug: noun-project-blocklist-response-structure
- name: Noun Project Blocklist Structure
  property_count: 4
  slug: noun-project-blocklist-structure
- name: Noun Project Blocklist Term Request Structure
  property_count: 2
  slug: noun-project-blocklist-term-request-structure
- name: Noun Project Collection Response Structure
  property_count: 2
  slug: noun-project-collection-response-structure
- name: Noun Project Collection Search Response Structure
  property_count: 5
  slug: noun-project-collection-search-response-structure
- name: Noun Project Collection Structure
  property_count: 13
  slug: noun-project-collection-structure
- name: Noun Project Icon Creator Structure
  property_count: 7
  slug: noun-project-icon-creator-structure
- name: Noun Project Icon Response Structure
  property_count: 2
  slug: noun-project-icon-response-structure
- name: Noun Project Icon Search Response Structure
  property_count: 5
  slug: noun-project-icon-search-response-structure
- name: Noun Project Icon Structure
  property_count: 25
  slug: noun-project-icon-structure
- name: Noun Project Tag Structure
  property_count: 2
  slug: noun-project-tag-structure
- name: Noun Project Usage Response Structure
  property_count: 2
  slug: noun-project-usage-response-structure
- name: Noun Project Usage Structure
  property_count: 3
  slug: noun-project-usage-structure
- name: Noun Project Usage Window Structure
  property_count: 6
  slug: noun-project-usage-window-structure
jsonld:
- class_count: 16
  name: Noun Project Context
  property_count: 61
  slug: noun-project-context
layout: provider
modified: '2026-05-28'
name: Noun Project
nav: Providers
network: true
overview: 'Noun Project is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Autocomplete API, Blocklist API, Collection API, and 2 more. Tagged areas include Icons, SVG, Visual Language, Design Assets, and Public APIs.


  The Noun Project catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Noun Project''s developer surface includes authentication, pricing, signup flow, support, engineering blog, and 13 more developer resources.'
plans:
- name: Noun Project Plans Pricing
  plan_count: 3
  slug: noun-project-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 12
  name: Noun Project Rate Limits
  slug: noun-project-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Noun Project — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: noun-project-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Noun Project API Rules
  rule_count: 49
  severity_counts:
    error: 18
    hint: 0
    info: 7
    warn: 24
  slug: noun-project-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 30.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.63
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 26.3
    developer_ergonomics: 40.7
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/noun-project/noun-project-2026-06-20T190429.png
security:
- kind: authentication
  name: Noun Project Authentication
  slug: noun-project-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Noun Project Domain Security
  slug: noun-project-domain-security
  summary_line: TLSv1.3 · DMARC
slug: noun-project
tags:
- Icons
- SVG
- Visual Language
- Design Assets
- Public APIs
- Design
website: https://thenounproject.com/
---
