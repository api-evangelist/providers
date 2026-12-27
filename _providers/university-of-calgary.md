---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: University of Calgary Agentic Access
  operation_count: 73
  slug: university-of-calgary-agentic-access
  summary_line: 73 operations · 28 acting
api_count: 2
apis:
- baseURL: https://api.phys.ucalgary.ca
  baseurl_source: declared
  description: Endpoints to utilize the Auroral Transport Model
  name: University of Calgary Auroral Transport Model (ATM) API
  slug: university-of-calgary-auroral-transport-model-atm-api
- baseURL: https://api.phys.ucalgary.ca
  baseurl_source: declared
  conformant_ops: 2
  description: Endpoints supporting data distribution
  name: University of Calgary Data Distribution API
  slug: university-of-calgary-data-distribution-api
- baseURL: https://api.phys.ucalgary.ca
  baseurl_source: declared
  conformant_ops: 3
  description: The HAPI 3.3 interface of the UCalgary Space Remote Sensing API — /hapi, /about, /capabilities, /catalog, /info and /data — serving ground-based instrument time series (NORSTAR riometers and related a
  name: University of Calgary SRS HAPI (Heliophysics API) Server
  slug: university-of-calgary-hapi-api
- baseURL: https://api.phys.ucalgary.ca
  baseurl_source: declared
  description: Endpoints for Scientist In The Loop (SITL) operations
  name: University of Calgary Operations - SITL API
  slug: university-of-calgary-operations-sitl-api
- baseURL: https://api.phys.ucalgary.ca
  baseurl_source: declared
  conformant_ops: 2
  description: Endpoints providing real-time data streams
  name: University of Calgary Real-Time Data API
  slug: university-of-calgary-real-time-data-api
- baseURL: https://api.phys.ucalgary.ca
  baseurl_source: declared
  description: Various helper endpoints
  name: University of Calgary Utilities API
  slug: university-of-calgary-utilities-api
- baseURL: https://api.aurorax.space
  baseurl_source: declared
  description: The WADL service-description endpoints exposed by the AuroraX API.
  name: University of Calgary AuroraX Application.wadl API
  slug: university-of-calgary-application-wadl-api
- baseURL: https://api.aurorax.space
  baseurl_source: declared
  description: Authenticate via email and password to get an Access Token. Use your API Key if you are building software without user interaction to run against the API.
  name: University of Calgary AuroraX Authenticate API
  slug: university-of-calgary-authenticate-api
- baseURL: https://api.aurorax.space
  baseurl_source: declared
  conformant_ops: 2
  description: Retrieve information about data in the database
  name: University of Calgary AuroraX Availability API
  slug: university-of-calgary-availability-api
- baseURL: https://api.aurorax.space
  baseurl_source: declared
  description: Search for conjunctions between multiple sets of data sources
  name: University of Calgary AuroraX Conjunction Search API
  slug: university-of-calgary-conjunction-search-api
- baseURL: https://api.aurorax.space
  baseurl_source: declared
  description: Search for data products
  name: University of Calgary AuroraX Data Products Search API
  slug: university-of-calgary-data-products-search-api
- baseURL: https://api.aurorax.space
  baseurl_source: declared
  conformant_ops: 1
  description: Interact with data sources
  name: University of Calgary AuroraX Data Sources API
  slug: university-of-calgary-data-sources-api
- baseURL: https://api.aurorax.space
  baseurl_source: declared
  description: Search ephemeris records
  name: University of Calgary AuroraX Ephemeris Search API
  slug: university-of-calgary-ephemeris-search-api
- baseURL: https://api.aurorax.space
  baseurl_source: declared
  description: Operations relating to managing ephemeris and data products data
  name: University of Calgary AuroraX Manage Data API
  slug: university-of-calgary-manage-data-api
- baseURL: https://api.aurorax.space
  baseurl_source: declared
  description: Various utilities
  name: University of Calgary AuroraX Utils API
  slug: university-of-calgary-utils-api
- description: The university's own Open Journal Systems 3.4.0.10 installation, hosting UCalgary scholarly journals and exposing a live OAI-PMH 2.0 harvesting endpoint under repositoryName "University of Calgary Jou
  name: University of Calgary Journal Hosting (OJS) OAI-PMH
  slug: journal-hosting-oai
- description: RCSWiki, the documentation platform for University of Calgary Advanced Research Computing, runs MediaWiki 1.43.3 on university infrastructure with the MediaWiki Action API openly reachable at /api.php
  name: University of Calgary Research Computing Services Wiki API
  slug: rcs-wiki-api
- description: PRISM is the University of Calgary's institutional repository — the university's content, the university's DOIs, the university's open-access mandate — but it is no longer run by the university. It is
  name: PRISM Institutional Repository (DSpace on Scholaris)
  slug: prism-dspace
- description: 'The University of Calgary''s research-data collection is a Dataverse collection on Borealis, the national Canadian Dataverse repository operated by Scholars Portal. The data and the collection are the '
  name: PRISM Research Data Repository (Borealis Dataverse)
  slug: prism-dataverse
- description: The ucalgary.ca single-sign-on identity provider, run as a Microsoft Entra ID tenant. It publishes signed SAML 2.0 federation metadata and an OpenID Connect discovery document, both keyless and machin
  name: University of Calgary Identity Federation (SAML 2.0 / OpenID Connect)
  slug: identity-federation
artifact_total: 53
collections:
- collection_type: open
  name: AuroraX Application.wadl API
  slug: open-university-of-calgary-application-wadl-api
- collection_type: open
  name: AuroraX Application.wadl Auroral Transport Model (ATM) API
  slug: open-university-of-calgary-auroral-transport-model-atm-api
- collection_type: open
  name: AuroraX Application.wadl Authenticate API
  slug: open-university-of-calgary-authenticate-api
- collection_type: open
  name: AuroraX Application.wadl Availability API
  slug: open-university-of-calgary-availability-api
- collection_type: open
  name: AuroraX Application.wadl Conjunction Search API
  slug: open-university-of-calgary-conjunction-search-api
- collection_type: open
  name: AuroraX Application.wadl Data Distribution API
  slug: open-university-of-calgary-data-distribution-api
- collection_type: open
  name: AuroraX Application.wadl Data Products Search API
  slug: open-university-of-calgary-data-products-search-api
- collection_type: open
  name: AuroraX Application.wadl Data Sources API
  slug: open-university-of-calgary-data-sources-api
- collection_type: open
  name: AuroraX Application.wadl Ephemeris Search API
  slug: open-university-of-calgary-ephemeris-search-api
- collection_type: open
  name: AuroraX Application.wadl Manage Data API
  slug: open-university-of-calgary-manage-data-api
- collection_type: open
  name: AuroraX Application.wadl Operations - SITL API
  slug: open-university-of-calgary-operations-sitl-api
- collection_type: open
  name: AuroraX Application.wadl Real-Time Data API
  slug: open-university-of-calgary-real-time-data-api
- collection_type: open
  name: AuroraX Application.wadl Utilities API
  slug: open-university-of-calgary-utilities-api
- collection_type: open
  name: AuroraX Application.wadl Utils API
  slug: open-university-of-calgary-utils-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.ucalgary.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://libguides.ucalgary.ca/apis
- group: docs
  title: ''
  type: APIReference
  url: https://api.phys.ucalgary.ca/docs
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ucalgary
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aurorax-space
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/school/ucalgary/
- group: company
  title: ''
  type: Blog
  url: https://www.ucalgary.ca/news/rss.xml
- group: operate
  title: ''
  type: Support
  url: https://ucalgary.service-now.com/it
- group: other
  title: ''
  type: ResearchRepository
  url: https://prism.ucalgary.ca/
- group: other
  title: ''
  type: ResearchRepository
  url: https://borealisdata.ca/dataverse/calgary
- group: other
  title: ''
  type: OpenData
  url: https://data.phys.ucalgary.ca/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://library.ucalgary.ca/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://calendar.ucalgary.ca/
- group: other
  title: ''
  type: IdentityFederation
  url: https://login.microsoftonline.com/c609a0ec-a5e3-4631-9686-192280bd9151/federationmetadata/2007-06/federationmetadata.xml
- group: other
  title: ''
  type: ResearchComputing
  url: https://rcs.ucalgary.ca/Main_Page
- group: other
  title: ''
  type: AIPolicy
  url: https://grad.ucalgary.ca/current-students/important-resources-and-supports/graduate-ai-guidelines
- group: build
  title: ''
  type: AITooling
  url: https://ai.ucalgary.ca/
- group: agent
  href: https://artifacts.apis.io/university-of-calgary/agentic-access/university-of-calgary-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-calgary-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/university-of-calgary/conformance/university-of-calgary-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-calgary-conformance.yml
- group: auth
  href: https://artifacts.apis.io/university-of-calgary/security/university-of-calgary-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/university-of-calgary-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/university-of-calgary/security/university-of-calgary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-calgary-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/university-of-calgary/authentication/university-of-calgary-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-calgary-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-calgary/plans/university-of-calgary-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-calgary-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-calgary/rate-limits/university-of-calgary-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-calgary-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-calgary/finops/university-of-calgary-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-calgary-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-calgary/review.yml
  title: ''
  type: Review
  url: review.yml
- group: design
  href: https://artifacts.apis.io/university-of-calgary/vocabulary/university-of-calgary-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-calgary-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-calgary/rules/university-of-calgary-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-calgary-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-calgary/json-ld/university-of-calgary-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-calgary-context.jsonld
created: '2026-06-03'
description: 'The University of Calgary is a public research university in Calgary, Alberta and a member of the U15 group of Canadian research universities. It operates no central developer portal and no campus-wide API programme; what it does operate is a small number of genuinely institution-run scientific and scholarly surfaces, and a larger number of vendor-platform tenancies that carry the university''s name. The real institution-operated APIs both belong to the Space Remote Sensing group in the Department of Physics and Astronomy: the UCalgary Space Remote Sensing API at api.phys.ucalgary.ca, which self-publishes an OpenAPI 3.1 document and includes a conformant HAPI 3.3 Heliophysics time-series server, and the AuroraX auroral-science API at api.aurorax.space, which runs on the same University of Calgary netblock. Alongside them the university runs its own Open Journal Systems installation with a live OAI-PMH endpoint and a keyless MediaWiki Action API for Research Computing Services
  documentation. Everything else is a tenancy: PRISM, the institutional repository, is a DSpace tenant on the consortial Scholaris service; the research-data collection is a Dataverse collection on Borealis; the academic calendar is on Coursedog; the identity federation is a Microsoft Entra ID tenant. There is no course-catalog, transit, dining or campus-life API, and www.ucalgary.ca serves a soft 404 on every unknown path, so link presence there is never evidence.'
examples:
- key_count: 11
  name: University of Calgary Datasets Example
  slug: university-of-calgary-datasets-example
- key_count: 6
  name: University of Calgary Hapi About Example
  slug: university-of-calgary-hapi-about-example
- key_count: 4
  name: University of Calgary Hapi Capabilities Example
  slug: university-of-calgary-hapi-capabilities-example
- key_count: 3
  name: University of Calgary Hapi Catalog Example
  slug: university-of-calgary-hapi-catalog-example
finops:
- has_sources: true
  method: generated
  name: University of Calgary Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-calgary-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-calgary.png
json_schemas:
- name: DataSource
  property_count: 6
  slug: university-of-calgary-data-source
- name: Dataset
  property_count: 11
  slug: university-of-calgary-dataset
- name: Observatory
  property_count: 4
  slug: university-of-calgary-observatory
json_structures:
- name: University of Calgary Data Source Structure
  property_count: 6
  slug: university-of-calgary-data-source-structure
- name: University of Calgary Dataset Structure
  property_count: 10
  slug: university-of-calgary-dataset-structure
jsonld:
- class_count: 23
  name: University Of Calgary Context
  property_count: 2
  slug: university-of-calgary-context
layout: provider
modified: '2026-08-30'
name: University of Calgary
nav: Providers
network: true
overview: 'University of Calgary publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Auroral Transport Model (ATM) API, Data Distribution API, SRS HAPI (Heliophysics API) Server, and 17 more. Tagged areas include Education, Higher Education, University, Public Research University, and Canada.


  The University of Calgary catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of Calgary''s developer surface includes documentation, API reference, GitHub presence, engineering blog, support, authentication, and 23 more developer resources.'
plans:
- name: University of Calgary Plans Pricing
  plan_count: 2
  slug: university-of-calgary-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: University of Calgary Rate Limits
  slug: university-of-calgary-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: University of Calgary — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: university-of-calgary-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 6
  extends: []
  name: University of Calgary API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 3
  slug: university-of-calgary-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 18.4
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 28.0
    contract_quality: 59.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/university-of-calgary/university-of-calgary-2026-06-20T200144.png
security:
- kind: authentication
  name: University of Calgary Authentication
  slug: university-of-calgary-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: University of Calgary Domain Security
  slug: university-of-calgary-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: University of Calgary Vulnerability Disclosure
  slug: university-of-calgary-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: university-of-calgary
tags:
- Education
- Higher Education
- University
- Public Research University
- Canada
- Alberta
- U15
- Research
- Research Data
- Open Access
- Repository
- OAI-PMH
- Identity Federation
- Research Computing
- Space Physics
- Heliophysics
- Open Data
website: https://www.ucalgary.ca/
---
