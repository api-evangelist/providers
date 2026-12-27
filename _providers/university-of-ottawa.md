---
access_model:
  confidence: high
  label: Free, anonymous, undocumented
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
  score: 34.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The University of Ottawa''s own SAML 2.0 identity provider and its published federation metadata. Probed 2026-09-01: https://fca-caf.uottawa.ca/idp/shibboleth returns HTTP 200 application/xml (7,299 by'
  name: uOttawa Shibboleth Identity Provider (Canadian Access Federation)
  slug: caf-idp
- description: 'uOttawa''s academic course catalogue, served on a uOttawa hostname but operated by Leepfrog Technologies: catalogue.uottawa.ca is a CNAME to uottawa-ca-public.courseleaf.com (12.175.6.54). CourseLeaf''s'
  name: uOttawa Course Catalogue (CourseLeaf tenancy)
  slug: catalogue-courseleaf
- description: 'The University of Ottawa''s research-data collection on Borealis, the Canadian Dataverse repository run by Scholars Portal / OCUL for CRKN. Probed 2026-09-01: GET https://borealisdata.ca/api/dataverses'
  name: uOttawa Dataverse collection on Borealis
  slug: borealis-dataverse
- description: uOttawa Library's discovery layer, Omni, is an Ex Libris Primo VE view delivered through the Ontario Council of University Libraries consortium at ocul-uo.primo.exlibrisgroup.com (CNAME ca01.primo.exl
  name: Omni library discovery (Ex Libris Primo VE tenancy)
  slug: omni-primo
- description: 'The University of Ottawa is a DataCite member and DOI registrant. Probed 2026-09-01: GET https://api.datacite.org/providers/uott returns HTTP 200 with name "University of Ottawa", symbol UOTT, memberT'
  name: DataCite membership (UOTT)
  slug: datacite
- description: Two Crossref member records belong to the institution. Member 7569, "University of Ottawa Library", holds prefixes 10.18192 and 10.51224 with 3,860 DOIs (989 current, 2,871 backfile); member 16151, "U
  name: Crossref membership (7569, 16151)
  slug: crossref
- description: 'The University of Ottawa is registered in the Research Organization Registry as https://ror.org/03c4mmv16, domain uottawa.ca, created 2018-11-14 and last modified 2026-07-20 in the ROR record. Probed '
  name: ROR registration (03c4mmv16)
  slug: ror
- baseURL: https://ruor.uottawa.ca/server/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Authn API from University of Ottawa — 1 operation(s) for authn.
  name: University of Ottawa Authn API
  slug: university-of-ottawa-authn-api
- baseURL: https://ruor.uottawa.ca/server/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Core API from University of Ottawa — 6 operation(s) for core.
  name: University of Ottawa Core API
  slug: university-of-ottawa-core-api
- baseURL: https://ruor.uottawa.ca/server/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Discover API from University of Ottawa — 1 operation(s) for discover.
  name: University of Ottawa Discover API
  slug: university-of-ottawa-discover-api
- baseURL: https://www.uottawa.ca/en/jsonapi
  baseurl_source: contract
  conformant_ops: 2
  description: The Node API from University of Ottawa — 3 operation(s) for node.
  name: University of Ottawa Node API
  slug: university-of-ottawa-node-api
- baseURL: https://ruor.uottawa.ca/server/oai
  baseurl_source: contract
  description: The Request API from University of Ottawa — 1 operation(s) for request.
  name: University of Ottawa Request API
  slug: university-of-ottawa-request-api
- baseURL: https://www.uottawa.ca/en/jsonapi
  baseurl_source: contract
  conformant_ops: 1
  description: The Taxonomy Term API from University of Ottawa — 1 operation(s) for taxonomy term.
  name: University of Ottawa Taxonomy Term API
  slug: university-of-ottawa-taxonomy-term-api
- baseURL: https://ruor.uottawa.ca/server/api
  baseurl_source: declared
  description: The UO Research (Recherche UO Research) DSpace REST API API from University of Ottawa — 1 operation(s) for uo research (recherche uo research) dspace rest api.
  name: University of Ottawa UO Research (Recherche UO Research) DSpace REST API
  slug: university-of-ottawa-uo-research-recherche-uo-research-dspace-rest-api-api
- baseURL: https://www.uottawa.ca/en/jsonapi
  baseurl_source: contract
  conformant_ops: 1
  description: The Uottawa.ca Content JSON:API API from University of Ottawa — 1 operation(s) for uottawa.ca content json:api.
  name: University of Ottawa Uottawa.ca Content JSON:API API
  slug: university-of-ottawa-uottawa-ca-content-json-api-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/university-of-ottawa/capabilities/university-of-ottawa-capability-edges.yml
  title: University of Ottawa Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-ottawa-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.uottawa.ca/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/uottawa-wcms
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/school/uottawa/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uottawa.ca/about-us/administration-services/aipo/privacy-rights/website-privacy-statement
- group: other
  title: ''
  type: Policies
  url: https://www.uottawa.ca/about-us/policies-regulations
- group: operate
  title: ''
  type: Support
  url: https://it.uottawa.ca/
- group: company
  title: ''
  type: Blog
  url: https://www.uottawa.ca/about-us/news-all
- group: other
  title: ''
  type: ResearchRepository
  url: https://ruor.uottawa.ca/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://ocul-uo.primo.exlibrisgroup.com/discovery/search?vid=01OCUL_UO:UO_DEFAULT
- group: learn
  title: ''
  type: CourseCatalog
  url: https://catalogue.uottawa.ca/en/
- group: other
  title: ''
  type: IdentityFederation
  url: https://fca-caf.uottawa.ca/idp/shibboleth
- group: other
  title: ''
  type: AIPolicy
  url: https://www.uottawa.ca/about-us/information-technology/it-artificial-intelligence/Cybersecurity-AI-guidelines
- group: build
  title: ''
  type: AITooling
  url: https://www.uottawa.ca/library/copyright/additional-resources/generative-ai
- group: docs
  href: https://artifacts.apis.io/university-of-ottawa/openapi/_original/university-of-ottawa-ruor-dspace-rest-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/university-of-ottawa-ruor-dspace-rest-openapi.yml
- group: docs
  href: https://artifacts.apis.io/university-of-ottawa/json-schema/university-of-ottawa-ruor-community-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/university-of-ottawa-ruor-community-schema.json
- group: build
  href: https://artifacts.apis.io/university-of-ottawa/examples/university-of-ottawa-ruor-oai-identify-example.xml
  title: ''
  type: Examples
  url: examples/university-of-ottawa-ruor-oai-identify-example.xml
- group: design
  href: https://artifacts.apis.io/university-of-ottawa/rules/university-of-ottawa-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-ottawa-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-ottawa/vocabulary/university-of-ottawa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-ottawa-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-ottawa/json-ld/university-of-ottawa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-ottawa-context.jsonld
- group: auth
  href: https://artifacts.apis.io/university-of-ottawa/authentication/university-of-ottawa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-ottawa-authentication.yml
- group: design
  href: https://artifacts.apis.io/university-of-ottawa/errors/university-of-ottawa-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-ottawa-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-ottawa/conformance/university-of-ottawa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-ottawa-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-ottawa/lifecycle/university-of-ottawa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-ottawa-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/university-of-ottawa/security/university-of-ottawa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-ottawa-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-ottawa/plans/university-of-ottawa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-ottawa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-ottawa/rate-limits/university-of-ottawa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-ottawa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-ottawa/finops/university-of-ottawa-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-ottawa-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-ottawa/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/university-of-ottawa/privacy/university-of-ottawa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-ottawa-privacy-policy.yml
created: '2026-06-03'
description: 'The University of Ottawa (uOttawa / Universite d''Ottawa) is a public bilingual research university in Ottawa, Ontario, Canada, and the largest English-French bilingual university in the world. Its programmable footprint is small, undocumented, and almost entirely a by-product of the platforms it runs rather than anything it sells or supports: uOttawa publishes no developer portal, no API gateway, no OpenAPI, no llms.txt and no security.txt, and api.uottawa.ca and developer.uottawa.ca do not resolve. What it does operate itself, on its own hosts, is worth naming precisely. uO Research (Recherche uO Research) at ruor.uottawa.ca is a self-hosted DSpace 8.3 institutional repository exposing a public REST/HATEOAS API and an OAI-PMH 2.0 provider with fourteen metadata formats; www.uottawa.ca serves an undocumented but fully anonymous Drupal JSON:API surface advertising 287 resource types; and fca-caf.uottawa.ca runs the institution''s own Shibboleth SAML 2.0 identity provider, registered
  in the Canadian Access Federation by CANARIE and interfederated through eduGAIN. Everything else that looks like a uOttawa API belongs to a vendor: the Omni library discovery layer is Ex Libris Primo VE via the OCUL consortium, the course catalogue at catalogue.uottawa.ca is Leepfrog CourseLeaf (CNAME uottawa-ca-public.courseleaf.com), and the research-data collection is a Borealis (Dataverse) tenancy. Those are recorded here as tenant relationships, never as uOttawa contracts. The institution is also a registrant in three identifier registries - DataCite (member UOTT, repository uott.library, prefix 10.20381), Crossref (members 7569 and 16151), and ROR (03c4mmv16) - which is a fact about uOttawa even though the registries'' own APIs are not.'
examples:
- key_count: 3
  name: University of Ottawa Ruor Communities Example
  slug: university-of-ottawa-ruor-communities-example
- key_count: 3
  name: University of Ottawa Www Jsonapi Article Example
  slug: university-of-ottawa-www-jsonapi-article-example
finops:
- has_sources: true
  method: generated
  name: University of Ottawa Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-ottawa-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-ottawa.png
json_schemas:
- name: uO Research DSpace Community
  property_count: 9
  slug: university-of-ottawa-ruor-community
- name: uottawa.ca JSON:API article resource
  property_count: 5
  slug: university-of-ottawa-www-jsonapi-article
jsonld:
- class_count: 17
  name: University Of Ottawa Context
  property_count: 14
  slug: university-of-ottawa-context
layout: provider
modified: '2026-09-16'
name: University of Ottawa
nav: Providers
network: true
overview: 'University of Ottawa publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Authn API, Core API, Discover API, and 12 more. Tagged areas include University, Higher Education, Education, Canada, and Ontario.


  The University of Ottawa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Ottawa''s developer surface includes GitHub presence, support, engineering blog, code examples, authentication, and 25 more developer resources.'
plans:
- name: University of Ottawa Plans Pricing
  plan_count: 2
  slug: university-of-ottawa-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: University of Ottawa Rate Limits
  slug: university-of-ottawa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 0
  extends: []
  name: University of Ottawa API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: university-of-ottawa-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 18.4
      score: 22.4
      weight: 0.15
    base: 34.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.46
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.5
    catalog_earned_first_party: 5.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 15.2
    contract_quality: 66.4
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-ottawa/university-of-ottawa-2026-06-20T200215.png
security:
- kind: authentication
  name: University of Ottawa Authentication
  slug: university-of-ottawa-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Ottawa Domain Security
  slug: university-of-ottawa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-ottawa
tags:
- University
- Higher Education
- Education
- Canada
- Ontario
- Public Research University
- U15
- Institutional Repository
- Research Data
- Library
- Course Catalog
- Identity Federation
- Shibboleth
- SAML
- DSpace
- OAI-PMH
- JSON:API
- Open Access
- DataCite
- Crossref
- ROR
website: https://www.uottawa.ca/
---
