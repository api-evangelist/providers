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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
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
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: City Scope Data API Agentic Access
  operation_count: 5
  slug: city-scope-co-uk-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.city-scope.co.uk
  baseurl_source: declared
  description: The data-api API from City Scope Data API, for data-api.
  name: City Scope Data API Data API
  slug: city-scope-co-uk-data-api-api
artifact_total: 11
asyncapis:
- description: ''
  name: City Scope Co Uk Webhooks
  slug: city-scope-co-uk-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/city-scope-co-uk/agentic-access/city-scope-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/city-scope-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/city-scope-co-uk/rules/city-scope-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/city-scope-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/city-scope-co-uk/json-ld/city-scope-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/city-scope-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/city-scope-co-uk/vocabulary/city-scope-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/city-scope-co-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/city-scope-co-uk/asyncapi/city-scope-co-uk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/city-scope-co-uk-webhooks.yml
- group: design
  href: https://artifacts.apis.io/city-scope-co-uk/data-model/city-scope-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/city-scope-co-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/city-scope-co-uk/errors/city-scope-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/city-scope-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/city-scope-co-uk/conformance/city-scope-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/city-scope-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/city-scope-co-uk/llms/city-scope-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/city-scope-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/city-scope-co-uk/well-known/city-scope-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/city-scope-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/city-scope-co-uk/hosts/city-scope-co-uk-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/city-scope-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/city-scope-co-uk/vendors/city-scope-co-uk-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/city-scope-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.city-scope.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.city-scope.co.uk/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.city-scope.co.uk/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.city-scope.co.uk/data-centre-tracker/developer/apatura
- group: company
  title: ''
  type: Blog
  url: https://www.city-scope.co.uk/blog
- group: auth
  href: https://artifacts.apis.io/city-scope-co-uk/authentication/city-scope-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/city-scope-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/city-scope-co-uk/security/city-scope-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/city-scope-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.city-scope.co.uk/data
- group: docs
  title: ''
  type: Documentation
  url: https://www.city-scope.co.uk/data/docs
created: '2026-12-23'
description: City Scope provides a unified API delivering UK planning applications and decisions from every Scottish council, all of London and numerous English councils in a clean, searchable JSON format. Users can query by address, postcode, reference, date, status, or location, accessing detailed records including application details, outcomes, documents, and council information. The service offers tiered pricing plans for developers, proptech products, and public sector users, with a free tier for limited access and paid plans for higher volume and commercial use.
image: https://www.city-scope.co.uk/city-scope-social-v4.jpg
json_schemas:
- name: ApplicationDetail
  property_count: 33
  slug: city-scope-co-uk-application-detail
- name: Application
  property_count: 28
  slug: city-scope-co-uk-application
- name: Council
  property_count: 5
  slug: city-scope-co-uk-council
- name: ExportFile
  property_count: 8
  slug: city-scope-co-uk-export-file
jsonld:
- class_count: 4
  name: City Scope Co Uk Context
  property_count: 40
  slug: city-scope-co-uk-context
layout: provider
modified: '2026-12-23'
name: City Scope Data API
nav: Providers
network: true
overview: 'City Scope Data API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Data API. Tagged areas include Planning Data, Property, PropTech, and Government Data.


  The City Scope Data API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  City Scope Data API''s developer surface includes engineering blog, authentication, documentation, and 18 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: City Scope Data API API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 1
  slug: city-scope-co-uk-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    base: 39.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.06
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 32.6
    discoverability: 76.8
    operational_transparency: 7.1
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
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: City Scope Data API Authentication
  slug: city-scope-co-uk-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: City Scope Data API Domain Security
  slug: city-scope-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: city-scope-co-uk
tags:
- Planning Data
- Property
- PropTech
- Government Data
website: https://www.city-scope.co.uk/data
---
