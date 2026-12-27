---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
    auth_clarity: bearer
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Vatstack Agentic Access
  operation_count: 23
  slug: vatstack-agentic-access
  summary_line: 23 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.vatstack.com/v1
  baseurl_source: declared
  description: The Batches API from Vatstack — 2 operation(s) for batches.
  name: Vatstack Batches API
  slug: vatstack-batches-api
- baseURL: https://api.vatstack.com/v1
  baseurl_source: declared
  description: The Evidences API from Vatstack — 2 operation(s) for evidences.
  name: Vatstack Evidences API
  slug: vatstack-evidences-api
- baseURL: https://api.vatstack.com/v1
  baseurl_source: declared
  description: The Hits API from Vatstack — 1 operation(s) for hits.
  name: Vatstack Hits API
  slug: vatstack-hits-api
- baseURL: https://api.vatstack.com/v1
  baseurl_source: declared
  description: The Quotes API from Vatstack — 2 operation(s) for quotes.
  name: Vatstack Quotes API
  slug: vatstack-quotes-api
- baseURL: https://api.vatstack.com/v1
  baseurl_source: declared
  description: The Rates API from Vatstack — 2 operation(s) for rates.
  name: Vatstack Rates API
  slug: vatstack-rates-api
- baseURL: https://api.vatstack.com/v1
  baseurl_source: declared
  description: The Supplies API from Vatstack — 2 operation(s) for supplies.
  name: Vatstack Supplies API
  slug: vatstack-supplies-api
- baseURL: https://api.vatstack.com/v1
  baseurl_source: declared
  description: The Validations API from Vatstack — 2 operation(s) for validations.
  name: Vatstack Validations API
  slug: vatstack-validations-api
artifact_total: 39
collections:
- collection_type: open
  name: Vatstack API Specification Batches API
  slug: open-vatstack-batches-api
- collection_type: open
  name: Vatstack API Specification Batches Evidences API
  slug: open-vatstack-evidences-api
- collection_type: open
  name: Vatstack API Specification Batches Hits API
  slug: open-vatstack-hits-api
- collection_type: open
  name: Vatstack API Specification Batches Quotes API
  slug: open-vatstack-quotes-api
- collection_type: open
  name: Vatstack API Specification Batches Rates API
  slug: open-vatstack-rates-api
- collection_type: open
  name: Vatstack API Specification Batches Supplies API
  slug: open-vatstack-supplies-api
- collection_type: open
  name: Vatstack API Specification Batches Validations API
  slug: open-vatstack-validations-api
common:
- group: other
  href: https://artifacts.apis.io/vatstack/capabilities/vatstack-capability-edges.yml
  title: Vatstack Business Capability Map
  type: CapabilityMap
  url: capabilities/vatstack-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vatstack/agentic-access/vatstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vatstack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vatstack/security/vatstack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vatstack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vatstack/security/vatstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vatstack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vatstack/authentication/vatstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vatstack-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://vatstack.com
- group: docs
  title: ''
  type: Documentation
  url: https://vatstack.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/vatstack
- group: company
  title: ''
  type: Blog
  url: https://vatstack.com/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://vatstack.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vatstack.com
- group: other
  title: ''
  type: X
  url: https://x.com/vatstack
- group: commercial
  href: https://artifacts.apis.io/vatstack/plans/vatstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vatstack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vatstack/rate-limits/vatstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vatstack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vatstack/finops/vatstack-finops.yml
  title: ''
  type: FinOps
  url: finops/vatstack-finops.yml
created: '2026-06-13'
description: VAT number validation and EU tax rates REST API for validating European business VAT IDs via VIES and accessing current VAT rates for all EU member states. Vatstack provides automated VAT compliance for digital businesses including real-time VAT number validation, EU GST rate synchronization, price quotation engine, and automated VAT reporting for EC Sales List and VAT OSS requirements.
examples:
- key_count: 3
  name: Batch Example
  slug: batch-example
- key_count: 3
  name: Error Example
  slug: error-example
- key_count: 3
  name: Evidence Example
  slug: evidence-example
- key_count: 3
  name: Hit Example
  slug: hit-example
- key_count: 3
  name: Quote Example
  slug: quote-example
- key_count: 3
  name: Rate Example
  slug: rate-example
- key_count: 3
  name: Supply Example
  slug: supply-example
- key_count: 3
  name: Validation Example
  slug: validation-example
finops:
- has_sources: false
  method: generated
  name: Vatstack Finops
  primary_unit: ''
  service_category: ''
  slug: vatstack-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vatstack.png
json_schemas:
- name: Batch
  property_count: 9
  slug: batch
- name: Error
  property_count: 2
  slug: error
- name: Evidence
  property_count: 7
  slug: evidence
- name: Hit
  property_count: 2
  slug: hit
- name: Quote
  property_count: 13
  slug: quote
- name: Rate
  property_count: 11
  slug: rate
- name: Supply
  property_count: 17
  slug: supply
- name: Validation
  property_count: 16
  slug: validation
jsonld:
- class_count: 9
  name: Vatstack Context
  property_count: 21
  slug: vatstack-context
layout: provider
modified: '2026-06-13'
name: Vatstack
nav: Providers
network: true
overview: 'Vatstack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Batches API, Evidences API, Hits API, and 4 more. Tagged areas include VAT, Tax, Validation, EU, and Europe.


  The Vatstack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vatstack''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Vatstack Plans Pricing
  plan_count: 3
  slug: vatstack-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 8
  name: Vatstack Rate Limits
  slug: vatstack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vatstack — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vatstack-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.28
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 59.9
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vatstack/vatstack-2026-06-20T200843.png
security:
- kind: authentication
  name: Vatstack Authentication
  slug: vatstack-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Vatstack Domain Security
  slug: vatstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vatstack Vulnerability Disclosure
  slug: vatstack-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vatstack
tags:
- VAT
- Tax
- Validation
- EU
- Europe
- Compliance
- Finance
- Business
website: https://vatstack.com
---
