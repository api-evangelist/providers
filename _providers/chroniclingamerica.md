---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    auth_clarity: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Chronicling America Agentic Access
  operation_count: 11
  slug: chroniclingamerica-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://chroniclingamerica.loc.gov
  baseurl_source: spec
  description: Endpoints for retrieving digitization batch information.
  name: Chronicling America Batches API
  slug: chroniclingamerica-batches-api
- baseURL: https://chroniclingamerica.loc.gov
  baseurl_source: spec
  description: Endpoints for retrieving newspaper issue metadata.
  name: Chronicling America Issues API
  slug: chroniclingamerica-issues-api
- baseURL: https://chroniclingamerica.loc.gov
  baseurl_source: spec
  description: Endpoints for retrieving OCR text from digitized newspaper pages.
  name: Chronicling America OCR API
  slug: chroniclingamerica-ocr-api
- baseURL: https://chroniclingamerica.loc.gov
  baseurl_source: spec
  description: Endpoints for retrieving individual newspaper page metadata and content.
  name: Chronicling America Pages API
  slug: chroniclingamerica-pages-api
- baseURL: https://chroniclingamerica.loc.gov
  baseurl_source: spec
  description: Full-text search endpoints for newspaper pages and titles.
  name: Chronicling America Search API
  slug: chroniclingamerica-search-api
- baseURL: https://chroniclingamerica.loc.gov
  baseurl_source: spec
  conformant_ops: 1
  description: Endpoints for retrieving newspaper title bibliographic metadata.
  name: Chronicling America Titles API
  slug: chroniclingamerica-titles-api
artifact_total: 30
collections:
- collection_type: open
  name: Chronicling America Batches API
  slug: open-chroniclingamerica-batches-api
- collection_type: open
  name: Chronicling America Batches Issues API
  slug: open-chroniclingamerica-issues-api
- collection_type: open
  name: Chronicling America Batches OCR API
  slug: open-chroniclingamerica-ocr-api
- collection_type: open
  name: Chronicling America Batches Pages API
  slug: open-chroniclingamerica-pages-api
- collection_type: open
  name: Chronicling America Batches Search API
  slug: open-chroniclingamerica-search-api
- collection_type: open
  name: Chronicling America Batches Titles API
  slug: open-chroniclingamerica-titles-api
common:
- group: design
  href: https://artifacts.apis.io/chroniclingamerica/rules/chroniclingamerica-rules.yml
  title: ''
  type: Spectral
  url: rules/chroniclingamerica-rules.yml
- group: design
  href: https://artifacts.apis.io/chroniclingamerica/json-ld/chroniclingamerica-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chroniclingamerica-context.jsonld
- group: design
  href: https://artifacts.apis.io/chroniclingamerica/vocabulary/chroniclingamerica-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chroniclingamerica-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/chroniclingamerica/data-model/chroniclingamerica-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chroniclingamerica-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.loc.gov/legal/vulnerability-disclosure-program/
- group: design
  href: https://artifacts.apis.io/chroniclingamerica/errors/chroniclingamerica-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chroniclingamerica-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chroniclingamerica/conformance/chroniclingamerica-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chroniclingamerica-conformance.yml
- group: other
  href: https://artifacts.apis.io/chroniclingamerica/overlays/chroniclingamerica-search-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chroniclingamerica-search-api-certification-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/chroniclingamerica/well-known/chroniclingamerica-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chroniclingamerica-www-security.txt
- group: agent
  href: https://artifacts.apis.io/chroniclingamerica/well-known/chroniclingamerica-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chroniclingamerica-well-known.yml
- group: other
  href: https://artifacts.apis.io/chroniclingamerica/hosts/chroniclingamerica-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chroniclingamerica-hosts.yml
- group: other
  href: https://artifacts.apis.io/chroniclingamerica/vendors/chroniclingamerica-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chroniclingamerica-vendors.yml
- group: agent
  href: https://artifacts.apis.io/chroniclingamerica/agentic-access/chroniclingamerica-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chroniclingamerica-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chroniclingamerica/security/chroniclingamerica-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chroniclingamerica-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chroniclingamerica/security/chroniclingamerica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chroniclingamerica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chroniclingamerica.loc.gov
- group: docs
  title: ''
  type: Documentation
  url: https://chroniclingamerica.loc.gov/about/api/
- group: company
  title: ''
  type: About
  url: https://chroniclingamerica.loc.gov/about/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/LibraryOfCongress
- group: other
  title: ''
  type: X
  url: https://twitter.com/librarycongress
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/library-of-congress
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.loc.gov/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.loc.gov/legal/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/chroniclingamerica/plans/chroniclingamerica-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chroniclingamerica-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chroniclingamerica/rate-limits/chroniclingamerica-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chroniclingamerica-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chroniclingamerica/finops/chroniclingamerica-finops.yml
  title: ''
  type: FinOps
  url: finops/chroniclingamerica-finops.yml
- group: commercial
  href: https://artifacts.apis.io/chroniclingamerica/terms/chroniclingamerica-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chroniclingamerica-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chroniclingamerica/privacy/chroniclingamerica-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chroniclingamerica-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/chroniclingamerica/ai-preferences/chroniclingamerica-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chroniclingamerica-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chroniclingamerica/data-license/chroniclingamerica-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chroniclingamerica-data-license.yml
created: '2026-06-13'
description: Chronicling America is a Library of Congress initiative providing free public access to a searchable database of historic American newspaper pages from 1770 to 1963. The platform hosts over 20 million digitized newspaper pages from hundreds of US newspapers contributed by institutions in the National Digital Newspaper Program (NDNP). The API exposes search, title, issue, batch, and OCR text endpoints with no authentication required, returning responses in JSON and Atom feed formats.
finops:
- has_sources: false
  method: generated
  name: Chronicling America Finops
  primary_unit: ''
  service_category: API
  slug: chroniclingamerica-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chroniclingamerica.png
json_schemas:
- name: BatchDetail
  property_count: 6
  slug: chroniclingamerica-batch-detail
- name: BatchesListResponse
  property_count: 1
  slug: chroniclingamerica-batches-list-response
- name: IssueDetail
  property_count: 9
  slug: chroniclingamerica-issue-detail
- name: IssuesListResponse
  property_count: 1
  slug: chroniclingamerica-issues-list-response
- name: PageDetail
  property_count: 12
  slug: chroniclingamerica-page-detail
- name: SearchPagesResponse
  property_count: 5
  slug: chroniclingamerica-search-pages-response
- name: SearchTitlesResponse
  property_count: 5
  slug: chroniclingamerica-search-titles-response
- name: TitleDetail
  property_count: 17
  slug: chroniclingamerica-title-detail
- name: TitlesListResponse
  property_count: 1
  slug: chroniclingamerica-titles-list-response
jsonld:
- class_count: 15
  name: Chroniclingamerica Context
  property_count: 52
  slug: chroniclingamerica-context
- class_count: 0
  name: Chroniclingamerica Context
  property_count: 0
  slug: chroniclingamerica
layout: provider
modified: '2026-06-13'
name: Chronicling America
nav: Providers
network: true
overview: 'Chronicling America publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Batches API, Issues API, OCR API, and 3 more. Tagged areas include Newspapers, Historical, Archives, Library of Congress, and Government.


  The Chronicling America catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Chronicling America''s developer surface includes documentation and 29 more developer resources.'
plans:
- name: Chronicling America Plans Pricing
  plan_count: 1
  slug: chroniclingamerica-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: Chronicling America Rate Limits
  slug: chroniclingamerica-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Chronicling America API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 4
  slug: chroniclingamerica-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 13.3
      score: 25.4
      weight: 0.15
    base: 37.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.51
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 21.4
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/chroniclingamerica/chroniclingamerica-2026-07-25T205316.png
security:
- kind: domain-security
  name: Chronicling America Domain Security
  slug: chroniclingamerica-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Chronicling America Vulnerability Disclosure
  slug: chroniclingamerica-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: chroniclingamerica
tags:
- Newspapers
- Historical
- Archives
- Library of Congress
- Government
- Digitized
- OCR
- Search
- Cultural Heritage
website: https://chroniclingamerica.loc.gov
---
