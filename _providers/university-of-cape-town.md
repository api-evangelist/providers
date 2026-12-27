---
access_model:
  confidence: high
  label: Free · no key required for catalog metadata
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  trial: false
  try_now: true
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: University of Cape Town Agentic Access
  operation_count: 5
  slug: university-of-cape-town-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://www.datafirst.uct.ac.za/dataportal/index.php/api
  baseurl_source: declared
  conformant_ops: 0
  description: DataFirst is a University of Cape Town research unit and data service providing online access to survey and administrative microdata from South Africa and other African countries. Its open data portal
  name: DataFirst Microdata Catalog API (NADA)
  slug: datafirst-nada
- description: OpenUCT is the University of Cape Town's open access institutional repository, running DSpace 7.4 on UCT's own host. It preserves and openly shares UCT scholarly outputs including theses, dissertation
  name: OpenUCT Institutional Repository OAI-PMH
  slug: openuct-oai-pmh
- description: 'The OpenUCT repository additionally exposes the DSpace 7 REST API anonymously at open.uct.ac.za/server/api, returning application/hal+json. Probed live on 2026-08-30: the API root reports dspaceName O'
  name: OpenUCT DSpace REST API
  slug: openuct-dspace-rest
- description: UCT's Information and Communication Technology Services operates a SAML 2.0 identity provider registered in the South African Identity Federation (SAFIRE, registry id 000002) and published onward to e
  name: UCT Identity Provider (SAML 2.0 / SAFIRE / eduGAIN)
  slug: identity-provider
- description: 'ZivaHub is UCT''s institutional open data repository for research data and scholarly outputs. It is a Figshare for Institutions TENANCY, not a UCT system: zivahub.uct.ac.za CNAMEs to figshare.com, and '
  name: ZivaHub Open Data (Figshare for Institutions tenancy)
  slug: zivahub-figshare
artifact_total: 22
collections:
- collection_type: open
  name: DataFirst Microdata API (NADA) Catalog API
  slug: open-university-of-cape-town-catalog-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.uct.ac.za/
- group: other
  title: DataFirst open microdata portal
  type: OpenData
  url: https://www.datafirst.uct.ac.za/
- group: other
  title: OpenUCT institutional repository (DSpace 7.4)
  type: ResearchRepository
  url: https://open.uct.ac.za/
- group: other
  title: ZivaHub open data repository (Figshare tenancy)
  type: ResearchRepository
  url: https://zivahub.uct.ac.za/
- group: other
  title: UCT SAML 2.0 IdP metadata in SAFIRE
  type: IdentityFederation
  url: https://metadata.safire.ac.za/safire-prod-idp.xml
- group: other
  title: UCT High Performance Computing
  type: ResearchComputing
  url: https://ucthpc.uct.ac.za/
- group: other
  title: UCT eResearch
  type: ResearchComputing
  url: https://www.uct.ac.za/eresearch
- group: build
  title: UCT Libraries (discovery layer is vendor-operated)
  type: LibraryCatalog
  url: https://lib.uct.ac.za/
- group: other
  title: UCT Framework for Artificial Intelligence in Education
  type: AIPolicy
  url: https://cilt.uct.ac.za/artificial-intelligence
- group: other
  title: UCT AI in Education Framework (library guide)
  type: AIPolicy
  url: https://libguides.lib.uct.ac.za/c.php?g=1440358&p=11020298
- group: build
  title: UCT eResearch on GitHub
  type: GitHub
  url: https://github.com/uct-eresearch
- group: build
  title: UCT Computational Biology on GitHub
  type: GitHub
  url: https://github.com/uct-cbio
- group: company
  title: ''
  type: LinkedIn
  url: https://za.linkedin.com/school/university-of-cape-town/
- group: company
  title: UCT News
  type: Blog
  url: https://www.news.uct.ac.za/
- group: operate
  title: UCT ICTS
  type: Support
  url: https://icts.uct.ac.za/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uct.ac.za/calendar/terms
- group: commercial
  title: Protection of Personal Information Act (POPIA) at UCT
  type: PrivacyPolicy
  url: https://uct.ac.za/protection-personal-information-act-popia
- group: other
  title: ''
  type: x-ror
  url: https://ror.org/03p74gp79
- group: docs
  href: https://artifacts.apis.io/university-of-cape-town/openapi/_original/university-of-cape-town-datafirst-nada.yaml
  title: ''
  type: OpenAPI
  url: openapi/_original/university-of-cape-town-datafirst-nada.yaml
- group: design
  href: https://artifacts.apis.io/university-of-cape-town/conformance/university-of-cape-town-conformance.yml
  title: ''
  type: x-conformance
  url: conformance/university-of-cape-town-conformance.yml
- group: auth
  href: https://artifacts.apis.io/university-of-cape-town/authentication/university-of-cape-town-authentication.yml
  title: ''
  type: x-authentication
  url: authentication/university-of-cape-town-authentication.yml
- group: design
  href: https://artifacts.apis.io/university-of-cape-town/errors/university-of-cape-town-errors.yml
  title: ''
  type: x-errors
  url: errors/university-of-cape-town-errors.yml
- group: docs
  href: https://artifacts.apis.io/university-of-cape-town/json-schema/university-of-cape-town-study-schema.json
  title: ''
  type: x-json-schema
  url: json-schema/university-of-cape-town-study-schema.json
- group: docs
  href: https://artifacts.apis.io/university-of-cape-town/json-schema/university-of-cape-town-datafile-schema.json
  title: ''
  type: x-json-schema
  url: json-schema/university-of-cape-town-datafile-schema.json
- group: docs
  href: https://artifacts.apis.io/university-of-cape-town/json-schema/university-of-cape-town-variable-schema.json
  title: ''
  type: x-json-schema
  url: json-schema/university-of-cape-town-variable-schema.json
- group: other
  href: https://artifacts.apis.io/university-of-cape-town/json-structure/university-of-cape-town-study-structure.json
  title: ''
  type: x-json-structure
  url: json-structure/university-of-cape-town-study-structure.json
- group: design
  href: https://artifacts.apis.io/university-of-cape-town/rules/university-of-cape-town-rules.yml
  title: ''
  type: x-spectral-rules
  url: rules/university-of-cape-town-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-cape-town/vocabulary/university-of-cape-town-vocabulary.yml
  title: ''
  type: x-vocabulary
  url: vocabulary/university-of-cape-town-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-cape-town/json-ld/university-of-cape-town-context.jsonld
  title: ''
  type: x-json-ld
  url: json-ld/university-of-cape-town-context.jsonld
- group: other
  href: https://artifacts.apis.io/university-of-cape-town/capabilities/university-of-cape-town-capability-edges.yml
  title: University of Cape Town Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-cape-town-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/university-of-cape-town/agentic-access/university-of-cape-town-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-cape-town-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/university-of-cape-town/security/university-of-cape-town-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-cape-town-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-cape-town/plans/university-of-cape-town-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-cape-town-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-cape-town/rate-limits/university-of-cape-town-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-cape-town-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-cape-town/finops/university-of-cape-town-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-cape-town-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-cape-town/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-cape-town/terms/university-of-cape-town-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-cape-town-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-cape-town/privacy/university-of-cape-town-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-cape-town-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/university-of-cape-town/eligibility/university-of-cape-town-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/university-of-cape-town-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-cape-town/data-license/university-of-cape-town-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-cape-town-data-license.yml
created: '2026-06-03'
description: 'The University of Cape Town (UCT) is South Africa''s oldest and highest-ranked public research university and the top-ranked institution on the African continent. UCT operates no central developer portal and publishes no institution-wide API programme; its student-information, finance, HR and learning-management systems are vendor platforms behind institutional authentication and are not programmable from outside. What UCT does operate itself is a small, genuinely first-party research-data footprint: DataFirst, a UCT research unit, runs a NADA microdata catalog on www.datafirst.uct.ac.za with a public unauthenticated REST/JSON API over 582 studies; OpenUCT, the institutional repository, runs DSpace 7.4 on open.uct.ac.za and exposes both an OAI-PMH 2.0 harvesting endpoint and the DSpace REST API anonymously; and UCT''s ICTS operates a SAML 2.0 identity provider registered in the South African Identity Federation (SAFIRE) and published to eduGAIN. UCT is a DataCite direct member
  (symbol DAFI, ROR 03p74gp79) minting under prefixes 10.25828 and 10.25375. ZivaHub, the open data repository, is a Figshare for Institutions tenancy — zivahub.uct.ac.za CNAMEs to figshare.com — so the data is UCT''s and the API contract is Figshare''s; it is recorded here as a tenant relationship and is deliberately not scored as UCT engineering.'
examples:
- key_count: 3
  name: University of Cape Town Getstudy Example
  slug: university-of-cape-town-getStudy-example
- key_count: 2
  name: University of Cape Town Listcatalog Example
  slug: university-of-cape-town-listCatalog-example
- key_count: 3
  name: University of Cape Town Liststudyvariables Example
  slug: university-of-cape-town-listStudyVariables-example
finops:
- has_sources: true
  method: generated
  name: University of Cape Town Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-cape-town-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-cape-town.png
json_schemas:
- name: DataFirst Study Data File
  property_count: 13
  slug: university-of-cape-town-datafile
- name: DataFirst Catalog Study
  property_count: 13
  slug: university-of-cape-town-study
- name: DataFirst Study Variable
  property_count: 6
  slug: university-of-cape-town-variable
json_structures:
- name: University of Cape Town Study Structure
  property_count: 13
  slug: university-of-cape-town-study-structure
jsonld:
- class_count: 25
  name: University Of Cape Town Context
  property_count: 6
  slug: university-of-cape-town-context
layout: provider
modified: '2026-08-30'
name: University of Cape Town
nav: Providers
network: true
overview: 'University of Cape Town publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including DataFirst Microdata Catalog API (NADA), and 4 more. Tagged areas include University, Higher Education, Education, Public Research University, and South Africa.


  The University of Cape Town catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of Cape Town''s developer surface includes GitHub presence, engineering blog, support, and 37 more developer resources.'
plans:
- name: University of Cape Town Plans Pricing
  plan_count: 2
  slug: university-of-cape-town-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: University of Cape Town Rate Limits
  slug: university-of-cape-town-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: University of Cape Town — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: university-of-cape-town-jsonschema-spectral-rules
- authorship: derived
  effective_rule_count: 8
  extends: []
  name: University of Cape Town API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: university-of-cape-town-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 18.4
      score: 16.5
      weight: 0.15
    base: 34.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.95
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 60.6
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-cape-town/university-of-cape-town-2026-06-20T200148.png
security:
- kind: authentication
  name: University of Cape Town Authentication
  slug: university-of-cape-town-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Cape Town Domain Security
  slug: university-of-cape-town-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: university-of-cape-town
tags:
- University
- Higher Education
- Education
- Public Research University
- South Africa
- Africa
- Research Data
- Open Data
- Institutional Repository
- OAI-PMH
- Identity Federation
- Microdata
- Research Computing
website: https://www.uct.ac.za/
---
