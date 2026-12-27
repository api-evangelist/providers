---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 4
  name: WorldCat Agentic Access
  operation_count: 58
  slug: worldcat-agentic-access
  summary_line: 58 operations · 14 acting · 4 human-in-the-loop
api_count: 4
apis:
- description: Provides developer-level access to a library's information in the WorldCat Knowledge Base, combining data about a library's e-content with access through linking features. Supports OpenURL requests fo
  name: WorldCat Knowledge Base API
  slug: worldcat-knowledge-base-api
- baseURL: https://metadata.api.oclc.org
  baseurl_source: declared
  description: The Bibliographic Resources API from WorldCat — 6 operation(s) for bibliographic resources.
  name: WorldCat Bibliographic Resources API
  slug: worldcat-bibliographic-resources-api
- baseURL: https://metadata.api.oclc.org
  baseurl_source: declared
  description: The Local Bib Resources API from WorldCat — 2 operation(s) for local bib resources.
  name: WorldCat Local Bib Resources API
  slug: worldcat-local-bib-resources-api
- baseURL: https://americas.discovery.api.oclc.org/worldcat/search/v2
  baseurl_source: declared
  description: The Local Holdings Resources API from WorldCat — 3 operation(s) for local holdings resources.
  name: WorldCat Local Holdings Resources API
  slug: worldcat-local-holdings-resources-api
- baseURL: https://metadata.api.oclc.org
  baseurl_source: declared
  description: The Manage Bibliographic Records API from WorldCat — 5 operation(s) for manage bibliographic records.
  name: WorldCat Manage Bibliographic Records API
  slug: worldcat-manage-bibliographic-records-api
- baseURL: https://metadata.api.oclc.org
  baseurl_source: declared
  description: The Manage Institution API from WorldCat — 9 operation(s) for manage institution.
  name: WorldCat Manage Institution API
  slug: worldcat-manage-institution-api
- baseURL: https://metadata.api.oclc.org
  baseurl_source: declared
  description: The Manage Local Bibliographic Data API from WorldCat — 2 operation(s) for manage local bibliographic data.
  name: WorldCat Manage Local Bibliographic Data API
  slug: worldcat-manage-local-bibliographic-data-api
- baseURL: https://metadata.api.oclc.org
  baseurl_source: declared
  description: The Manage Local Holdings Records API from WorldCat — 2 operation(s) for manage local holdings records.
  name: WorldCat Manage Local Holdings Records API
  slug: worldcat-manage-local-holdings-records-api
- baseURL: https://worldcat.org/webservices/kb
  baseurl_source: declared
  description: The Member Enabled Collections API from WorldCat — 2 operation(s) for member enabled collections.
  name: WorldCat Member Enabled Collections API
  slug: worldcat-member-enabled-collections-api
- baseURL: https://worldcat.org/webservices/kb
  baseurl_source: declared
  description: The Member Enabled Providers API from WorldCat — 2 operation(s) for member enabled providers.
  name: WorldCat Member Enabled Providers API
  slug: worldcat-member-enabled-providers-api
- baseURL: https://worldcat.org/webservices/kb
  baseurl_source: declared
  description: The Member Enabled Title by OpenURL API from WorldCat — 1 operation(s) for member enabled title by openurl.
  name: WorldCat Member Enabled Title by OpenURL API
  slug: worldcat-member-enabled-title-by-openurl-api
- baseURL: https://worldcat.org/webservices/kb
  baseurl_source: declared
  description: The Member Enabled Titles API from WorldCat — 2 operation(s) for member enabled titles.
  name: WorldCat Member Enabled Titles API
  slug: worldcat-member-enabled-titles-api
- baseURL: https://worldcat.org/webservices/kb
  baseurl_source: declared
  description: The Member Enabled Titles by OpenURL API from WorldCat — 1 operation(s) for member enabled titles by openurl.
  name: WorldCat Member Enabled Titles by OpenURL API
  slug: worldcat-member-enabled-titles-by-openurl-api
- baseURL: https://americas.discovery.api.oclc.org/worldcat/search/v2
  baseurl_source: declared
  description: The Member General Holdings API from WorldCat — 3 operation(s) for member general holdings.
  name: WorldCat Member General Holdings API
  slug: worldcat-member-general-holdings-api
- baseURL: https://americas.discovery.api.oclc.org/worldcat/search/v2
  baseurl_source: declared
  description: The Member Shared Print Holdings API from WorldCat — 1 operation(s) for member shared print holdings.
  name: WorldCat Member Shared Print Holdings API
  slug: worldcat-member-shared-print-holdings-api
- baseURL: https://id.oclc.org/worldcat
  baseurl_source: declared
  description: The Retrieve entity API from WorldCat — 1 operation(s) for retrieve entity.
  name: WorldCat Retrieve entity API
  slug: worldcat-retrieve-entity-api
- baseURL: https://metadata.api.oclc.org
  baseurl_source: declared
  description: The Search Bibliographic Resources API from WorldCat — 4 operation(s) for search bibliographic resources.
  name: WorldCat Search Bibliographic Resources API
  slug: worldcat-search-bibliographic-resources-api
- baseURL: https://metadata.api.oclc.org
  baseurl_source: declared
  description: The Search Local Holdings Resources API from WorldCat — 4 operation(s) for search local holdings resources.
  name: WorldCat Search Local Holdings Resources API
  slug: worldcat-search-local-holdings-resources-api
- baseURL: https://metadata.api.oclc.org
  baseurl_source: declared
  description: The Search Member General Holdings API from WorldCat — 2 operation(s) for search member general holdings.
  name: WorldCat Search Member General Holdings API
  slug: worldcat-search-member-general-holdings-api
- baseURL: https://metadata.api.oclc.org
  baseurl_source: declared
  description: The Search Member Shared Print Holdings API from WorldCat — 1 operation(s) for search member shared print holdings.
  name: WorldCat Search Member Shared Print Holdings API
  slug: worldcat-search-member-shared-print-holdings-api
artifact_total: 52
collections:
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources API
  slug: open-worldcat-bibliographic-resources-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Local Bib Resources API
  slug: open-worldcat-local-bib-resources-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Local Holdings Resources API
  slug: open-worldcat-local-holdings-resources-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Manage Bibliographic Records API
  slug: open-worldcat-manage-bibliographic-records-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Manage Institution API
  slug: open-worldcat-manage-institution-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Manage Local Bibliographic Data API
  slug: open-worldcat-manage-local-bibliographic-data-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Manage Local Holdings Records API
  slug: open-worldcat-manage-local-holdings-records-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Member Enabled Collections API
  slug: open-worldcat-member-enabled-collections-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Member Enabled Providers API
  slug: open-worldcat-member-enabled-providers-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Member Enabled Title by OpenURL API
  slug: open-worldcat-member-enabled-title-by-openurl-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Member Enabled Titles API
  slug: open-worldcat-member-enabled-titles-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Member Enabled Titles by OpenURL API
  slug: open-worldcat-member-enabled-titles-by-openurl-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Member General Holdings API
  slug: open-worldcat-member-general-holdings-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Member Shared Print Holdings API
  slug: open-worldcat-member-shared-print-holdings-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Retrieve entity API
  slug: open-worldcat-retrieve-entity-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Search Bibliographic Resources API
  slug: open-worldcat-search-bibliographic-resources-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Search Local Holdings Resources API
  slug: open-worldcat-search-local-holdings-resources-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Search Member General Holdings API
  slug: open-worldcat-search-member-general-holdings-api
- collection_type: open
  name: WorldCat Entity Data Bibliographic Resources Search Member Shared Print Holdings API
  slug: open-worldcat-search-member-shared-print-holdings-api
common:
- group: other
  href: https://artifacts.apis.io/worldcat/capabilities/worldcat-capability-edges.yml
  title: WorldCat Business Capability Map
  type: CapabilityMap
  url: capabilities/worldcat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/worldcat/agentic-access/worldcat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/worldcat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/worldcat/security/worldcat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldcat-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/worldcat/authentication/worldcat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/worldcat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/worldcat/scopes/worldcat-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/worldcat-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.worldcat.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.oclc.org/developer/api/oclc-apis.en.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/OCLC-Developer-Network
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oclc
- group: company
  title: ''
  type: Blog
  url: https://www.oclc.org/developer/news.en.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oclc.org/en/membership/fees.html
- group: operate
  title: ''
  type: StatusPage
  url: https://oclc.service-now.com/status
- group: other
  title: ''
  type: X
  url: https://x.com/oclcdevnetwork
- group: commercial
  href: https://artifacts.apis.io/worldcat/plans/worldcat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/worldcat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/worldcat/rate-limits/worldcat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/worldcat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/worldcat/finops/worldcat-finops.yml
  title: ''
  type: FinOps
  url: finops/worldcat-finops.yml
created: '2026-06-13'
description: OCLC WorldCat REST API for searching 500 million+ library holdings worldwide, accessing bibliographic records, finding library locations, and retrieving rich metadata for books, videos, music, and other media. Provides access to the WorldCat Search API, WorldCat Metadata API, WorldCat Knowledge Base API, and WorldCat Entities data API for libraries and developers building discovery and cataloging applications.
finops:
- has_sources: false
  method: generated
  name: WorldCat Finops
  primary_unit: ''
  service_category: ''
  slug: worldcat-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/worldcat.png
json_schemas:
- name: BibRecordBrief
  property_count: 14
  slug: worldcat-bib-record-brief
- name: BibRecord
  property_count: 25
  slug: worldcat-bib-record
- name: Edition
  property_count: 2
  slug: worldcat-edition
- name: InstitutionHolding
  property_count: 3
  slug: worldcat-holding
jsonld:
- class_count: 0
  name: Worldcat Context
  property_count: 13
  slug: worldcat-context
layout: provider
modified: '2026-06-13'
name: WorldCat
nav: Providers
network: true
overview: 'WorldCat publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Bibliographic Resources API, Local Bib Resources API, Local Holdings Resources API, and 17 more. Tagged areas include Library, Bibliographic Records, WorldCat, OCLC, and Cataloging.


  The WorldCat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WorldCat''s developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: WorldCat Plans Pricing
  plan_count: 4
  slug: worldcat-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: WorldCat Rate Limits
  slug: worldcat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WorldCat — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: worldcat-jsonschema-spectral-rules
scopes:
- name: WorldCat Scopes
  scope_count: 26
  slug: worldcat-scopes
  summary_line: 26 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 18.4
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.63
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 63.4
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/worldcat/worldcat-2026-06-20T201621.png
security:
- kind: authentication
  name: WorldCat Authentication
  slug: worldcat-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: WorldCat Domain Security
  slug: worldcat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: worldcat
tags:
- Library
- Bibliographic Records
- WorldCat
- OCLC
- Cataloging
- Metadata
- Discovery
- Books
- Media
- Linked Data
website: https://www.worldcat.org/
---
