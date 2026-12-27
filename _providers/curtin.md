---
access_model:
  confidence: high
  label: Free · no registration
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 18.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A Shibboleth SAML 2.0 service provider that Curtin Library runs on its own Kubernetes cluster, serving its entity metadata unauthenticated as application/samlmetadata+xml at the standard Shibboleth.ss
  name: Curtin Library Shibboleth Service Provider
  slug: identity-sp
- description: Curtin's SAML 2.0 Identity Provider, entityID https://idpp1.curtin.edu.au/idp/shibboleth, registered in the Australian Access Federation and reachable through eduGAIN. It serves its own entity metadat
  name: Curtin University SAML Identity Provider (AAF Managed IdP)
  slug: identity-idp
- description: Curtin's internal data catalog, dashboard and file-search platform — a Remix single-page application at data.curtin.edu.au calling a Curtin-operated AWS API Gateway at /prod/AMP/Catalogs and /prod/AMP
  name: Curtin Data Platform (AMP)
  slug: data-platform
- description: 'Curtin''s institutional research repository, formerly espace on Ex Libris, now running on Figshare at curate.curtin.edu.au. The data, the theses, the DOIs and the tenant are Curtin''s; the platform and '
  name: Curtin Curate Research Repository (Figshare tenant)
  slug: curate
- description: Curtin University is a DataCite member organisation and had minted 3,243 DOIs under its provider at time of probing, across two registered repositories — `ardcx.curtin`, the Curtin University Research
  name: Curtin University DOI Registration (DataCite)
  slug: datacite
- description: Curtin Library's discovery layer, running on Ex Libris Primo over Alma. The collection and the holdings are Curtin's; the platform, its APIs and its contracts are Ex Libris's and are not saved here. R
  name: Curtin Library Discovery (Ex Libris Primo/Alma tenant)
  slug: catalogue
- description: Curtin's learning management system, a Blackboard Learn tenant fronted by Curtin's own PingAM SAML identity provider at id.curtin.edu.au. Any LTI, Caliper or QTI conformance here is Blackboard's produ
  name: Curtin Blackboard Learn (tenant)
  slug: lms
- description: Curtin contributes research data collection records to Research Data Australia, the national registry run by the Australian Research Data Commons. The records are Curtin's; the registry, its harvestin
  name: Curtin Research Data in Research Data Australia (ARDC)
  slug: researchdata
- description: 'The public WordPress REST API (wp-json) of the Curtin University website at www.curtin.edu.au: the route index of the site''s content management system, catalogued as one site surface rather than as se'
  name: Curtin University Website (WordPress REST)
  slug: curtin-edu-au-website-wordpress-rest
- baseURL: https://auth.lis.curtin.edu.au/Shibboleth.sso
  baseurl_source: declared
  conformant_ops: 2
  description: The Countries API from Curtin University — 2 operation(s) for countries.
  name: Curtin University Countries API
  slug: curtin-countries-api
- baseURL: https://auth.lis.curtin.edu.au/Shibboleth.sso
  baseurl_source: declared
  conformant_ops: 1
  description: The Institutions API from Curtin University — 2 operation(s) for institutions.
  name: Curtin University Institutions API
  slug: curtin-institutions-api
- baseURL: https://auth.lis.curtin.edu.au/Shibboleth.sso
  baseurl_source: declared
  description: The Search API from Curtin University — 4 operation(s) for search.
  name: Curtin University Search API
  slug: curtin-search-api
artifact_total: 26
common:
- group: company
  title: ''
  type: Website
  url: https://www.curtin.edu.au/
- group: company
  title: ''
  type: Website
  url: https://open.coki.ac/
- group: docs
  title: ''
  type: APIReference
  url: https://www.curtin.edu.au/wp-json/
- group: other
  title: ''
  type: OpenData
  url: https://data.curtin.edu.au/
- group: other
  title: ''
  type: ResearchRepository
  url: https://curate.curtin.edu.au/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://catalogue.curtin.edu.au/discovery/search?vid=61CUR_INST:CUR_ALMA
- group: learn
  title: ''
  type: CourseCatalog
  url: https://handbook.curtin.edu.au/
- group: other
  title: ''
  type: IdentityFederation
  url: https://auth.lis.curtin.edu.au/Shibboleth.sso/Metadata
- group: other
  title: ''
  type: IdentityFederation
  url: https://idpp1.curtin.edu.au/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://datascience.curtin.edu.au/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.curtin.edu.au/about/values-vision-strategy/artificial-intelligence/
- group: build
  title: ''
  type: AITooling
  url: https://www.curtin.edu.au/students/essentials/rights/academic-integrity/gen-ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CurtinIDS
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Curtin-Open-Knowledge-Initiative
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/The-Academic-Observatory
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.curtin.edu.au/disclaimer-of-liability/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.curtin.edu.au/about/governance/privacy/
- group: commercial
  title: ''
  type: License
  url: https://www.curtin.edu.au/copyright-statement/
- group: operate
  title: ''
  type: Support
  url: https://www.curtin.edu.au/about/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.curtin.edu.au/news/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/curtin-university/
- group: design
  href: https://artifacts.apis.io/curtin/conformance/curtin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curtin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/curtin/authentication/curtin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curtin-authentication.yml
- group: design
  href: https://artifacts.apis.io/curtin/errors/curtin-errors.yml
  title: ''
  type: Errors
  url: errors/curtin-errors.yml
- group: design
  href: https://artifacts.apis.io/curtin/lifecycle/curtin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/curtin-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/curtin/security/curtin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curtin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/curtin/plans/curtin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curtin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/curtin/rate-limits/curtin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/curtin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/curtin/finops/curtin-finops.yml
  title: ''
  type: FinOps
  url: finops/curtin-finops.yml
- group: other
  href: https://artifacts.apis.io/curtin/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/curtin/terms/curtin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curtin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curtin/privacy/curtin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curtin-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/curtin/data-license/curtin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/curtin-data-license.yml
created: '2026-06-03'
description: 'Curtin University is a public research university in Perth, Western Australia, and the largest university in the state. Its programmable footprint is small, real, and almost entirely unadvertised: Curtin operates no developer portal, publishes no OpenAPI, and issues no API keys, yet three institution-operated surfaces answer unauthenticated requests today. The first is `mimas/v1`, the bespoke REST namespace registered by Curtin''s own WordPress theme on www.curtin.edu.au, whose `search/elastic` endpoint is a keyless proxy onto Curtin''s Elasticsearch cluster indexing `curtin-learning-offerings-prod-*` — the university''s course and unit catalog. The second is the Curtin Open Knowledge Initiative''s open-access analytics API at api.coki.ac, which serves CORS-open JSON for 60,562 institutions and every country with a 26-year time series, and is the most substantial API Curtin engineers itself. The third is identity: Curtin Library runs a Shibboleth SAML 2.0 service provider on
  its own Kubernetes cluster, registered in the Australian Access Federation and therefore eduGAIN, serving its entity metadata publicly. Curtin''s matching Identity Provider carries a curtin.edu.au hostname but CNAMEs into AAF''s managed IdP service, so it is recorded as a tenant, a distinction only DNS resolution reveals. Beyond those, Curtin is a buyer rather than a producer. The research repository at curate.curtin.edu.au is a Figshare tenant — espace.curtin.edu.au, which this profile previously described as an Ex Libris Primo/Esploro repository, now hard-redirects there. Library discovery is an Ex Libris Primo/Alma tenant, the LMS is a Blackboard tenant, and the service desk is ServiceNow. Those relationships are recorded here as tenant surfaces because they are genuine institutional facts; the contracts behind them belong to the vendors and are deliberately not saved under Curtin''s name.'
examples:
- key_count: 2
  name: Curtin University Coki Institution 02N415Q13
  slug: curtin-coki-institution-02n415q13
- key_count: 2
  name: Curtin University Coki Search Curtin
  slug: curtin-coki-search-curtin
- key_count: 2
  name: Curtin University Web Global Menu
  slug: curtin-web-global-menu
- key_count: 3
  name: Curtin University Web Header 403
  slug: curtin-web-header-403
- key_count: 2
  name: Curtin University Web Search Elastic Engineering
  slug: curtin-web-search-elastic-engineering
finops:
- has_sources: true
  method: generated
  name: Curtin University Finops
  primary_unit: ''
  service_category: Education
  slug: curtin-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/curtin.png
json_schemas:
- name: COKI Entity
  property_count: 20
  slug: curtin-coki-entity
- name: Curtin Web Search Response (mimas/v1)
  property_count: 0
  slug: curtin-web-search
jsonld:
- class_count: 10
  name: Curtin Context
  property_count: 2
  slug: curtin-context
layout: provider
modified: '2026-08-30'
name: Curtin University
nav: Providers
network: true
overview: 'Curtin University publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Countries API, Institutions API, Search API, and 9 more. Tagged areas include University, Higher Education, Education, Research, and Open Access.


  The Curtin University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Curtin University''s developer surface includes API reference, support, engineering blog, authentication, and 29 more developer resources.'
plans:
- name: Curtin University Plans Pricing
  plan_count: 2
  slug: curtin-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Curtin University Rate Limits
  slug: curtin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Curtin University API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: curtin-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    base: 27.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.73
  coverage:
    artifact_dirs: 22
    catalog_earned: 43.5
    catalog_earned_first_party: 0.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 25.9
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 27.7
  provenance:
    conformance: unknown
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/curtin/curtin-2026-06-20T175346.png
security:
- kind: authentication
  name: Curtin University Authentication
  slug: curtin-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Curtin University Domain Security
  slug: curtin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: curtin
tags:
- University
- Higher Education
- Education
- Research
- Open Access
- Open Data
- Course Catalog
- Library
- Identity Federation
- Research Data
- Australia
- Western Australia
- Australian Technology Network
website: https://www.curtin.edu.au/
---
