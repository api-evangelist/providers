---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SaaSHub Agentic Access
  operation_count: 2
  slug: saashub-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://www.saashub.com/api
  baseurl_source: declared
  description: Software alternatives discovery
  name: SaaSHub Alternatives API
  slug: saashub-alternatives-api
- baseURL: https://www.saashub.com/api
  baseurl_source: declared
  description: Software product lookup
  name: SaaSHub Products API
  slug: saashub-products-api
artifact_total: 19
collections:
- collection_type: open
  name: SaaSHub Alternatives API
  slug: open-saashub-alternatives-api
- collection_type: open
  name: SaaSHub Alternatives Products API
  slug: open-saashub-products-api
- collection_type: open
  name: SaaSHub API
  slug: open-saashub
common:
- group: design
  href: https://artifacts.apis.io/saashub/rules/saashub-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/saashub-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/saashub/rules/saashub-rules.yml
  title: ''
  type: Spectral
  url: rules/saashub-rules.yml
- group: design
  href: https://artifacts.apis.io/saashub/rules/saashub-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/saashub-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/saashub/json-ld/saashub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saashub-context.jsonld
- group: design
  href: https://artifacts.apis.io/saashub/vocabulary/saashub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saashub-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/saashub/data-model/saashub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saashub-data-model.yml
- group: design
  href: https://artifacts.apis.io/saashub/errors/saashub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saashub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saashub/conformance/saashub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saashub-conformance.yml
- group: other
  href: https://artifacts.apis.io/saashub/hosts/saashub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saashub-hosts.yml
- group: other
  href: https://artifacts.apis.io/saashub/vendors/saashub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saashub-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/saashub/plans/saashub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saashub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/saashub/rate-limits/saashub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saashub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/saashub/finops/saashub-finops.yml
  title: ''
  type: FinOps
  url: finops/saashub-finops.yml
- group: agent
  href: https://artifacts.apis.io/saashub/agentic-access/saashub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saashub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/saashub/security/saashub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saashub-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saashub-it
- group: company
  title: SaaSHub Website
  type: Website
  url: https://www.saashub.com/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://www.saashub.com/site/api
- group: auth
  title: API Key
  type: Authentication
  url: https://www.saashub.com/profile/api_key
- group: operate
  title: FAQ
  type: FAQ
  url: https://www.saashub.com/faq
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.saashub.com/site/privacy
- group: company
  title: Newsletter
  type: Newsletter
  url: https://www.saashub.com/newsletter
- group: start
  title: Sign Up
  type: Signup
  url: https://www.saashub.com/users/sign_up
- group: start
  title: Login
  type: Login
  url: https://www.saashub.com/users/sign_in
- group: other
  title: SaaSHub on X
  type: X
  url: https://twitter.com/saashubcom
created: '2026-03-24'
description: SaaSHub is an independent software discovery platform that helps users find, compare, and discover software alternatives across SaaS, web, and cloud-based applications. The platform maintains a comprehensive catalog of software products with user reviews, pricing information, feature comparisons, and curated lists of alternatives. SaaSHub serves as a permanent directory where software vendors can list their products and users can discover alternatives to tools they already use.
examples:
- key_count: 2
  name: SaaSHub Get Product Alternatives Example
  slug: saashub-get-product-alternatives-example
finops:
- has_sources: false
  method: generated
  name: SaaSHub Finops
  primary_unit: request
  service_category: API
  slug: saashub-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/saashub.png
json_schemas:
- name: AlternativesResponse
  property_count: 2
  slug: saashub-alternatives-response
- name: ProductResponse
  property_count: 1
  slug: saashub-product-response
- name: SaaSHub Product
  property_count: 3
  slug: saashub-product
json_structures:
- name: SaaSHub Product Structure
  property_count: 0
  slug: saashub-product-structure
jsonld:
- class_count: 7
  name: Saashub Context
  property_count: 7
  slug: saashub-context
layout: provider
modified: '2026-05-19'
name: SaaSHub
nav: Providers
network: true
overview: 'SaaSHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Alternatives API and Products API. Tagged areas include Alternatives, Software-as-a-Service, Software Discovery, and Software Catalog.


  The SaaSHub catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  SaaSHub''s developer surface includes documentation, authentication, FAQ, signup flow, and 21 more developer resources.'
plans:
- name: SaaSHub Plans Pricing
  plan_count: 3
  slug: saashub-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: SaaSHub Rate Limits
  slug: saashub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SaaSHub — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: saashub-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: SaaSHub API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: saashub-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: SaaSHub API Rules
  rule_count: 12
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 9
  slug: saashub-spectral-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 36.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.24
  coverage:
    artifact_dirs: 28
    catalog_earned: 60.4
    catalog_earned_first_party: 0.0
    catalog_gap: 54.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 62.6
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/saashub/saashub-2026-10-11T192610.png
security:
- kind: domain-security
  name: SaaSHub Domain Security
  slug: saashub-domain-security
  summary_line: TLSv1.3 · DMARC
slug: saashub
tags:
- Alternatives
- Software-as-a-Service
- Software Discovery
- Software Catalog
website: https://www.saashub.com/
---
