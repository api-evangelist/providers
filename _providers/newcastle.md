---
access_model:
  confidence: high
  label: Free and open — no registration, no key, no scopes
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  - plans
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Newcastle University Agentic Access
  operation_count: 24
  slug: newcastle-agentic-access
  summary_line: 24 operations
api_count: 2
apis:
- baseURL: https://api-dor.ncl.ac.uk
  baseurl_source: declared
  conformant_ops: 2
  description: A single point-of-truth interface for searching, browsing and displaying the digitised objects held in Newcastle University Library's Special Collections. Eighteen operations across collections, digit
  name: Digitised Objects Repository Search and Data API
  slug: digitised-objects
- description: A GraphQL API over the Eighteenth-Century Political Participation and Electoral Culture research dataset — historical British elections, constituencies, candidates, poll books, voters, votes, occupati
  name: ECPPEC Electoral Data GraphQL API
  slug: ecppec
- description: An OAI-PMH 2.0 metadata harvesting interface over Newcastle University's electronic theses repository, running on DSpace 6.3. Supports oai_dc, dim and the uketd_dc profile used by the UK Electronic Th
  name: Newcastle University eTheses OAI-PMH Endpoint
  slug: etheses-oai
- description: 'Newcastle University''s institutional research data repository, operated for the university by Figshare on a Newcastle-branded custom domain. Programmatic access exists but runs entirely on Figshare''s '
  name: data.ncl Research Data Repository (Figshare tenancy)
  slug: data-ncl
- baseURL: https://api.usb.urbanobservatory.ac.uk/api/v2.0a
  baseurl_source: declared
  description: 'An entity ordinarily describes a spatial location, such as a room in a building or a pole in the street. In some circumstances an entity may be a mobile piece of equipment, in which case the location '
  name: Urban Observatory API (Urban Sciences Building) — Entity
  slug: urban-observatory-entity
- baseURL: https://api.usb.urbanobservatory.ac.uk/api/v2.0a
  baseurl_source: declared
  description: A feed is a representation of a measurement or parametrisation, usually a metric, for example the observed temperature.
  name: Urban Observatory API (Urban Sciences Building) — Feed
  slug: urban-observatory-feed
- baseURL: https://api.usb.urbanobservatory.ac.uk/api/v2.0a
  baseurl_source: declared
  description: A compact summary view over Urban Sciences Building entities and the feeds attached to them.
  name: Urban Observatory API (Urban Sciences Building) — Summary
  slug: urban-observatory-summary
- baseURL: https://api-dor.ncl.ac.uk
  baseurl_source: declared
  conformant_ops: 0
  description: A set of endpoints for gathering information about the API itself. They can be used for validation, creating types or checking if the service is live.
  name: Newcastle University API Metadata Information API
  slug: newcastle-api-metadata-information-api
- baseURL: https://api-dor.ncl.ac.uk
  baseurl_source: declared
  conformant_ops: 2
  description: A set of endpoints describing the collections present in the repository.
  name: Newcastle University Collections API
  slug: newcastle-collections-api
- baseURL: https://api-dor.ncl.ac.uk
  baseurl_source: declared
  description: A set of endpoints used for describing digitised objects stored in the repository, as well as all the complementary resources created based on them.
  name: Newcastle University CONTEN Tdm API
  slug: newcastle-contentdm-api
- baseURL: https://api-dor.ncl.ac.uk
  baseurl_source: declared
  conformant_ops: 0
  description: A set of endpoints describing the integrants of the given digitised object present in the repository.
  name: Newcastle University Items API
  slug: newcastle-items-api
- baseURL: https://api-dor.ncl.ac.uk
  baseurl_source: declared
  description: A set of endpoints providing metadata and content definitions of documents encoded using [Text Encoding Initiative](https://tei-c.org/) guidance.
  name: Newcastle University TEI API
  slug: newcastle-tei-api
- baseURL: https://api.usb.urbanobservatory.ac.uk/api/v2.0a
  baseurl_source: contract
  description: There may be more than one timeseries associated with a feed, provided for convenience. Ordinarily there will be a plain timeseries, representing raw data from the device. In some cases, there may the
  name: Newcastle University Time Series API
  slug: newcastle-time-series-api
artifact_total: 53
collections:
- collection_type: open
  name: 'Urban Observatory API: Urban Sciences Building Entity API'
  slug: open-newcastle-entity-api
- collection_type: open
  name: 'Urban Observatory API: Urban Sciences Building Entity Feed API'
  slug: open-newcastle-feed-api
- collection_type: open
  name: 'Urban Observatory API: Urban Sciences Building Entity Summary API'
  slug: open-newcastle-summary-api
- collection_type: open
  name: 'Urban Observatory API: Urban Sciences Building Entity Timeseries API'
  slug: open-newcastle-timeseries-api
common:
- group: other
  href: https://artifacts.apis.io/newcastle/capabilities/newcastle-capability-edges.yml
  title: Newcastle University Business Capability Map
  type: CapabilityMap
  url: capabilities/newcastle-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://belong.ncl.ac.uk/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://belong.ncl.ac.uk/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.ncl.ac.uk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/newcastleuniversity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/newcastle-university
- group: company
  title: ''
  type: Twitter
  url: https://x.com/UniofNewcastle
- group: other
  title: ''
  type: IdentityFederation
  url: https://gateway.ncl.ac.uk/idp/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://eprints.ncl.ac.uk/
- group: other
  title: ''
  type: ResearchRepository
  url: https://theses.ncl.ac.uk/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.ncl.ac.uk/undergraduate/degrees/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.ncl.ac.uk/library/special-collections/
- group: design
  href: https://artifacts.apis.io/newcastle/conformance/newcastle-conformance.yml
  title: ''
  type: x-conformance
  url: conformance/newcastle-conformance.yml
- group: auth
  href: https://artifacts.apis.io/newcastle/authentication/newcastle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/newcastle-authentication.yml
- group: auth
  href: https://artifacts.apis.io/newcastle/scopes/newcastle-scopes.yml
  title: ''
  type: x-scopes
  url: scopes/newcastle-scopes.yml
- group: design
  href: https://artifacts.apis.io/newcastle/errors/newcastle-errors.yml
  title: ''
  type: x-errors
  url: errors/newcastle-errors.yml
- group: design
  href: https://artifacts.apis.io/newcastle/lifecycle/newcastle-lifecycle.yml
  title: ''
  type: x-lifecycle
  url: lifecycle/newcastle-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/newcastle/agentic-access/newcastle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/newcastle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/newcastle/security/newcastle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newcastle-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/newcastle/plans/newcastle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newcastle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/newcastle/rate-limits/newcastle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/newcastle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/newcastle/finops/newcastle-finops.yml
  title: ''
  type: FinOps
  url: finops/newcastle-finops.yml
- group: other
  href: https://artifacts.apis.io/newcastle/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Newcastle University is a public research university in Newcastle upon Tyne, United Kingdom, and a member of the Russell Group. Its programmable footprint is genuinely its own but it is small, decentralised and unadvertised: there is no central developer portal, no API changelog, no status page and no developer support channel anywhere on ncl.ac.uk. What the institution actually operates and runs itself, verified live on 2026-08-30, is four things — the Urban Observatory API for the Urban Sciences Building (the largest open urban-sensing platform in the UK, on a domain Newcastle registered and serves from its own nameservers), the Library''s Digitised Objects Repository Search and Data API, which publishes its own OpenAPI at /info/open-api and serves 15,482 digitised objects from Special Collections, the ECPPEC eighteenth-century electoral GraphQL API with open introspection, and an OAI-PMH 2.0 endpoint over the eTheses repository. Alongside these it operates a Shibboleth SAML
  2.0 identity provider registered in the UK Access Management Federation with 168 service providers under ncl.ac.uk, which is by volume the institution''s largest machine-readable surface and is a login federation rather than a data API. Its research data repository, data.ncl, is a Figshare tenant: the data and the DOIs are Newcastle''s, the API contract is Figshare''s, and it is recorded here as a tenant relationship rather than credited to the university.'
examples:
- key_count: 4
  name: Newcastle University Digitised Objects Collections Example
  slug: newcastle-digitised-objects-collections-example
- key_count: 4
  name: Newcastle University Digitised Objects List Example
  slug: newcastle-digitised-objects-list-example
- key_count: 2
  name: Newcastle University Ecppec Graphql Example
  slug: newcastle-ecppec-graphql-example
- key_count: 3
  name: Newcastle University Entity List Example
  slug: newcastle-entity-list-example
- key_count: 4
  name: Newcastle University Timeseries Entry Example
  slug: newcastle-timeseries-entry-example
finops:
- has_sources: true
  method: generated
  name: Newcastle University Finops
  primary_unit: ''
  service_category: Education
  slug: newcastle-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/newcastle.png
json_schemas:
- name: AutocompleteResponse
  property_count: 3
  slug: newcastle-autocomplete-response
- name: CancellableQuery
  property_count: 2
  slug: newcastle-cancellable-query
- name: DigitisedObject
  property_count: 5
  slug: newcastle-digitised-object
- name: Collection
  property_count: 3
  slug: newcastle-dor-collection
- name: DorError
  property_count: 1
  slug: newcastle-dor-error
- name: DorPagination
  property_count: 5
  slug: newcastle-dor-pagination
- name: Entity
  property_count: 5
  slug: newcastle-entity
- name: EntitySummary
  property_count: 3
  slug: newcastle-entitysummary
- name: Feed
  property_count: 8
  slug: newcastle-feed
- name: Filters
  property_count: 2
  slug: newcastle-filters
- name: HateoasLink
  property_count: 3
  slug: newcastle-hateoas-link
- name: HateoasLinks
  property_count: 0
  slug: newcastle-hateoas-links
- name: HomeLinks
  property_count: 1
  slug: newcastle-home-links
- name: Pagination
  property_count: 5
  slug: newcastle-pagination
- name: Sort
  property_count: 3
  slug: newcastle-sort
- name: Timeseries
  property_count: 8
  slug: newcastle-timeseries
- name: TimeseriesEntry
  property_count: 6
  slug: newcastle-timeseriesentry
- name: Version
  property_count: 0
  slug: newcastle-version
json_structures:
- name: Newcastle University Entity Structure
  property_count: 5
  slug: newcastle-entity-structure
- name: Newcastle University Feed Structure
  property_count: 8
  slug: newcastle-feed-structure
- name: Newcastle University Timeseries Structure
  property_count: 8
  slug: newcastle-timeseries-structure
- name: Newcastle University Timeseriesentry Structure
  property_count: 6
  slug: newcastle-timeseriesentry-structure
jsonld:
- class_count: 3
  name: Newcastle Context
  property_count: 8
  slug: newcastle-context
layout: provider
modified: '2026-10-06'
name: Newcastle University
nav: Providers
network: true
overview: 'Newcastle University publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Digitised Objects Repository Search and Data API, Urban Observatory API (Urban Sciences Building) — Entity, Urban Observatory API (Urban Sciences Building) — Feed, and 10 more. Tagged areas include University, Higher Education, Education, United Kingdom, and Russell Group.


  The Newcastle University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Newcastle University''s developer surface includes engineering blog, authentication, and 21 more developer resources.'
plans:
- name: Newcastle University Plans Pricing
  plan_count: 2
  slug: newcastle-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Newcastle University Rate Limits
  slug: newcastle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Newcastle University — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: newcastle-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 7
  extends: []
  name: Newcastle University API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 4
  slug: newcastle-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    base: 31.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.35
  coverage:
    artifact_dirs: 26
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 64.9
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 40.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/newcastle/newcastle-2026-06-20T190237.png
security:
- kind: authentication
  name: Newcastle University Authentication
  slug: newcastle-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Newcastle University Domain Security
  slug: newcastle-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: newcastle
tags:
- University
- Higher Education
- Education
- United Kingdom
- Russell Group
- Research Data
- Open Data
- Digital Library
- Identity Federation
- Smart Cities
- Cultural Heritage
website: https://www.ncl.ac.uk/
---
