---
access_model:
  confidence: medium
  label: Free, request-gated
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - probed
  trial: true
  try_now: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.9
  scored_at: '2026-12-26'
api_count: 19
apis:
- description: A suite of APIs published by the OIT Integrations Team over the University's Common Data Layer — person, class, employee, student academic, organization, HR and term information. Served from a Univers
  name: Common Good APIs
  slug: common-good-apis
- description: The University of Minnesota Digital Conservancy, which also holds DRUM (Data Repository for the University of Minnesota), runs DSpace 10.0 on University infrastructure. Its OAI-PMH 2.0 endpoint answer
  name: UMN Digital Conservancy — OAI-PMH and DSpace REST
  slug: digital-conservancy-oai-pmh
- description: The University operates its own Shibboleth identity provider and publishes it through the InCommon federation as entityID urn:mace:incommon:umn.edu, with shibmd:Scope umn.edu and SAML 2.0 single sign-
  name: InCommon Identity Federation — University of Minnesota Shibboleth IdP
  slug: incommon-identity-federation
- description: The University of Minnesota is a DataCite direct member, symbol UMN, registered since 2018-12-19 and linked to ROR 017zqws13. It operates the repository client UMN.DRUM (Data Repository for the Univer
  name: DataCite membership — University of Minnesota
  slug: datacite-membership
- description: The University of Minnesota is Crossref member 10551, registering DOIs under prefixes 10.24926 and 10.64517. University of Minnesota Press (member 3779, prefix 10.5749) and University of Minnesota Mor
  name: Crossref membership — University of Minnesota
  slug: crossref-membership
- description: The University of Minnesota's Research Organization Registry identifier is https://ror.org/017zqws13. It is the identifier DataCite links the University's membership to, and the one that makes cross-r
  name: ROR registration — University of Minnesota
  slug: ror-registration
- description: The University's developer portal for the Common Good APIs runs as a UMN-specific tenant on Boomi's cloud at umn-prod-apigw.boomi.cloud, where it catalogues twenty-four APIs and holds their Swagger do
  name: Boomi API Developer Portal (UMN tenant)
  slug: boomi-api-developer-portal
- description: UMedia's digital objects are delivered over the IIIF Image API 2.1 from the Libraries' OCLC CONTENTdm instance at cdm16022.contentdm.oclc.org, which every UMedia record points to in its `object` and `
  name: UMedia IIIF image delivery (OCLC CONTENTdm tenant)
  slug: contentdm-iiif
- baseURL: https://exchange-1.gems.msi.umn.edu
  baseurl_source: declared
  description: The catchment API from University of Minnesota — 9 operation(s) for catchment.
  name: University of Minnesota Catchment API
  slug: university-of-minnesota-catchment-api
- baseURL: https://exchange-1.gems.msi.umn.edu
  baseurl_source: declared
  description: The dataset API from University of Minnesota — 14 operation(s) for dataset.
  name: University of Minnesota Dataset API
  slug: university-of-minnesota-dataset-api
- baseURL: https://exchange-1.gems.msi.umn.edu
  baseurl_source: declared
  conformant_ops: 1
  description: The Item API from University of Minnesota — 1 operation(s) for item.
  name: University of Minnesota Item API
  slug: university-of-minnesota-item-api
- baseURL: https://exchange-1.gems.msi.umn.edu
  baseurl_source: declared
  description: The lake API from University of Minnesota — 6 operation(s) for lake.
  name: University of Minnesota Lake API
  slug: university-of-minnesota-lake-api
- baseURL: https://exchange-1.gems.msi.umn.edu
  baseurl_source: declared
  description: The Pedtools API from University of Minnesota — 1 operation(s) for pedtools.
  name: University of Minnesota Pedtools API
  slug: university-of-minnesota-pedtools-api
- baseURL: https://exchange-1.gems.msi.umn.edu
  baseurl_source: declared
  conformant_ops: 1
  description: The Search.json API from University of Minnesota — 1 operation(s) for search.json.
  name: University of Minnesota Search.json API
  slug: university-of-minnesota-search-json-api
- baseURL: https://integration-boomi.umn.edu/prd/ws/rest/
  baseurl_source: declared
  description: The Co P API from University of Minnesota — 1 operation(s) for co p.
  name: University of Minnesota Co P API
  slug: university-of-minnesota-co-p-api
artifact_total: 28
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://twin-cities.umn.edu/rss.xml
- group: company
  title: ''
  type: Website
  url: https://twin-cities.umn.edu
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sites.google.com/umn.edu/integration-apis/home
- group: docs
  title: ''
  type: Documentation
  url: https://gems.umn.edu/gems-exchange-apis
- group: docs
  title: ''
  type: APIReference
  url: https://exchange-1.gems.msi.umn.edu/soil/v2/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UMNLibraries
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/GEMS-UMN
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-minnesota/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policy.umn.edu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.umn.edu
- group: operate
  title: ''
  type: Support
  url: https://it.umn.edu
- group: other
  title: ''
  type: ResearchRepository
  url: https://conservancy.umn.edu/server/oai/request?verb=Identify
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.lib.umn.edu
- group: other
  title: ''
  type: IdentityFederation
  url: https://mdq.incommon.org/entities/urn%3Amace%3Aincommon%3Aumn.edu
- group: other
  title: ''
  type: ResearchComputing
  url: https://rc.umn.edu
- group: other
  title: ''
  type: AIPolicy
  url: https://it.umn.edu/navigating-ai-umn
- group: auth
  href: https://artifacts.apis.io/university-of-minnesota/security/university-of-minnesota-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-minnesota-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-minnesota/plans/university-of-minnesota-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-minnesota-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-minnesota/rate-limits/university-of-minnesota-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-minnesota-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-minnesota/finops/university-of-minnesota-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-minnesota-finops.yml
- group: design
  href: https://artifacts.apis.io/university-of-minnesota/json-ld/university-of-minnesota-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-minnesota-context.jsonld
- group: auth
  href: https://artifacts.apis.io/university-of-minnesota/authentication/university-of-minnesota-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-minnesota-authentication.yml
- group: auth
  href: https://artifacts.apis.io/university-of-minnesota/scopes/university-of-minnesota-scopes.yml
  title: ''
  type: Scopes
  url: scopes/university-of-minnesota-scopes.yml
- group: design
  href: https://artifacts.apis.io/university-of-minnesota/errors/university-of-minnesota-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-minnesota-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-minnesota/rules/university-of-minnesota-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-minnesota-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-minnesota/vocabulary/university-of-minnesota-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-minnesota-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-minnesota/conformance/university-of-minnesota-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-minnesota-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-minnesota/lifecycle/university-of-minnesota-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-minnesota-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/university-of-minnesota/examples/university-of-minnesota-examples.yml
  title: ''
  type: Examples
  url: examples/university-of-minnesota-examples.yml
- group: other
  href: https://artifacts.apis.io/university-of-minnesota/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/university-of-minnesota/privacy/university-of-minnesota-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-minnesota-privacy-policy.yml
created: '2026-06-03'
description: 'The University of Minnesota is a public land-grant research university whose flagship campus is in the Twin Cities. Its programmable footprint is small, real, and unevenly distributed: the one place it publishes machine-readable contracts of its own is GEMS Informatics, whose Exchange APIs serve agricultural, climate and geospatial data from exchange-1.gems.msi.umn.edu behind an api key and ship nine live OpenAPI 3.1 documents. Everything else is either gated, undocumented in machine terms, or somebody else''s contract running under the University''s name. The OIT Integrations Team''s Common Good APIs are institution-operated at integration-boomi.umn.edu but are approved per data custodian and their Swagger lives inside a tenant Boomi developer portal that answers no anonymous request. UMN Libraries operates a genuine JSON API over the UMedia digital collections and an OAI-PMH 2.0 endpoint for the Digital Conservancy, but publishes no contract for either, and UMedia''s image
  delivery runs on the Libraries'' OCLC CONTENTdm tenancy rather than on University infrastructure. The strongest institution-operated machine-readable surface the University has is not an API at all: it is the Shibboleth identity provider it publishes through InCommon as urn:mace:incommon:umn.edu. There is no central developer portal, no institution-wide API catalog, and no public API programme.'
examples:
- key_count: 7
  name: Conservancy Dspace Rest Root
  slug: conservancy-dspace-rest-root
- key_count: 2
  name: Datacite Provider Umn
  slug: datacite-provider-umn
- key_count: 1
  name: Gems Exchange Missing Apikey 401
  slug: gems-exchange-missing-apikey-401
- key_count: 57
  name: Umedia Item Response
  slug: umedia-item-response
finops:
- has_sources: true
  method: generated
  name: University of Minnesota Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-minnesota-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-minnesota.png
json_schemas:
- name: GEMS Informatics Exchange API schemas (University of Minnesota)
  property_count: 0
  slug: university-of-minnesota-gems-exchange-schemas
- name: UMedia digital object metadata record
  property_count: 69
  slug: university-of-minnesota-umedia-item
jsonld:
- class_count: 24
  name: University Of Minnesota Context
  property_count: 6
  slug: university-of-minnesota-context
layout: provider
modified: '2026-10-06'
name: University of Minnesota
nav: Providers
network: true
overview: 'University of Minnesota publishes 19 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Catchment API, Dataset API, Item API, and 12 more. Tagged areas include University, Higher Education, Education, Research, and United States.


  The University of Minnesota catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Minnesota''s developer surface includes documentation, API reference, support, authentication, code examples, and 26 more developer resources.'
plans:
- name: University of Minnesota Plans Pricing
  plan_count: 2
  slug: university-of-minnesota-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: University of Minnesota Rate Limits
  slug: university-of-minnesota-rate-limits
rules:
- authorship: derived
  effective_rule_count: 0
  extends: []
  name: University of Minnesota API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: university-of-minnesota-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.08
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.3
    catalog_earned_first_party: 0.0
    catalog_gap: 52.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 3.8
    contract_quality: 68.5
    developer_ergonomics: 41.9
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 41.1
  provenance:
    conformance: first-party
    contracts:
      callable: 28.6
      derived: 0
      marker_coverage: 14.3
      total: 7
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/university-of-minnesota/university-of-minnesota-2026-06-20T200207.png
security:
- kind: authentication
  name: University of Minnesota Authentication
  slug: university-of-minnesota-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Minnesota Domain Security
  slug: university-of-minnesota-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-minnesota
tags:
- University
- Higher Education
- Education
- Research
- United States
- Minnesota
- Big Ten
- Land Grant
- Public Research University
- Research Data
- Research Repository
- Open Data
- Geospatial
- Agriculture
- Climate
- Digital Collections
- Identity Federation
- Research Computing
website: https://twin-cities.umn.edu
---
