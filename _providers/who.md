---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    operation_distinctiveness: false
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
  score: 19.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: World Health Organization (WHO) Agentic Access
  operation_count: 25
  slug: who-agentic-access
  summary_line: 25 operations · 4 acting
api_count: 1
apis:
- baseURL: https://ghoapi.azureedge.net/api
  baseurl_source: declared
  description: The Foundation API from World Health Organization (WHO) — 4 operation(s) for foundation.
  name: World Health Organization (WHO) Foundation API
  slug: who-foundation-api
- baseURL: https://ghoapi.azureedge.net/api
  baseurl_source: declared
  description: The ICD10 API from World Health Organization (WHO) — 4 operation(s) for icd10.
  name: World Health Organization (WHO) ICD10 API
  slug: who-icd10-api
- baseURL: https://ghoapi.azureedge.net/api
  baseurl_source: declared
  description: The Linearization (classification endpoints) API from World Health Organization (WHO) — 13 operation(s) for linearization (classification endpoints).
  name: World Health Organization (WHO) Linearization (classification endpoints) API
  slug: who-linearization-classification-endpoints-api
artifact_total: 40
collections:
- collection_type: open
  name: ICD Foundation API
  slug: open-who-foundation-api
- collection_type: open
  name: ICD Foundation ICD10 API
  slug: open-who-icd10-api
- collection_type: open
  name: ICD Foundation Linearization (classification endpoints) API
  slug: open-who-linearization-classification-endpoints-api
common:
- group: agent
  href: https://artifacts.apis.io/who/agentic-access/who-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/who-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/who/security/who-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/who-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/who/authentication/who-authentication.yml
  title: ''
  type: Authentication
  url: authentication/who-authentication.yml
- group: auth
  href: https://artifacts.apis.io/who/scopes/who-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/who-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.who.int
- group: docs
  title: ''
  type: Documentation
  url: https://www.who.int/data/gho/info/gho-odata-api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/WorldHealthOrganization
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/world-health-organization-who-/
- group: company
  title: ''
  type: Blog
  url: https://www.who.int/news-room
- group: commercial
  title: ''
  type: Pricing
  url: https://icd.who.int/docs/icd-api/license/
- group: other
  title: ''
  type: X
  url: https://x.com/WHO
- group: commercial
  href: https://artifacts.apis.io/who/plans/who-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/who-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/who/rate-limits/who-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/who-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/who/finops/who-finops.yml
  title: ''
  type: FinOps
  url: finops/who-finops.yml
created: '2026-06-13'
description: The World Health Organization (WHO) is the United Nations specialized agency for international public health. WHO provides free public REST APIs giving programmatic access to global health statistics, disease surveillance data, immunization coverage, health indicators by country, and the International Classification of Diseases (ICD). The GHO OData API exposes hundreds of health indicators across all WHO member states with no authentication required, while the ICD API provides structured access to ICD-11 and ICD-10 clinical classifications via OAuth 2 credentials obtained through free registration.
finops:
- has_sources: false
  method: generated
  name: World Health Organization (WHO) Finops
  primary_unit: ''
  service_category: ''
  slug: who-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/who.png
json_schemas:
- name: AutoCodingSearchResult
  property_count: 9
  slug: autocodingsearchresult
- name: CodeInfo
  property_count: 69
  slug: codeinfo
- name: DeathCertificateCheckResult
  property_count: 3
  slug: deathcertificatecheckresult
- name: EntityTypeEnum
  property_count: 0
  slug: entitytypeenum
- name: FoundationEntity
  property_count: 14
  slug: foundationentity
- name: GuessTypeEnum
  property_count: 0
  slug: guesstypeenum
- name: GuessWord
  property_count: 2
  slug: guessword
- name: ICD10Entity
  property_count: 15
  slug: icd10entity
- name: ISearchResult
  property_count: 8
  slug: isearchresult
- name: ISimpleEntity
  property_count: 20
  slug: isimpleentity
- name: ISimplePropertyValue
  property_count: 6
  slug: isimplepropertyvalue
- name: LanguageSpecificText
  property_count: 2
  slug: languagespecifictext
- name: LinearizationEntity
  property_count: 25
  slug: linearizationentity
- name: MatchLevelEnum
  property_count: 0
  slug: matchlevelenum
- name: MultiVersion
  property_count: 3
  slug: multiversion
- name: PostcoordinationAvailabilityEnum
  property_count: 0
  slug: postcoordinationavailabilityenum
- name: PostcoordinationScaleInfo
  property_count: 4
  slug: postcoordinationscaleinfo
- name: PostcoordinationSet
  property_count: 9
  slug: postcoordinationset
- name: PostcoordinationValue
  property_count: 2
  slug: postcoordinationvalue
- name: PropertyValueTypeEnum
  property_count: 0
  slug: propertyvaluetypeenum
- name: Term
  property_count: 4
  slug: term
- name: TopLevel
  property_count: 8
  slug: toplevel
- name: TopLevelFoundation
  property_count: 11
  slug: toplevelfoundation
- name: TopLevelLinearization
  property_count: 10
  slug: toplevellinearization
- name: UnderlyingCauseOfDeath
  property_count: 9
  slug: underlyingcauseofdeath
jsonld:
- class_count: 17
  name: Who Context
  property_count: 5
  slug: who-context
layout: provider
modified: '2026-06-13'
name: World Health Organization (WHO)
nav: Providers
network: true
overview: 'World Health Organization (WHO) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Foundation API, ICD10 API, and Linearization (classification endpoints) API. Tagged areas include Health, Global Health, Disease Surveillance, Immunization, and Health Statistics.


  The World Health Organization (WHO) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  World Health Organization (WHO)''s developer surface includes authentication, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: World Health Organization (WHO) Plans Pricing
  plan_count: 2
  slug: who-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: World Health Organization (WHO) Rate Limits
  slug: who-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: World Health Organization (WHO) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: who-jsonschema-spectral-rules
scopes:
- name: World Health Organization (WHO) Scopes
  scope_count: 1
  slug: who-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 12.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.34
  coverage:
    artifact_dirs: 17
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 50.6
    developer_ergonomics: 17.4
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 27.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/who/who-2026-06-20T201446.png
security:
- kind: authentication
  name: World Health Organization (WHO) Authentication
  slug: who-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: World Health Organization (WHO) Domain Security
  slug: who-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: who
tags:
- Health
- Global Health
- Disease Surveillance
- Immunization
- Health Statistics
- ICD
- WHO
- United Nations
- Open Data
website: https://www.who.int
---
