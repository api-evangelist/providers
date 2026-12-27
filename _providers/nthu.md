---
access_model:
  confidence: high
  label: Free · public and keyless on the tenant data API, application-gated on the institution's own OAuth service
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  - https://oauth.ccxp.nthu.edu.tw/v1.1/doc/
  trial: false
  try_now: true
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: National Tsing Hua University Agentic Access
  operation_count: 27
  slug: nthu-agentic-access
  summary_line: 27 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.nthusa.tw
  baseurl_source: declared
  description: A live, keyless, MIT-licensed FastAPI service publishing 22 paths over NTHU campus data — announcements by unit, campus bus routes and schedules, the course catalog and course search, department direc
  name: NTHU Data API
  slug: nthu-data-api
- description: NTHU's institutional research repository and researcher-profile portal, running on Ex Libris Esploro. The former institutional repository host nthur.lib.nthu.edu.tw now redirects here. An OAI-PMH serv
  name: NTHU Research Portal (Esploro tenant)
  slug: nthu-research-portal
- description: 'NTHU Library''s discovery service on Ex Libris Primo VE. Notable for what it reveals rather than what it offers: its sign-in link declares authenticationProfile=NTHU_SAML and auth=SAML, which is the on'
  name: NTHU Library Discovery (Primo VE tenant)
  slug: nthu-library-discovery
- baseURL: https://oauth.ccxp.nthu.edu.tw/v1.1
  baseurl_source: contract
  description: Authorization-code flow against NTHU Academic Information System accounts.
  name: National Tsing Hua University O Auth API
  slug: nthu-oauth-api
artifact_total: 45
collections:
- collection_type: open
  name: NTHU Data Announcements API
  slug: open-nthu-announcements-api
- collection_type: open
  name: NTHU Data Announcements Buses API
  slug: open-nthu-buses-api
- collection_type: open
  name: NTHU Data Announcements Courses API
  slug: open-nthu-courses-api
- collection_type: open
  name: NTHU Data Announcements Departments API
  slug: open-nthu-departments-api
- collection_type: open
  name: NTHU Data Announcements Dining API
  slug: open-nthu-dining-api
- collection_type: open
  name: NTHU Data Announcements Energy API
  slug: open-nthu-energy-api
- collection_type: open
  name: NTHU Data Announcements Libraries API
  slug: open-nthu-libraries-api
- collection_type: open
  name: NTHU Data Announcements Locations API
  slug: open-nthu-locations-api
- collection_type: open
  name: NTHU Data Announcements Newsletters API
  slug: open-nthu-newsletters-api
common:
- group: operate
  href: https://artifacts.apis.io/nthu/lifecycle/nthu-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nthu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nthu/rules/nthu-rules.yml
  title: ''
  type: Spectral
  url: rules/nthu-rules.yml
- group: design
  href: https://artifacts.apis.io/nthu/rules/nthu-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/nthu-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/nthu/data-model/nthu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nthu-data-model.yml
- group: auth
  href: https://artifacts.apis.io/nthu/scopes/nthu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nthu-scopes.yml
- group: design
  href: https://artifacts.apis.io/nthu/errors/nthu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nthu-problem-types.yml
- group: other
  href: https://artifacts.apis.io/nthu/hosts/nthu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nthu-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.nthu.edu.tw/
- group: company
  title: English site
  type: Website
  url: https://nthu-en.site.nthu.edu.tw/
- group: docs
  title: NTHU Academic Information System OAuth interface manual
  type: Documentation
  url: https://oauth.ccxp.nthu.edu.tw/v1.1/doc/
- group: docs
  title: NTHU Data API interactive reference
  type: APIReference
  url: https://api.nthusa.tw/docs
- group: commercial
  title: NTHU Academic Information System OAuth Service Management Regulations
  type: TermsOfService
  url: https://law.site.nthu.edu.tw/p/406-1326-197509,r6923.php
- group: other
  title: NTHU Academic Information System OAuth 2.0 service
  type: IdentityFederation
  url: https://oauth.ccxp.nthu.edu.tw/
- group: other
  title: NTHU Research Portal (Ex Libris Esploro tenant)
  type: ResearchRepository
  url: https://scholars.nthu.edu.tw/esploro/
- group: build
  title: NTHU Library discovery (Ex Libris Primo VE tenant, vid 886UST_NTHU)
  type: LibraryCatalog
  url: https://nthu.primo.exlibrisgroup.com/discovery/search?vid=886UST_NTHU
- group: learn
  title: NTHU Curriculum Division
  type: CourseCatalog
  url: https://curricul.site.nthu.edu.tw/
- group: other
  title: NTHU generative AI ethics statement for course syllabi
  type: AIPolicy
  url: https://curricul.site.nthu.edu.tw/p/404-1208-248357.php?Lang=zh-tw
- group: other
  title: Guidelines for AI collaboration, co-learning and literacy in higher education (PDF)
  type: AIPolicy
  url: https://ctld.site.nthu.edu.tw/p/450-1217-253458,c0.php?Lang=zh-tw
- group: operate
  title: NTHU Computer and Communication Center
  type: Support
  url: https://ccc.site.nthu.edu.tw/
- group: operate
  title: NTHU Network Systems Division — CCXP portal login integration notes
  type: Support
  url: https://net.nthu.edu.tw/netsys/service:portal:login_from_ccxp
- group: build
  title: NTHU Student Association
  type: GitHub
  url: https://github.com/NTHU-SA
- group: build
  title: NTHUMods student developer organisation
  type: GitHub
  url: https://github.com/nthumodifications
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/national-tsing-hua-university/
- group: commercial
  title: MIT (NTHU Data API, NTHU-SA)
  type: License
  url: https://github.com/NTHU-SA/NTHU-Data-API/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/nthu/authentication/nthu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nthu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nthu/scopes/nthu-scopes.yml
  title: ''
  type: Scopes
  url: scopes/nthu-scopes.yml
- group: design
  href: https://artifacts.apis.io/nthu/lifecycle/nthu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nthu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nthu/conformance/nthu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nthu-conformance.yml
- group: other
  href: https://artifacts.apis.io/nthu/capabilities/nthu-capability-edges.yml
  title: National Tsing Hua University Business Capability Map
  type: CapabilityMap
  url: capabilities/nthu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nthu/agentic-access/nthu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nthu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nthu/security/nthu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nthu-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nthu/plans/nthu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nthu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nthu/rate-limits/nthu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nthu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nthu/finops/nthu-finops.yml
  title: ''
  type: FinOps
  url: finops/nthu-finops.yml
- group: other
  href: https://artifacts.apis.io/nthu/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/nthu/eligibility/nthu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nthu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nthu/ai-preferences/nthu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nthu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nthu/data-license/nthu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nthu-data-license.yml
created: '2026-06-03'
description: 'National Tsing Hua University (NTHU) is a national public research university in Hsinchu, Taiwan, founded in Beijing in 1911 and re-established in Taiwan in 1956. It has no central developer portal, no API catalog and no institution-wide API program, and this profile is deliberately small because the honest footprint is small. It does, however, hold something most of this cohort does not: one genuinely institution-operated, institution-governed API. NTHU''s Computer and Communication Center runs an OAuth 2.0 authorization and identity service at oauth.ccxp.nthu.edu.tw, fronting the Academic Information System (CCXP), documented by the university in its own interface manual, governed by a regulation passed by the Computer and Communication Committee in December 2020, and carrying a published scheduled repeal date of 2027-07-31. It is not self-service — a request needs a unit head''s signature, Computer and Communication Center review, and sign-off from every unit that owns a
  requested data field — but it is NTHU''s own engineering on NTHU''s own host. Everything else programmable that carries NTHU''s name is operated by someone else. The widely cited NTHU Data API, a live FastAPI service with an OpenAPI 3.1.0 description and 22 keyless public paths over campus announcements, buses, courses, departments, dining, energy, library spaces, locations and newsletters, is built and hosted by the NTHU Student Association on nthusa.tw, not by the university on nthu.edu.tw. The research portal at scholars.nthu.edu.tw is an Ex Libris Esploro tenant, and the library discovery service is an Ex Libris Primo VE tenant shared through the University System of Taiwan consortium. Those are real institutional facts and they are recorded as tenant relationships, but they are not NTHU''s contracts and are not scored as such.'
examples:
- key_count: 4
  name: National Tsing Hua University Getbusroutedata Example
  slug: nthu-getBusRouteData-example
- key_count: 4
  name: National Tsing Hua University Searchcoursesbycondition_Request Example
  slug: nthu-searchCoursesByCondition_request-example
finops:
- has_sources: true
  method: generated
  name: National Tsing Hua University Finops
  primary_unit: ''
  service_category: Education
  slug: nthu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nthu.png
json_schemas:
- name: AnnouncementDetail
  property_count: 5
  slug: nthu-announcement-detail
- name: AnnouncementDetail
  property_count: 5
  slug: nthu-announcement
- name: BusSchedule
  property_count: 5
  slug: nthu-bus-schedule
- name: BusInfo
  property_count: 4
  slug: nthu-bus
- name: BusStopsQueryResult
  property_count: 5
  slug: nthu-bus-stops-query-result
- name: CourseData
  property_count: 19
  slug: nthu-course-data
- name: CourseData
  property_count: 19
  slug: nthu-course
- name: Department
  property_count: 4
  slug: nthu-department
- name: DiningRestaurant
  property_count: 6
  slug: nthu-dining-restaurant
- name: EnergyElectricityInfo
  property_count: 5
  slug: nthu-energy
- name: IdentityResource
  property_count: 9
  slug: nthu-identity-resource
- name: LibraryRssItem
  property_count: 8
  slug: nthu-library-rss-item
- name: LibrarySpace
  property_count: 5
  slug: nthu-library-space
- name: LocationDetail
  property_count: 3
  slug: nthu-location
- name: TokenResponse
  property_count: 5
  slug: nthu-token-response
json_structures:
- name: National Tsing Hua University Bus Structure
  property_count: 4
  slug: nthu-bus-structure
- name: National Tsing Hua University Course Structure
  property_count: 7
  slug: nthu-course-structure
- name: National Tsing Hua University Energy Structure
  property_count: 5
  slug: nthu-energy-structure
- name: National Tsing Hua University Library Space Structure
  property_count: 5
  slug: nthu-library-space-structure
- name: National Tsing Hua University Location Structure
  property_count: 3
  slug: nthu-location-structure
jsonld:
- class_count: 20
  name: Nthu Context
  property_count: 12
  slug: nthu-context
layout: provider
modified: '2026-09-16'
name: National Tsing Hua University
nav: Providers
network: true
overview: 'National Tsing Hua University publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including NTHU Data API, O Auth API, and 2 more. Tagged areas include Education, Higher Education, University, Taiwan, and Public Research University.


  The National Tsing Hua University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  National Tsing Hua University''s developer surface includes documentation, API reference, support, GitHub presence, authentication, and 33 more developer resources.'
plans:
- name: National Tsing Hua University Plans Pricing
  plan_count: 2
  slug: nthu-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: National Tsing Hua University Rate Limits
  slug: nthu-rate-limits
rules:
- authorship: derived
  effective_rule_count: 5
  extends: []
  name: National Tsing Hua University — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: nthu-jsonschema-spectral-rules
- authorship: derived
  effective_rule_count: 5
  extends: []
  name: National Tsing Hua University API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 2
    info: 0
    warn: 2
  slug: nthu-rules
scopes:
- name: National Tsing Hua University Scopes
  scope_count: 6
  slug: nthu-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 18.4
      score: 24.3
      weight: 0.15
    - against: base
      contribution: -1.07
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.82
  coverage:
    artifact_dirs: 32
    catalog_earned: 65.5
    catalog_earned_first_party: 0.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 61.4
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 25.0
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 10.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nthu/nthu-2026-06-20T190502.png
security:
- kind: authentication
  name: National Tsing Hua University Authentication
  slug: nthu-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: National Tsing Hua University Domain Security
  slug: nthu-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: nthu
tags:
- Education
- Higher Education
- University
- Taiwan
- Public Research University
- Identity
- Authentication
- Open Data
- Campus
- Course Catalog
- Research Repository
- Library
- Identity Federation
website: https://www.nthu.edu.tw/
---
