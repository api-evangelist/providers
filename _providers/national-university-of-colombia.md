---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 22.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: National University of Colombia Agentic Access
  operation_count: 8
  slug: national-university-of-colombia-agentic-access
  summary_line: 8 operations
api_count: 2
apis:
- baseURL: https://revistas.unal.edu.co/index.php/index
  baseurl_source: contract
  description: 'OAI-PMH 2.0 metadata harvesting interface of the Repositorio Institucional UNAL, served from the university''s own host. Twelve metadata prefixes (oai_dc, qdc, mods, mets, didl, dim, etdms, marc, ore, '
  name: National University of Colombia OAI-PMH API
  slug: national-university-of-colombia-oai-pmh-api
- baseURL: https://bffrepositorio.unal.edu.co/server
  baseurl_source: declared
  conformant_ops: 3
  description: Anonymous HAL+JSON read endpoints for the repository's community/collection structure on UNAL's own host. The contract documents only what a credential-free caller can actually reach on THIS deploymen
  name: National University of Colombia REST - Core API
  slug: national-university-of-colombia-rest-core-api
- baseURL: https://bffrepositorio.unal.edu.co/server
  baseurl_source: declared
  conformant_ops: 0
  description: Faceted, anonymous search across archived objects in UNAL's institutional repository, on the university's own host. Verified live 2026-09-01.
  name: National University of Colombia REST - Discover API
  slug: national-university-of-colombia-rest-discover-api
- description: UNAL's open data is not published on its own portal. datosabiertos.unal.edu.co is a static informational page with no catalogue and no API; the actual datasets sit on Colombia's national Socrata porta
  name: UNAL open data on datos.gov.co (Socrata)
  slug: datos-gov-co-publisher
- description: 'UNAL is a Crossref member in its own right — member id 6146, DOI prefix 10.15446 — with a second member record for its Faculty of Sciences, member id 21512, prefix 10.36385. This is a fact about UNAL '
  name: Crossref membership (DOI registrant)
  slug: crossref-membership
- description: UNAL is registered in the Research Organization Registry as https://ror.org/059yx9a68 ("National University of Colombia", UNAL), carrying GRID grid.10689.36, ISNI 0000 0004 9129 0751, Wikidata Q115041
  name: ROR organization identifier
  slug: ror-identifier
- description: catalogo.unal.edu.co runs Ex Libris Aleph on UNAL's own infrastructure (168.176.5.96), not on an Ex Libris cloud tenancy — the host verdict is institution, but the product is a vendor's and no Aleph c
  name: SINAB library catalog (self-hosted Ex Libris Aleph)
  slug: library-catalog-aleph
artifact_total: 25
collections:
- collection_type: open
  name: National University of Colombia - Institutional Repository OAI-PMH API
  slug: open-national-university-of-colombia-oai-pmh-api
- collection_type: open
  name: National University of Colombia - Institutional Repository OAI-PMH REST - Core API
  slug: open-national-university-of-colombia-rest-core-api
- collection_type: open
  name: National University of Colombia - Institutional Repository OAI-PMH REST - Discover API
  slug: open-national-university-of-colombia-rest-discover-api
common:
- group: other
  href: https://artifacts.apis.io/national-university-of-colombia/capabilities/national-university-of-colombia-capability-edges.yml
  title: National University of Colombia Business Capability Map
  type: CapabilityMap
  url: capabilities/national-university-of-colombia-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://unal.edu.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/universidad-nacional-de-colombia/
- group: other
  title: ''
  type: OpenData
  url: https://datosabiertos.unal.edu.co/
- group: other
  title: ''
  type: ResearchRepository
  url: https://repositorio.unal.edu.co/
- group: other
  title: ''
  type: ScholarlyPublishing
  url: https://revistas.unal.edu.co/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://catalogo.unal.edu.co/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://dninfoa.unal.edu.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.re3data.org/repository/r3d100013982
- group: design
  href: https://artifacts.apis.io/national-university-of-colombia/conformance/national-university-of-colombia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/national-university-of-colombia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/national-university-of-colombia/agentic-access/national-university-of-colombia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/national-university-of-colombia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/national-university-of-colombia/security/national-university-of-colombia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-university-of-colombia-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/national-university-of-colombia/plans/national-university-of-colombia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-university-of-colombia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-university-of-colombia/rate-limits/national-university-of-colombia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-university-of-colombia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-university-of-colombia/finops/national-university-of-colombia-finops.yml
  title: ''
  type: FinOps
  url: finops/national-university-of-colombia-finops.yml
- group: other
  href: https://artifacts.apis.io/national-university-of-colombia/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'The National University of Colombia (Universidad Nacional de Colombia, UNAL) is the country''s largest public research university, ranked #219 in the QS World University Rankings 2025. UNAL operates NO central developer portal, no API gateway and no documented public API program, and no llms.txt, ai.txt or .well-known/apis.json exists on unal.edu.co. What it does operate, on its own hosts, is scholarly infrastructure: a DSpace 7.6.5 institutional repository at bffrepositorio.unal.edu.co with an anonymous HAL+JSON REST API and an OAI-PMH 2.0 endpoint, and a second, independent OAI-PMH 2.0 endpoint on the Portal de Revistas UN (Open Journal Systems 3.4.0.10) serving 100+ journal sets. Beyond that its programmable footprint is relationships rather than engineering: six open datasets published as a named publisher scope on Colombia''s national Socrata portal datos.gov.co, a self-hosted Ex Libris Aleph library catalog whose X-Services gate answers with a configuration error, Crossref
  membership (prefix 10.15446), a ROR identifier, and single sign-on brokered by a commercial vendor rather than a Shibboleth IdP. Colombia has no eduGAIN federation, so the identity-federation surface most universities have does not exist here.'
examples:
- key_count: 2
  name: National University of Colombia Listcollections Example
  slug: national-university-of-colombia-listCollections-example
- key_count: 2
  name: National University of Colombia Listcommunities Example
  slug: national-university-of-colombia-listCommunities-example
- key_count: 3
  name: National University of Colombia Oairecord Example
  slug: national-university-of-colombia-oaiRecord-example
finops:
- has_sources: true
  method: generated
  name: National University of Colombia Finops
  primary_unit: ''
  service_category: Education
  slug: national-university-of-colombia-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-university-of-colombia.png
json_schemas:
- name: DSpace Collection
  property_count: 8
  slug: national-university-of-colombia-collection
- name: DSpace Community
  property_count: 8
  slug: national-university-of-colombia-community
json_structures:
- name: National University of Colombia Collection Structure
  property_count: 6
  slug: national-university-of-colombia-collection-structure
- name: National University of Colombia Community Structure
  property_count: 6
  slug: national-university-of-colombia-community-structure
jsonld:
- class_count: 18
  name: National University Of Colombia Context
  property_count: 3
  slug: national-university-of-colombia-context
layout: provider
modified: '2026-09-01'
name: National University of Colombia
nav: Providers
network: true
overview: 'National University of Colombia publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including OAI-PMH API, REST - Core API, REST - Discover API, and 4 more. Tagged areas include Education, Higher Education, University, Public Research University, and Colombia.


  The National University of Colombia catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  National University of Colombia''s developer surface includes documentation and 16 more developer resources.'
plans:
- name: National University of Colombia Plans Pricing
  plan_count: 2
  slug: national-university-of-colombia-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: National University of Colombia Rate Limits
  slug: national-university-of-colombia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: National University of Colombia — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: national-university-of-colombia-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 5
  extends: []
  name: National University of Colombia API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 1
    info: 0
    warn: 3
  slug: national-university-of-colombia-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.9
      facet: regulatory
      mean: 18.4
      score: 5.7
      weight: 0.15
    base: 26.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.86
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 60.1
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/national-university-of-colombia/national-university-of-colombia-2026-10-11T191057.png
security:
- kind: domain-security
  name: National University of Colombia Domain Security
  slug: national-university-of-colombia-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: national-university-of-colombia
tags:
- Education
- Higher Education
- University
- Public Research University
- Colombia
- Latin America
- Open Data
- Institutional Repository
- Research Data
- Scholarly Publishing
- Library
- OAI-PMH
website: https://unal.edu.co/
---
