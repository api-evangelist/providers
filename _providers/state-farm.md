---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: State Farm Agentic Access
  operation_count: 5
  slug: state-farm-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: The State Farm Auto Insurance API supports partner integrations for automobile insurance quoting, policy management, and claims inquiry. This API enables auto dealers, telematics platforms, and financ
  name: Auto Insurance API
  slug: auto-insurance-api
- description: The State Farm B2B Insurance Inquiry API is designed for lenders, mortgage servicers, and financial institutions that need to verify homeowner and auto insurance policy status for collateral protectio
  name: B2B Insurance Inquiry API
  slug: b2b-insurance-inquiry-api
- baseURL: https://api.statefarm.com/v1
  baseurl_source: declared
  description: Coverage options and details
  name: State Farm Coverage API
  slug: state-farm-coverage-api
- baseURL: https://api.statefarm.com/v1
  baseurl_source: declared
  description: Renters insurance policy operations
  name: State Farm Policies API
  slug: state-farm-policies-api
- baseURL: https://api.statefarm.com/v1
  baseurl_source: declared
  description: Renters insurance quote operations
  name: State Farm Quotes API
  slug: state-farm-quotes-api
- description: The State Farm Homeowners Insurance API enables mortgage lenders, real estate platforms, and partner networks to offer homeowners insurance quoting and policy integration. Supports closing day insuran
  name: Homeowners Insurance API
  slug: homeowners-insurance-api
- description: The State Farm B2B Lender Services API provides mortgage lenders and auto lenders with programmatic access to verify insurance coverage for collateral assets financed by their borrowers. Lenders can c
  name: B2B Lender Services API
  slug: b2b-lender-services-api
artifact_total: 31
collections:
- collection_type: open
  name: State Farm Renters Insurance Coverage API
  slug: open-state-farm-coverage-api
- collection_type: open
  name: State Farm Renters Insurance Coverage Policies API
  slug: open-state-farm-policies-api
- collection_type: open
  name: State Farm Renters Insurance Coverage Quotes API
  slug: open-state-farm-quotes-api
- collection_type: open
  name: State Farm Renters Insurance API
  slug: open-state-farm-renters-insurance
common:
- group: design
  href: https://artifacts.apis.io/state-farm/rules/state-farm-rules.yml
  title: ''
  type: Spectral
  url: rules/state-farm-rules.yml
- group: design
  href: https://artifacts.apis.io/state-farm/rules/state-farm-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/state-farm-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/state-farm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/state-farm/data-model/state-farm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/state-farm-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.statefarm.com/customer-care/privacy-security/security/vulnerability-disclosure-policy
- group: design
  href: https://artifacts.apis.io/state-farm/errors/state-farm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/state-farm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/state-farm/conformance/state-farm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/state-farm-conformance.yml
- group: auth
  href: https://artifacts.apis.io/state-farm/well-known/state-farm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/state-farm-security.txt
- group: agent
  href: https://artifacts.apis.io/state-farm/well-known/state-farm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/state-farm-well-known.yml
- group: other
  href: https://artifacts.apis.io/state-farm/hosts/state-farm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/state-farm-hosts.yml
- group: build
  href: https://artifacts.apis.io/state-farm/integrations/state-farm-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/state-farm-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/state-farm/vendors/state-farm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/state-farm-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.statefarm.com/help-center/account-management
- group: commercial
  href: https://artifacts.apis.io/state-farm/plans/state-farm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/state-farm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/state-farm/rate-limits/state-farm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/state-farm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/state-farm/finops/state-farm-finops.yml
  title: ''
  type: FinOps
  url: finops/state-farm-finops.yml
- group: other
  href: https://artifacts.apis.io/state-farm/capabilities/state-farm-capability-edges.yml
  title: State Farm Business Capability Map
  type: CapabilityMap
  url: capabilities/state-farm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/state-farm/agentic-access/state-farm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/state-farm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/state-farm/security/state-farm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/state-farm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/state-farm/security/state-farm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/state-farm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/state-farm/authentication/state-farm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/state-farm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/state-farm/scopes/state-farm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/state-farm-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.statefarm.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.statefarm.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.statefarm.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/StateFarmIns
- group: company
  title: ''
  type: Engineering Blog
  url: https://engineering.statefarm.com/blog
- group: start
  title: ''
  type: B2B Portal
  url: https://b2b.statefarm.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/state-farm
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/StateFarm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.statefarm.com/customer-care/privacy-security/privacy/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.statefarm.com/customer-care/legal-disclaimer
- group: operate
  title: ''
  type: FAQ
  url: https://developer.statefarm.com/faq
- group: docs
  href: https://artifacts.apis.io/state-farm/openapi/_original/state-farm-renters-insurance-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/state-farm-renters-insurance-openapi.yml
- group: docs
  href: https://artifacts.apis.io/state-farm/json-schema/state-farm-renters-policy-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/state-farm-renters-policy-schema.json
- group: design
  href: https://artifacts.apis.io/state-farm/json-structure/state-farm-renters-policy-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/state-farm-renters-policy-structure.json
- group: design
  href: https://artifacts.apis.io/state-farm/json-ld/state-farm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/state-farm-context.jsonld
- group: design
  href: https://artifacts.apis.io/state-farm/vocabulary/state-farm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/state-farm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/state-farm/rules/state-farm-rules.yml
  title: ''
  type: SpectralRules
  url: rules/state-farm-rules.yml
description: State Farm is the largest property and casualty insurance provider in the United States, headquartered in Bloomington, Illinois. Founded in 1922, the company offers a comprehensive range of insurance products including auto, home, renters, life, health, business, and farm/ranch insurance, as well as banking and financial services. State Farm operates through a network of approximately 19,000 agents across the US and Canada. The company has invested heavily in its digital transformation, operating a Partner Gateway developer portal at developer.statefarm.com that exposes APIs enabling partners, agents, and third-party platforms to integrate with State Farm's insurance products and services. State Farm is a mutual company owned by its policyholders, consistently ranked among the Fortune 50.
examples:
- key_count: 2
  name: State Farm Create Renters Quote Example
  slug: state-farm-create-renters-quote-example
finops:
- has_sources: true
  method: generated
  name: State Farm Finops
  primary_unit: ''
  service_category: Insurance / Financial Services
  slug: state-farm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/state-farm.png
json_schemas:
- name: CoverageOptionsResponse
  property_count: 4
  slug: state-farm-coverage-options-response
- name: PolicyBindRequest
  property_count: 5
  slug: state-farm-policy-bind-request
- name: PolicyResponse
  property_count: 9
  slug: state-farm-policy-response
- name: QuoteRequest
  property_count: 4
  slug: state-farm-quote-request
- name: QuoteResponse
  property_count: 8
  slug: state-farm-quote-response
- name: Renters Insurance Policy
  property_count: 9
  slug: state-farm-renters-policy
json_structures:
- name: State Farm Renters Policy Structure
  property_count: 0
  slug: state-farm-renters-policy-structure
jsonld:
- class_count: 18
  name: State Farm Context
  property_count: 11
  slug: state-farm-context
layout: provider
modified: '2026-09-16'
name: State Farm
nav: Providers
network: true
overview: 'State Farm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Coverage API, Policies API, Quotes API, and 4 more. Tagged areas include Insurance, Mortgage, Auto Insurance, Vehicles, and Embedded Insurance.


  The State Farm catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  State Farm''s developer surface includes support, authentication, API reference, GitHub presence, FAQ, and 34 more developer resources.'
plans:
- name: State Farm Plans Pricing
  plan_count: 1
  slug: state-farm-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: State Farm Rate Limits
  slug: state-farm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: State Farm — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: state-farm-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: State Farm API Rules
  rule_count: 15
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 5
  slug: state-farm-rules
scopes:
- name: State Farm Scopes
  scope_count: 3
  slug: state-farm-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 16.6
      score: 37.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.12
  coverage:
    artifact_dirs: 36
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 72.6
    developer_ergonomics: 39.0
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 37.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/state-farm/state-farm-2026-06-20T194520.png
security:
- kind: authentication
  name: State Farm Authentication
  slug: state-farm-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: State Farm Domain Security
  slug: state-farm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: State Farm Vulnerability Disclosure
  slug: state-farm-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 1
skills:
- name: state-farm-create-renters-quote
  slug: state-farm-create-renters-quote
  url: https://artifacts.apis.io/state-farm/skills/state-farm-create-renters-quote.md
slug: state-farm
tags:
- Insurance
- Mortgage
- Auto Insurance
- Vehicles
- Embedded Insurance
- B2B
- Property and Casualty
website: https://www.statefarm.com
---
