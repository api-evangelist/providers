---
access_model:
  confidence: high
  label: Free · anonymous open read, no registration
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
  - probed
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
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
    pagination_ratio: partial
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: University of Lausanne Agentic Access
  operation_count: 8
  slug: university-of-lausanne-agentic-access
  summary_line: 8 operations
api_count: 8
apis:
- baseURL: https://spica.unil.ch
  baseurl_source: declared
  conformant_ops: 1
  description: The SPICA single-cell / spatial atlas project listing, on UNIL's own host spica.unil.ch. Anonymous open read, confirmed 200 on 2026-09-01. SPICA is UNIL-built and UNIL-run; the host, the application a
  name: SPICA Atlas Projects.json API
  slug: university-of-lausanne-projects-json-api
- baseURL: https://spica.unil.ch
  baseurl_source: declared
  conformant_ops: 1
  description: 'SPICA project query and archive download on UNIL''s own host: filter by reference atlas (ref_id), free-text search across metadata and paginate. /projects/query.json confirmed 200 anonymously on 2026-0'
  name: SPICA Atlas Projects API
  slug: university-of-lausanne-projects-api
- baseURL: https://api.unil.ch/iris/server/api
  baseurl_source: declared
  conformant_ops: 3
  description: Community and collection resources of IRIS, UNIL's institutional research information system and open-access repository, served from UNIL's own host api.unil.ch behind a Kong gateway. /core/communitie
  name: IRIS Repository Core API (DSpace REST)
  slug: university-of-lausanne-core-api
- baseURL: https://api.unil.ch/iris/server/api
  baseurl_source: declared
  conformant_ops: 1
  description: DSpace Discovery search across everything indexed in IRIS. Confirmed anonymous 200 on 2026-09-01, reporting a last page of 253,798 at size=1, i.e. 253,799 indexed objects. This matters because /core/i
  name: IRIS Repository Discover API (DSpace Discovery)
  slug: university-of-lausanne-discover-api
- baseURL: https://api.unil.ch/iris/server/api
  baseurl_source: declared
  description: The IRIS DSpace REST root document, exposing version metadata and a HAL hypermedia catalogue of 92 link relations. On 2026-09-01 it reported irisVersion 1.3.13 and irisRole "follower" — drifted from t
  name: IRIS Repository API root (DSpace REST)
  slug: university-of-lausanne-iris-repository-dspace-rest-api-api
- description: UNIL's own Shibboleth identity provider, entityID https://aai.unil.ch/idp/shibboleth, carrying an IDPSSODescriptor with OrganizationName "unil.ch", OrganizationDisplayName "Université de Lausanne" and
  name: UNIL Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: unil-shibboleth-idp
- description: UNIL's membership of the DataCite DOI registry, not DataCite's contract. api.datacite.org/clients?query=unil returns client PWKB.PGDJAM, name "Old DOIs Unil", clientType repository, created 2025-12-12
  name: DataCite repository registration (UNIL data service)
  slug: datacite-repository-registration
- description: UNIL's entry in the Research Organization Registry, https://ror.org/019whta54, established 1537, domain unil.ch, cross-walked to Fundref 501100006390, GRID grid.9851.5, ISNI 0000 0001 2165 4204 and Wi
  name: ROR organisation registration
  slug: ror-registration
artifact_total: 35
collections:
- collection_type: open
  name: IRIS Repository (DSpace REST API) Core API
  slug: open-university-of-lausanne-core-api
- collection_type: open
  name: IRIS Repository (DSpace REST API) Core IRIS Repository (DSpace REST API) API
  slug: open-university-of-lausanne-iris-repository-dspace-rest-api-api
- collection_type: open
  name: IRIS Repository (DSpace REST API) Core Projects API
  slug: open-university-of-lausanne-projects-api
- collection_type: open
  name: IRIS Repository (DSpace REST API) Core Projects.json API
  slug: open-university-of-lausanne-projects-json-api
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unil.ch/
- group: design
  href: https://artifacts.apis.io/university-of-lausanne/rules/university-of-lausanne-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-lausanne-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-lausanne/rules/university-of-lausanne-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-lausanne-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-lausanne/json-ld/university-of-lausanne-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-lausanne-context.jsonld
- group: design
  href: https://artifacts.apis.io/university-of-lausanne/data-model/university-of-lausanne-data-model.yml
  title: ''
  type: DataModel
  url: data-model/university-of-lausanne-data-model.yml
- group: auth
  href: https://artifacts.apis.io/university-of-lausanne/security/university-of-lausanne-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/university-of-lausanne-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/university-of-lausanne/errors/university-of-lausanne-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/university-of-lausanne-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/university-of-lausanne/well-known/university-of-lausanne-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-lausanne-security.txt
- group: agent
  href: https://artifacts.apis.io/university-of-lausanne/well-known/university-of-lausanne-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/university-of-lausanne-well-known.yml
- group: other
  href: https://artifacts.apis.io/university-of-lausanne/hosts/university-of-lausanne-hosts.yml
  title: ''
  type: Hosts
  url: hosts/university-of-lausanne-hosts.yml
- group: build
  href: https://artifacts.apis.io/university-of-lausanne/integrations/university-of-lausanne-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/university-of-lausanne-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/university-of-lausanne/vendors/university-of-lausanne-vendors.yml
  title: ''
  type: Vendors
  url: vendors/university-of-lausanne-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.unil.ch/news/fr/1796636446124
- group: auth
  href: https://artifacts.apis.io/university-of-lausanne/security/university-of-lausanne-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/university-of-lausanne-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.unil.ch
- group: docs
  title: ''
  type: Documentation
  url: https://spica.unil.ch/home/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.unil.ch/iris/server/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openscienceunil
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-lausanne/
- group: company
  title: ''
  type: Blog
  url: https://news.unil.ch/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unil.ch/unil/en/home/termes/conditions/protection-des-donnees.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unil.ch/unil/en/home/termes/conditions/informations-legales.html
- group: operate
  title: ''
  type: Support
  url: https://www.unil.ch/ci/en/home/menuinst/catalogue-de-services/support-et-formation/help-desk.html
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.unil.ch/.well-known/security.txt
- group: other
  title: ''
  type: SignIn
  url: https://my.unil.ch/
- group: other
  title: ''
  type: IdentityFederation
  url: https://www.unil.ch/ci/fr/home/menuinst/catalogue-de-services/authentification-et-comptes/authentification-aai.html
- group: other
  title: ''
  type: ResearchRepository
  url: https://iris.unil.ch
- group: learn
  title: ''
  type: CourseCatalog
  url: https://applicationspub.unil.ch/interpub/noauth/php/Ud/index.php?v_lang=en
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.unil.ch/ci/dcsr
- group: other
  title: ''
  type: AIPolicy
  url: https://www.unil.ch/unil/en/home/menuinst/universite/intelligence-artificielle.html
- group: build
  title: ''
  type: AITooling
  url: https://www.unil.ch/unil/en/home/menuinst/universite/intelligence-artificielle/faq.html
- group: other
  title: ''
  type: OpenScience
  url: https://www.unil.ch/unil/en/home/menuinst/recherche/open-science.html
- group: design
  href: https://artifacts.apis.io/university-of-lausanne/conformance/university-of-lausanne-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-lausanne-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-lausanne/errors/university-of-lausanne-errors.yml
  title: ''
  type: ErrorCatalog
  url: errors/university-of-lausanne-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-lausanne/lifecycle/university-of-lausanne-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-lausanne-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-lausanne/vocabulary/university-of-lausanne-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-lausanne-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/university-of-lausanne/agentic-access/university-of-lausanne-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-lausanne-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/university-of-lausanne/security/university-of-lausanne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-lausanne-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-lausanne/plans/university-of-lausanne-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-lausanne-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-lausanne/rate-limits/university-of-lausanne-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-lausanne-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-lausanne/finops/university-of-lausanne-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-lausanne-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-lausanne/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-lausanne/terms/university-of-lausanne-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-lausanne-terms-of-service.yml
coverage:
  checked: '2026-12-12'
  detail: Provider documentation offers only JSON endpoints without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://spica.unil.ch/home/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-03'
description: 'The University of Lausanne (UNIL) is a public research university in Lausanne, Switzerland, founded in 1537, with roughly 17,000 students across seven faculties and ROR identifier https://ror.org/019whta54. UNIL publishes no developer portal, no API key programme, no API terms and no changelog, and no central catalogue of its own interfaces exists — but unlike most of this cohort its small programmable footprint is genuinely its own rather than a vendor''s contract wearing its name. Three surfaces answer anonymously on UNIL''s own registrable domain: the SPICA single-cell / spatial atlas JSON API at spica.unil.ch; the IRIS institutional research repository''s DSpace-CRIS REST API at api.unil.ch/iris/server/api, behind a Kong gateway, with 253,799 indexed objects reachable through Discovery search while /core/items and /core/bitstreams answer 401; and two anonymous OAI-PMH 2.0 harvesting contexts on the same host, one of them declaring OpenAIRE Guidelines for CRIS Managers v1.1.
  Beyond the contracts, UNIL operates its own Shibboleth identity provider (entityID https://aai.unil.ch/idp/shibboleth, scope unil.ch) registered in SWITCHaai and exported to eduGAIN, and holds a DataCite repository registration minting DOIs under prefix 10.48657. Everything else — student information, timetables, course registration — sits behind the my.unil.ch SSO gateway and is not documented as an API anywhere. No OpenAPI, AsyncAPI or MCP server is published by UNIL itself; every contract in this repository was written by API Evangelist from live probes and is marked as such.'
examples:
- key_count: 1
  name: University of Lausanne Datacite Client Example
  slug: university-of-lausanne-datacite-client-example
- key_count: 3
  name: University of Lausanne Listcollections Example
  slug: university-of-lausanne-listCollections-example
- key_count: 2
  name: University of Lausanne Listcommunities Example
  slug: university-of-lausanne-listCommunities-example
- key_count: 2
  name: University of Lausanne Queryprojects Example
  slug: university-of-lausanne-queryProjects-example
- key_count: 10
  name: University of Lausanne Searchobjects Example
  slug: university-of-lausanne-searchObjects-example
finops:
- has_sources: true
  method: derived
  name: University of Lausanne Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-lausanne-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-lausanne.png
json_schemas:
- name: ApiRoot
  property_count: 9
  slug: university-of-lausanne-api-root
- name: CollectionPage
  property_count: 3
  slug: university-of-lausanne-collection-page
- name: CommunityPage
  property_count: 3
  slug: university-of-lausanne-community-page
- name: DSpace Community
  property_count: 9
  slug: university-of-lausanne-community
- name: SPICA Project
  property_count: 11
  slug: university-of-lausanne-project
- name: SearchResult
  property_count: 9
  slug: university-of-lausanne-search-result
json_structures:
- name: University of Lausanne Community Structure
  property_count: 8
  slug: university-of-lausanne-community-structure
- name: University of Lausanne Project Structure
  property_count: 11
  slug: university-of-lausanne-project-structure
jsonld:
- class_count: 14
  name: University Of Lausanne Context
  property_count: 6
  slug: university-of-lausanne-context
layout: provider
modified: '2026-09-01'
name: University of Lausanne
nav: Providers
network: true
overview: 'University of Lausanne is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including SPICA Atlas Projects.json API, SPICA Atlas Projects API, IRIS Repository Core API (DSpace REST), and 5 more. Tagged areas include Education, Higher Education, University, Switzerland, and Open Science.


  The University of Lausanne catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of Lausanne''s developer surface includes documentation, API reference, engineering blog, support, and 39 more developer resources.'
plans:
- name: University of Lausanne Plans Pricing
  plan_count: 2
  slug: university-of-lausanne-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: University of Lausanne Rate Limits
  slug: university-of-lausanne-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: University of Lausanne — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: university-of-lausanne-jsonschema-spectral-rules
- authorship: derived
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: University of Lausanne API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: university-of-lausanne-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.45
      facet: regulatory
      mean: 18.4
      score: 34.7
      weight: 0.15
    base: 48.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.61
  coverage:
    artifact_dirs: 37
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 79.0
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 34.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-lausanne/university-of-lausanne-2026-06-20T200157.png
security:
- kind: authentication
  name: University of Lausanne Authentication
  slug: university-of-lausanne-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Lausanne Domain Security
  slug: university-of-lausanne-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: University of Lausanne Vulnerability Disclosure
  slug: university-of-lausanne-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: university-of-lausanne
tags:
- Education
- Higher Education
- University
- Switzerland
- Open Science
- Research Data
- Institutional Repository
- Research Repository
- Identity Federation
- OAI-PMH
- Course Catalog
- Research Computing
website: https://www.unil.ch
---
