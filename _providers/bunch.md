---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Bunch Agentic Access
  operation_count: 2
  slug: bunch-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://ai.bunch.capital
  baseurl_source: declared
  description: The files API from Bunch, for files.
  name: Bunch Files API
  slug: bunch-files-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/bunch/agentic-access/bunch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bunch-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bunch/rules/bunch-rules.yml
  title: ''
  type: Spectral
  url: rules/bunch-rules.yml
- group: design
  href: https://artifacts.apis.io/bunch/json-ld/bunch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bunch-context.jsonld
- group: design
  href: https://artifacts.apis.io/bunch/vocabulary/bunch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bunch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bunch/data-model/bunch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bunch-data-model.yml
- group: design
  href: https://artifacts.apis.io/bunch/errors/bunch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bunch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bunch/conformance/bunch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bunch-conformance.yml
- group: other
  href: https://artifacts.apis.io/bunch/hosts/bunch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bunch-hosts.yml
- group: other
  href: https://artifacts.apis.io/bunch/vendors/bunch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bunch-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bunch.capital/pricing
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bunch.capital/blog-posts/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.bunch.capital/
- group: company
  title: ''
  type: Blog
  url: https://www.bunch.capital/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bunch.capital/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bunch.capital/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://app.bunch.capital/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bunchcapital
- group: company
  title: ''
  type: About
  url: https://www.bunch.capital/company
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bunchcapital/
- group: auth
  href: https://artifacts.apis.io/bunch/security/bunch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bunch-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.bunch.capital/library-category/guides
- group: commercial
  href: https://artifacts.apis.io/bunch/terms/bunch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bunch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bunch/privacy/bunch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bunch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bunch/eligibility/bunch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bunch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bunch/ai-preferences/bunch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bunch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bunch/data-license/bunch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bunch-data-license.yml
created: '2026-07-17'
description: Bunch is a Berlin-based financial technology company building AI-native infrastructure for private markets. Its all-in-one platform combines secure data infrastructure, AI-powered workflows, and expert fund services so venture capital and private equity funds and investors can seamlessly transact, close, and securely operate — spanning fund administration, SPV and vehicle setup, investor onboarding and KYC, capital calls, and reporting. Bunch was surfaced as a portfolio company of 500 Global and Northzone and profiled into the API Evangelist network. Bunch operates a private, customer-facing product at app.bunch.capital and does not publish a public API, developer portal, or SDKs at this time.
image: https://cdn.prod.website-files.com/66768f27014cdc6878a27095/68f1ef65b00c7d1da8e88167_bunch.capital.webp
json_schemas:
- name: Body_extract_data_model_v1_files_extract__post
  property_count: 2
  slug: bunch-body-extract-data-model-v1-files-extract-post
- name: Body_map_columns_v1_files_map_columns__post
  property_count: 1
  slug: bunch-body-map-columns-v1-files-map-columns-post
- name: ExtractResponse
  property_count: 3
  slug: bunch-extract-response
- name: MappingResponse
  property_count: 2
  slug: bunch-mapping-response
jsonld:
- class_count: 10
  name: Bunch Context
  property_count: 14
  slug: bunch-context
layout: provider
modified: '2026-10-06'
name: Bunch
nav: Providers
network: true
overview: 'Bunch publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Files API. Tagged areas include Company, Fintech, Private Markets, Fund Administration, and Fund Operations.


  The Bunch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bunch''s developer surface includes pricing, engineering blog, documentation, and 23 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Bunch API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: bunch-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.04
  coverage:
    artifact_dirs: 30
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bunch/bunch-2026-07-25T204103.png
security:
- kind: domain-security
  name: Bunch Domain Security
  slug: bunch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bunch
tags:
- Company
- Fintech
- Private Markets
- Fund Administration
- Fund Operations
- Venture Capital
- Private Equity
- SPV
- Artificial Intelligence
- Fund Management
website: https://www.bunch.capital/
---
