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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides domain rating queries and bulk data download via a REST API. See the documentation for usage and pricing.
  name: Domain Rating API
  slug: domain-rating-api
- baseURL: https://checkdomainrating.com/api/v1
  baseurl_source: declared
  description: Three operations. One rates up to 100 domains in a
  name: checkdomainrating.com data API V1 API
  slug: checkdomainrating-com-data-api-v1-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/checkdomainrating-com/rules/checkdomainrating-com-rules.yml
  title: ''
  type: Spectral
  url: rules/checkdomainrating-com-rules.yml
- group: design
  href: https://artifacts.apis.io/checkdomainrating-com/json-ld/checkdomainrating-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/checkdomainrating-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/checkdomainrating-com/vocabulary/checkdomainrating-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/checkdomainrating-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/checkdomainrating-com/conformance/checkdomainrating-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/checkdomainrating-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/checkdomainrating-com/data-model/checkdomainrating-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/checkdomainrating-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/checkdomainrating-com/authentication/checkdomainrating-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkdomainrating-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/checkdomainrating-com/errors/checkdomainrating-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/checkdomainrating-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/checkdomainrating-com/well-known/checkdomainrating-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/checkdomainrating-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/checkdomainrating-com/hosts/checkdomainrating-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/checkdomainrating-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/checkdomainrating-com/vendors/checkdomainrating-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/checkdomainrating-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/checkdomainrating-com/security/checkdomainrating-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkdomainrating-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://checkdomainrating.com
- group: docs
  title: ''
  type: Documentation
  url: https://checkdomainrating.com/en/domain-rating-api
- group: docs
  title: ''
  type: APIReference
  url: https://checkdomainrating.com/en/domain-rating-api
- group: commercial
  title: ''
  type: Pricing
  url: https://checkdomainrating.com/en/domain-rating-data-licence
- group: commercial
  title: ''
  type: TermsOfService
  url: https://checkdomainrating.com/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://checkdomainrating.com/en/privacy-policy
created: '2026-12-22'
description: CheckDomainRating.com provides a bulk domain rating service that scores up to 10,000 domains at a time against a 0‑100 scale. The platform offers a free API key for developers to integrate domain authority data into SEO tools, link‑building workflows, and market research. Users can download the full dataset (193 MB) or query individual domains via a REST API. The service also includes a Chrome extension, an MCP server for AI assistants, and detailed documentation on usage, pricing, and licensing.
image: https://checkdomainrating.com/og.png
json_schemas:
- name: Catalogue
  property_count: 5
  slug: checkdomainrating-com-catalogue
- name: Ratings
  property_count: 4
  slug: checkdomainrating-com-ratings
jsonld:
- class_count: 5
  name: Checkdomainrating Com Context
  property_count: 19
  slug: checkdomainrating-com-context
layout: provider
modified: '2026-12-22'
name: CheckDomainRating.com
nav: Providers
network: true
overview: 'CheckDomainRating.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including data API V1 API, and 1 more. Tagged areas include Company, SEO, Domain Rating, and Data.


  The CheckDomainRating.com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CheckDomainRating.com''s developer surface includes authentication, documentation, API reference, pricing, and 13 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: CheckDomainRating.com API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: checkdomainrating-com-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.9
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CheckDomainRating.com Authentication
  slug: checkdomainrating-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CheckDomainRating.com Domain Security
  slug: checkdomainrating-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: checkdomainrating-com
tags:
- Company
- SEO
- Domain Rating
- Data
website: https://checkdomainrating.com
---
