---
access_model:
  confidence: high
  label: Free and anonymous — the CKAN Action API needs no key
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  - documentation
  trial: false
  try_now: true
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
    operation_distinctiveness: distinct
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
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: National Cheng Kung University Agentic Access
  operation_count: 46
  slug: ncku-agentic-access
  summary_line: 46 operations · 16 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: NCKU's institutional open data portal, a CKAN 2.0 deployment on NCKU's own host publishing 108 datasets from the university and its affiliated units — student enrolment and geographic distribution sta
  name: NCKU Open Data Platform (CKAN Action API)
  slug: opendata
- description: NCKU Library's catalog and discovery layer runs on Ex Libris Primo VE backed by Alma, under the NCKU tenant view 886NCKU_INST. The search interface is a Primo Angular application (primoExploreRoot) se
  name: NCKU Library discovery (Ex Libris Primo VE tenancy)
  slug: library-discovery
- description: NCKUR is NCKU's institutional repository — theses, dissertations and university scholarly output under handle prefix 987654321, with roughly 294 handle links on the front page alone. It self-identifie
  name: NCKU Institutional Repository (NCKUR, DSpace)
  slug: institutional-repository
- description: NCKU's Research Organization Registry record — ror.org/01b8kcc49, established 1931, status active, declared domain ncku.edu.tw — and the canonical machine-readable identifier for the institution itsel
  name: ROR organization record (01b8kcc49)
  slug: ror-registration
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Activities
  name: National Cheng Kung University Activities API
  slug: ncku-activities-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Client Prefixes
  name: National Cheng Kung University Client Prefixes API
  slug: ncku-client-prefixes-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Clients
  name: National Cheng Kung University Clients API
  slug: ncku-clients-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: The credentials API from National Cheng Kung University, for credentials.
  name: National Cheng Kung University Credentials API
  slug: ncku-credentials-api
- baseURL: https://mds.test.datacite.org
  baseurl_source: declared
  description: The Doi API from National Cheng Kung University, for doi.
  name: National Cheng Kung University Doi API
  slug: ncku-doi-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: DOIs
  name: National Cheng Kung University Dois API
  slug: ncku-dois-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Events
  name: National Cheng Kung University Events API
  slug: ncku-events-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Heartbeat
  name: National Cheng Kung University Heartbeat API
  slug: ncku-heartbeat-api
- baseURL: https://mds.test.datacite.org
  baseurl_source: declared
  description: The Media API from National Cheng Kung University, for media.
  name: National Cheng Kung University Media API
  slug: ncku-media-api
- baseURL: https://mds.test.datacite.org
  baseurl_source: declared
  description: The Metadata API from National Cheng Kung University, for metadata.
  name: National Cheng Kung University Metadata API
  slug: ncku-metadata-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Prefixes
  name: National Cheng Kung University Prefixes API
  slug: ncku-prefixes-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Provider Prefixes
  name: National Cheng Kung University Provider Prefixes API
  slug: ncku-provider-prefixes-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Providers
  name: National Cheng Kung University Providers API
  slug: ncku-providers-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Reports
  name: National Cheng Kung University Reports API
  slug: ncku-reports-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: The repositories API from National Cheng Kung University, for repositories.
  name: National Cheng Kung University Repositories API
  slug: ncku-repositories-api
- baseURL: https://analytics.datacite.org
  baseurl_source: declared
  description: Usage Tracker Metric API
  name: National Cheng Kung University Usage Tracker API
  slug: ncku-usage-tracker-api
artifact_total: 50
common:
- group: agent
  href: https://artifacts.apis.io/ncku/agentic-access/ncku-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ncku-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ncku/rules/ncku-rules.yml
  title: ''
  type: Spectral
  url: rules/ncku-rules.yml
- group: design
  href: https://artifacts.apis.io/ncku/json-ld/ncku-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ncku-context.jsonld
- group: design
  href: https://artifacts.apis.io/ncku/vocabulary/ncku-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ncku-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ncku/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ncku/data-model/ncku-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ncku-data-model.yml
- group: design
  href: https://artifacts.apis.io/ncku/errors/ncku-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ncku-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ncku/conformance/ncku-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ncku-conformance.yml
- group: other
  href: https://artifacts.apis.io/ncku/hosts/ncku-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ncku-hosts.yml
- group: other
  href: https://artifacts.apis.io/ncku/vendors/ncku-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ncku-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.exlibrisgroup.com/
- group: auth
  href: https://artifacts.apis.io/ncku/authentication/ncku-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ncku-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://web.ncku.edu.tw/
- group: other
  title: ''
  type: OpenData
  url: https://data.ncku.edu.tw/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.ncku.edu.tw/zh_TW/about
- group: build
  title: ''
  type: LibraryCatalog
  url: https://ncku.primo.exlibrisgroup.com/discovery/search?vid=886NCKU_INST:886NCKU_INST&lang=zh-tw
- group: other
  title: ''
  type: ResearchRepository
  url: https://nckur.lib.ncku.edu.tw/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://course.ncku.edu.tw/
- group: other
  title: ''
  type: AIPolicy
  url: https://hsm.ncku.edu.tw/var/file/199/1199/img/434977937.pdf
- group: build
  title: ''
  type: AITooling
  url: https://sites.google.com/gs.ncku.edu.tw/nckuaiguidance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ncku-csie
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/national-cheng-kung-university/
- group: auth
  href: https://artifacts.apis.io/ncku/security/ncku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ncku-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ncku/plans/ncku-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ncku-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ncku/rate-limits/ncku-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ncku-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ncku/finops/ncku-finops.yml
  title: ''
  type: FinOps
  url: finops/ncku-finops.yml
- group: other
  href: https://artifacts.apis.io/ncku/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/ncku/terms/ncku-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ncku-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ncku/eligibility/ncku-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ncku-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ncku/data-license/ncku-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ncku-data-license.yml
created: '2026-06-03'
description: 'National Cheng Kung University (NCKU, 國立成功大學) is a public research university in Tainan, Taiwan, founded in 1931 and the second-largest comprehensive university in the country. Its programmable footprint is narrow and almost entirely accounted for by one surface: the NCKU Open Data Platform at data.ncku.edu.tw, a CKAN 2.0 deployment NCKU runs on its own host and its own domain, carrying 108 datasets and two NCKU-authored CKAN extensions (nckumetadata, nckutemplatehelper), released under Taiwan''s Open Government Data License v1. Its Action API answers anonymous callers with valid JSON and is the only endpoint in this profile that returns machine-readable institutional data without credentials. Everything else is either a vendor tenancy or barely reachable. Library discovery is Ex Libris Primo VE under an NCKU tenant view (886NCKU_INST) and is recorded as a relationship, not as NCKU''s engineering — no Ex Libris contract is saved here. The NCKU institutional repository (NCKUR)
  at nckur.lib.ncku.edu.tw is NCKU''s own DSpace, confirmed live and self-identifying as "Powered By DSPACE, MIT" Version 7.0 during one of only three responsive windows in roughly thirty probes on 2026-09-01 — the host refuses TCP the rest of the time. No OAI-PMH or REST interface survived probing: /oai/request?verb=Identify returns a genuine 404 and every other candidate path fell inside a refusal window, so the 2026-06 profile''s DSpace REST and OAI-PMH claims stay unverified. NCKU''s Shibboleth identity provider resolves in DNS at idp.ncku.edu.tw but its ports do not answer from outside Taiwan, and Taiwan has no federation in eduGAIN, so the IdP is named as an unverified lead rather than credited as a surface. NCKU registers no DOI prefix with either DataCite or Crossref. There is no central developer portal, no API key program and no institution-authored OpenAPI anywhere on the ncku.edu.tw estate.'
finops:
- has_sources: true
  method: derived
  name: National Cheng Kung University Finops
  primary_unit: ''
  service_category: Education
  slug: ncku-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ncku.png
json_schemas:
- name: Activity
  property_count: 3
  slug: ncku-activity
- name: ApiKeyCreated
  property_count: 1
  slug: ncku-api-key-created
- name: ApiKey
  property_count: 4
  slug: ncku-api-key
- name: certificate
  property_count: 0
  slug: ncku-certificate
- name: ClientPrefix
  property_count: 4
  slug: ncku-client-prefix
- name: Client
  property_count: 4
  slug: ncku-client
- name: client-type
  property_count: 0
  slug: ncku-client-type
- name: DoiDetailItem
  property_count: 1
  slug: ncku-doi-detail-item
- name: DoiListItem
  property_count: 4
  slug: ncku-doi-list-item
- name: Event
  property_count: 3
  slug: ncku-event
- name: Links
  property_count: 2
  slug: ncku-links
- name: MetaArray
  property_count: 0
  slug: ncku-meta-array
- name: MetaCore
  property_count: 3
  slug: ncku-meta-core
- name: Prefix
  property_count: 4
  slug: ncku-prefix
- name: ProviderPrefix
  property_count: 4
  slug: ncku-provider-prefix
- name: Provider
  property_count: 4
  slug: ncku-provider
- name: Report
  property_count: 4
  slug: ncku-report
- name: RepositoryResponse
  property_count: 3
  slug: ncku-repository-response
- name: repositoryType
  property_count: 0
  slug: ncku-repository-type
- name: subject
  property_count: 6
  slug: ncku-subject
- name: TotalsObject
  property_count: 5
  slug: ncku-totals-object
jsonld:
- class_count: 24
  name: Ncku Context
  property_count: 0
  slug: ncku-context
layout: provider
modified: '2026-09-01'
name: National Cheng Kung University
nav: Providers
network: true
overview: 'National Cheng Kung University publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Activities API, Client Prefixes API, Clients API, and 17 more. Tagged areas include University, Higher Education, Education, Taiwan, and Asia.


  The National Cheng Kung University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  National Cheng Kung University''s developer surface includes documentation, authentication, and 28 more developer resources.'
plans:
- name: National Cheng Kung University Plans Pricing
  plan_count: 2
  slug: ncku-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: National Cheng Kung University Rate Limits
  slug: ncku-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: National Cheng Kung University API Rules
  rule_count: 61
  severity_counts:
    error: 44
    hint: 0
    info: 9
    warn: 8
  slug: ncku-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.4
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.58
  coverage:
    artifact_dirs: 30
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 22.7
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ncku/ncku-2026-06-20T190150.png
security:
- kind: authentication
  name: National Cheng Kung University Authentication
  slug: ncku-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: National Cheng Kung University Domain Security
  slug: ncku-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ncku-create-doi-with-metadata-and-media
  slug: ncku-create-doi-with-metadata-and-media
  url: https://artifacts.apis.io/ncku/skills/ncku-create-doi-with-metadata-and-media.md
slug: ncku
tags:
- University
- Higher Education
- Education
- Taiwan
- Asia
- Public Research University
- Open Data
- CKAN
- Research Data
- Library
- Course Catalog
- Institutional Repository
website: https://web.ncku.edu.tw/
---
