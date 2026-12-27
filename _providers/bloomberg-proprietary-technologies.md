---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Bloomberg Proprietary Technologies Agentic Access
  operation_count: 4
  slug: bloomberg-proprietary-technologies-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- description: Bloomberg's proprietary socket-based API protocol for accessing Bloomberg data, providing a high-performance connectivity layer between client applications and Bloomberg's data infrastructure.
  name: Bloomberg Open API (BLPAPI)
  slug: blpapi
- baseURL: https://api.openfigi.com/v3
  baseurl_source: declared
  description: The Financial Instrument Global Identifier (FIGI) is Bloomberg's open standard for identifying financial instruments. The OpenFIGI API allows free mapping of tickers, ISINs, CUSIPs, and other identifi
  name: Bloomberg FIGI API
  slug: figi-api
- description: Bloomberg's proprietary query language enabling flexible data requests with filtering, aggregation, and calculated field capabilities across Bloomberg's data universe.
  name: Bloomberg Query Language (BQL)
  slug: bql
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/capabilities/bloomberg-proprietary-technologies-capability-edges.yml
  title: Bloomberg Proprietary Technologies Business Capability Map
  type: CapabilityMap
  url: capabilities/bloomberg-proprietary-technologies-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/agentic-access/bloomberg-proprietary-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bloomberg-proprietary-technologies-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/rules/bloomberg-proprietary-technologies-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomberg-proprietary-technologies-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/json-ld/bloomberg-proprietary-technologies-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bloomberg-proprietary-technologies-context.jsonld
- group: design
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/vocabulary/bloomberg-proprietary-technologies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bloomberg-proprietary-technologies-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/data-model/bloomberg-proprietary-technologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bloomberg-proprietary-technologies-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: design
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/errors/bloomberg-proprietary-technologies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bloomberg-proprietary-technologies-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/conformance/bloomberg-proprietary-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bloomberg-proprietary-technologies-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/well-known/bloomberg-proprietary-technologies-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-proprietary-technologies-www-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/well-known/bloomberg-proprietary-technologies-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-proprietary-technologies-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/well-known/bloomberg-proprietary-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-proprietary-technologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/hosts/bloomberg-proprietary-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-proprietary-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/vendors/bloomberg-proprietary-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-proprietary-technologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/authentication/bloomberg-proprietary-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bloomberg-proprietary-technologies-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/security/bloomberg-proprietary-technologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-proprietary-technologies-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/plans/bloomberg-proprietary-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-proprietary-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/rate-limits/bloomberg-proprietary-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-proprietary-technologies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/finops/bloomberg-proprietary-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-proprietary-technologies-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.github.io
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/security/bloomberg-proprietary-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-proprietary-technologies-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bloomberg.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloomberg
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/terms/bloomberg-proprietary-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-proprietary-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/eligibility/bloomberg-proprietary-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-proprietary-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/ai-preferences/bloomberg-proprietary-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-proprietary-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-proprietary-technologies/data-license/bloomberg-proprietary-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-proprietary-technologies-data-license.yml
created: '2024-01-01'
description: Bloomberg Proprietary Technologies encompasses the internally developed technology innovations that power Bloomberg's products and services. This includes Bloomberg's proprietary data network, the BLPAPI connectivity protocol, BQL query language, B-PIPE data distribution technology, FIGI (Financial Instrument Global Identifier) system, and the Bloomberg Generative AI capabilities integrated into its financial data platform.
features:
- description: Proprietary socket protocol for high-performance Bloomberg data connectivity.
  name: BLPAPI Protocol
- description: Proprietary query language for flexible financial data requests.
  name: Bloomberg Query Language
- description: Open standard financial instrument identifier with free API access.
  name: FIGI Identifier System
- description: Proprietary managed data distribution technology for enterprise.
  name: B-PIPE Distribution
- description: Machine learning and AI capabilities integrated into Bloomberg data products.
  name: Bloomberg AI/ML
- description: Cloud-native infrastructure enabling Bloomberg data access from major cloud platforms.
  name: Bloomberg Cloud Infrastructure
finops:
- has_sources: false
  method: generated
  name: Bloomberg Proprietary Technologies Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-proprietary-technologies-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-proprietary-technologies.png
json_schemas:
- name: BulkMappingJobResult
  property_count: 0
  slug: bloomberg-proprietary-technologies-bulk-mapping-job-result
- name: FilterRequest
  property_count: 16
  slug: bloomberg-proprietary-technologies-filter-request
- name: FilterResponse
  property_count: 0
  slug: bloomberg-proprietary-technologies-filter-response
- name: inline_response_200
  property_count: 1
  slug: bloomberg-proprietary-technologies-inline-response-200
- name: SearchRequest
  property_count: 16
  slug: bloomberg-proprietary-technologies-search-request
- name: SearchResponse
  property_count: 0
  slug: bloomberg-proprietary-technologies-search-response
jsonld:
- class_count: 10
  name: Bloomberg Proprietary Technologies Context
  property_count: 32
  slug: bloomberg-proprietary-technologies-context
layout: provider
modified: '2026-09-16'
name: Bloomberg Proprietary Technologies
nav: Providers
network: true
overview: 'Bloomberg Proprietary Technologies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Bloomberg FIGI API, and 2 more. Tagged areas include Proprietary Technology, BLPAPI, BQL, FIGI, and B-PIPE.


  The Bloomberg Proprietary Technologies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bloomberg Proprietary Technologies'' developer surface includes authentication, developer portal, documentation, support, and 28 more developer resources.'
plans:
- name: Bloomberg Proprietary Technologies Plans Pricing
  plan_count: 3
  slug: bloomberg-proprietary-technologies-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: Bloomberg Proprietary Technologies Rate Limits
  slug: bloomberg-proprietary-technologies-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Bloomberg Proprietary Technologies API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: bloomberg-proprietary-technologies-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 44.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.92
  coverage:
    artifact_dirs: 29
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 62.1
    developer_ergonomics: 34.9
    discoverability: 67.9
    operational_transparency: 42.9
  previous_composite: 48.9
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/bloomberg-proprietary-technologies/bloomberg-proprietary-technologies-2026-06-20T173458.png
security:
- kind: authentication
  name: Bloomberg Proprietary Technologies Authentication
  slug: bloomberg-proprietary-technologies-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bloomberg Proprietary Technologies Domain Security
  slug: bloomberg-proprietary-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Proprietary Technologies Vulnerability Disclosure
  slug: bloomberg-proprietary-technologies-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-proprietary-technologies
tags:
- Proprietary Technology
- BLPAPI
- BQL
- FIGI
- B-PIPE
- Financial Technology
- Bloomberg
use_cases:
- description: Map and resolve financial instrument identifiers using FIGI.
  name: Instrument Identification
- description: Build custom data requests using Bloomberg Query Language.
  name: Custom Data Queries
- description: Connect enterprise systems to Bloomberg data via BLPAPI.
  name: System Integration
  url: https://bloomberg.github.io/blpapi-docs/
website: https://bloomberg.github.io
---
