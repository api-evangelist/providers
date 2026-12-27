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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: USPTO Agentic Access
  operation_count: 48
  slug: uspto-gov-agentic-access
  summary_line: 48 operations
api_count: 6
apis:
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: PTAB appeal and interference decisions
  name: USPTO Appeals API
  slug: uspto-gov-appeals-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: Retrieve patent application data
  name: USPTO Application API
  slug: uspto-gov-application-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: Retrieve assignment records
  name: USPTO Assignments API
  slug: uspto-gov-assignments-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: The Citations API from USPTO — 2 operation(s) for citations.
  name: USPTO Citations API
  slug: uspto-gov-citations-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: The Datasets API from USPTO — 3 operation(s) for datasets.
  name: USPTO Datasets API
  slug: uspto-gov-datasets-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: PTAB decisions
  name: USPTO Decisions API
  slug: uspto-gov-decisions-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: The Enriched Citations API from USPTO — 2 operation(s) for enriched citations.
  name: USPTO Enriched Citations API
  slug: uspto-gov-enriched-citations-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: The Office Actions API from USPTO — 2 operation(s) for office actions.
  name: USPTO Office Actions API
  slug: uspto-gov-office-actions-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: The Patentsview API from USPTO — 5 operation(s) for patentsview.
  name: USPTO Patentsview API
  slug: uspto-gov-patentsview-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: PTAB trial proceedings
  name: USPTO Proceedings API
  slug: uspto-gov-proceedings-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: The Rejections API from USPTO — 2 operation(s) for rejections.
  name: USPTO Rejections API
  slug: uspto-gov-rejections-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: Search patent applications
  name: USPTO Search API
  slug: uspto-gov-search-api
- baseURL: https://tsdrapi.uspto.gov
  baseurl_source: spec
  description: Trademark case status
  name: USPTO Status API
  slug: uspto-gov-status-api
- description: The USPTO Patent Assignment Search API retrieves patent assignment information including ownership transfers, recorded assignments, and assignment history for individual patents and patent portfolios.
  name: USPTO Patent Assignment Search API
  slug: assignment-search-api
- baseURL: https://api.uspto.gov
  baseurl_source: declared
  description: Retrieve patent application documents
  name: USPTO Documents API
  slug: uspto-gov-documents-api
artifact_total: 47
collections:
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) API
  slug: open-uspto-bulk-data
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals API
  slug: open-uspto-gov-appeals-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Application API
  slug: open-uspto-gov-application-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Assignments API
  slug: open-uspto-gov-assignments-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Citations API
  slug: open-uspto-gov-citations-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Datasets API
  slug: open-uspto-gov-datasets-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Decisions API
  slug: open-uspto-gov-decisions-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Documents API
  slug: open-uspto-gov-documents-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Enriched Citations API
  slug: open-uspto-gov-enriched-citations-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Office Actions API
  slug: open-uspto-gov-office-actions-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Patentsview API
  slug: open-uspto-gov-patentsview-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Proceedings API
  slug: open-uspto-gov-proceedings-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Rejections API
  slug: open-uspto-gov-rejections-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Search API
  slug: open-uspto-gov-search-api
- collection_type: open
  name: USPTO Bulk Data Storage System (BDSS) Appeals Status API
  slug: open-uspto-gov-status-api
- collection_type: open
  name: USPTO Office Action APIs
  slug: open-uspto-office-actions
- collection_type: open
  name: USPTO Patent File Wrapper API
  slug: open-uspto-patent-file-wrapper
- collection_type: open
  name: USPTO PatentsView API
  slug: open-uspto-patentsview
- collection_type: open
  name: USPTO Patent Trial and Appeal Board (PTAB) API
  slug: open-uspto-ptab
- collection_type: open
  name: USPTO Trademark Status and Document Retrieval (TSDR) API
  slug: open-uspto-tsdr
common:
- group: start
  title: ''
  type: SignUp
  url: https://account.uspto.gov/profile/create-account
- group: design
  href: https://artifacts.apis.io/uspto-gov/rules/uspto-gov-rules.yml
  title: ''
  type: Spectral
  url: rules/uspto-gov-rules.yml
- group: design
  href: https://artifacts.apis.io/uspto-gov/rules/uspto-gov-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/uspto-gov-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/uspto-gov/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uspto-gov/data-model/uspto-gov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uspto-gov-data-model.yml
- group: design
  href: https://artifacts.apis.io/uspto-gov/errors/uspto-gov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uspto-gov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uspto-gov/conformance/uspto-gov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uspto-gov-conformance.yml
- group: other
  href: https://artifacts.apis.io/uspto-gov/hosts/uspto-gov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uspto-gov-hosts.yml
- group: other
  href: https://artifacts.apis.io/uspto-gov/vendors/uspto-gov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uspto-gov-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uspto.gov/terms-use-uspto-websites
- group: auth
  title: ''
  type: Security
  url: https://www.uspto.gov/about-us/security/vulnerability-disclosure-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uspto.gov/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.uspto.gov/learning-and-resources/getting-started
- group: other
  href: https://artifacts.apis.io/uspto-gov/capabilities/uspto-gov-capability-edges.yml
  title: USPTO Business Capability Map
  type: CapabilityMap
  url: capabilities/uspto-gov-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/uspto-gov/agentic-access/uspto-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uspto-gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uspto-gov/security/uspto-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uspto-gov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uspto-gov/authentication/uspto-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uspto-gov-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.uspto.gov/
- group: start
  title: ''
  type: Portal
  url: https://data.uspto.gov/
- group: docs
  title: API Catalog
  type: Documentation
  url: https://developer.uspto.gov/api-catalog
- group: docs
  title: ODP Getting Started
  type: Documentation
  url: https://data.uspto.gov/apis/getting-started
- group: docs
  title: PEDS to ODP Transition Guide
  type: Documentation
  url: https://data.uspto.gov/apis/transition-guide
- group: docs
  title: BDSS to ODP API Mapping
  type: Documentation
  url: https://data.uspto.gov/documents/documents/BDSS-to-ODP-API-Mapping.pdf
- group: docs
  title: TSDR API Key Manager User Guide
  type: Documentation
  url: https://www.uspto.gov/sites/default/files/documents/tm-enterprise-api-user-guide-v2.pdf
- group: auth
  title: ODP API Key Registration
  type: Authentication
  url: https://data.uspto.gov/apis/getting-started
- group: operate
  title: TSDR Rate Limits
  type: RateLimits
  url: https://developer.uspto.gov/files/tsdr-api-key-manager-user-guide
- group: operate
  title: USPTO API Help
  type: Support
  url: mailto:APIhelp@uspto.gov
- group: operate
  title: USPTO Developer Support
  type: Support
  url: mailto:contactUXD@uspto.gov
- group: build
  title: ''
  type: GitHub
  url: https://github.com/USPTO
- group: other
  title: Patent File Wrapper Bulk Datasets
  type: BulkData
  url: https://data.uspto.gov/patent-file-wrapper/bulkdata/entire
- group: other
  title: TSDR Web Portal
  type: Trademark
  url: https://tsdr.uspto.gov/
- group: other
  title: Trademark Bulk Data
  type: Trademark
  url: https://www.uspto.gov/trademarks/apply/check-status-view-documents/trademark-bulk-data
- group: other
  title: Patent Center
  type: Patent
  url: https://patentcenter.uspto.gov/
- group: design
  href: https://artifacts.apis.io/uspto-gov/vocabulary/uspto-gov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uspto-gov-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/uspto-gov/rate-limits/uspto-gov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uspto-gov-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.uspto.gov/rss.xml
- group: start
  title: ''
  type: Portal
  url: https://developer.uspto.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.uspto.gov/
created: '2026-05-25'
description: The United States Patent and Trademark Office (USPTO) provides a comprehensive suite of open data APIs that enable developers, researchers, and the public to access a wide range of patent and trademark information. These APIs cover patent applications, assignments, citation data, PTAB appeal and interference decisions, trademark status, and document retrieval through the TSDR system. Additionally, bulk datasets are available for large‑scale analysis, supporting innovation, legal research, and transparency in intellectual property matters across the United States.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uspto-gov.png
json_schemas:
- name: Document
  property_count: 7
  slug: uspto-gov-document
- name: DocumentSearchResponse
  property_count: 2
  slug: uspto-gov-document-search-response
- name: USPTO Patent Application
  property_count: 19
  slug: uspto-patent-application
- name: USPTO Trademark Case
  property_count: 12
  slug: uspto-trademark-case
jsonld:
- class_count: 20
  name: Uspto Gov Context
  property_count: 17
  slug: uspto-gov-context
layout: provider
modified: '2026-09-15'
name: USPTO
nav: Providers
network: true
overview: 'USPTO publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Appeals API, Application API, Assignments API, and 12 more. Tagged areas include Patents, Trademarks, Intellectual Property, Government, and Federal.


  The USPTO catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  USPTO''s developer surface includes signup flow, getting-started guide, authentication, developer portal, documentation, support, GitHub presence, and 31 more developer resources.'
random_paper: 28
rate_limits:
- limit_count: 2
  name: USPTO Rate Limits
  slug: uspto-gov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: USPTO — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: uspto-gov-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: USPTO API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 5
  slug: uspto-gov-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 13.3
      score: 28.7
      weight: 0.15
    base: 41.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.4
  coverage:
    artifact_dirs: 25
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 63.0
    developer_ergonomics: 39.0
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/uspto-gov/uspto-gov-2026-06-20T200720.png
security:
- kind: authentication
  name: USPTO Authentication
  slug: uspto-gov-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: USPTO Domain Security
  slug: uspto-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: uspto-gov-search-patent-applications
  slug: uspto-gov-search-patent-applications
  url: https://artifacts.apis.io/uspto-gov/skills/uspto-gov-search-patent-applications.md
slug: uspto-gov
tags:
- Patents
- Trademarks
- Intellectual Property
- Government
- Federal
- Open Data
- PTAB
- TSDR
website: https://www.uspto.gov/
---
