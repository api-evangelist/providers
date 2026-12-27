---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.3
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: 'HAL-based REST API for Biblos-e Archivo, UAM''s institutional repository, running DSpace 7.6.5. Anonymously readable, HATEOAS-navigable access to communities, collections, items, bitstreams, discovery '
  name: Biblos-e Archivo REST API (DSpace 7)
  slug: biblos-rest
- description: OAI-PMH 2.0 metadata-harvesting endpoint for Biblos-e Archivo. Identify returns repositoryName "Biblos-e Archivo. Repositorio Institucional de la UAM", baseURL https://repositorio.uam.es/server/oai/re
  name: Biblos-e Archivo OAI-PMH Endpoint
  slug: biblos-oai
- description: OAI-PMH 2.0 endpoint over the university's Open Journal Systems 3.3.0.6 installation, which hosts UAM's electronic journals under a UAM-built theme ("cantoblanco"). Identify returns repositoryName "Po
  name: Portal de Revistas Electrónicas de la UAM — OAI-PMH Endpoint
  slug: revistas-oai
- description: 'UAM''s SAML 2.0 identity in SIR, the Servicio de Identidad de RedIRIS, Spain''s national research and education federation and an eduGAIN participant. entityID https://www.rediris.es/sir/uamidp, shibmd:'
  name: UAM Identity Provider — SIR / eduGAIN SAML 2.0 Metadata
  slug: idp-federation
- description: 'UAM self-hosts two Moodle learning platforms, Grado 2026/27 at moodle.uam.es and Posgrado at posgrado.uam.es, both acting as LTI 1.3 / LTI Advantage platforms. Each publishes live public signing keys '
  name: UAM Moodle — LTI 1.3 Platform and Web Services
  slug: moodle-lti
- description: UAM's publications service is a Crossref member (member id 6788) and mints DOIs under prefix 10.15366, with 10,886 DOIs registered at time of probe (1,557 current, 9,329 backfile), predominantly for t
  name: Crossref Membership — Servicio de Publicaciones de la UAM
  slug: crossref-member
- description: UAM's Research Organization Registry identifier, https://ror.org/01cby8j38, the canonical machine-readable identifier for the institution across scholarly infrastructure. Recorded as a registry member
  name: ROR Registration — Universidad Autónoma de Madrid
  slug: ror
- description: The UAM library's research-guide platform. biblioguias.uam.es is a UAM hostname CNAMEd to region-eu.libguides.com, Springshare's EU LibGuides service — an institution-specific tenancy on a vendor plat
  name: Biblioguías UAM — Springshare LibGuides Tenancy
  slug: biblioguias
- description: The UAM library's room-booking, appointment and opening-hours platform. biblioagenda.uam.es is a UAM hostname CNAMEd to region-eu.libcal.com, Springshare's EU LibCal service. Campus space and hours da
  name: BiblioAgenda UAM — Springshare LibCal Tenancy
  slug: biblioagenda
artifact_total: 17
common:
- group: company
  title: ''
  type: Website
  url: https://www.uam.es/
- group: other
  title: ''
  type: ResearchRepository
  url: https://repositorio.uam.es/
- group: other
  href: https://artifacts.apis.io/uam/identity-federation/uam-identity-federation.yml
  title: ''
  type: IdentityFederation
  url: identity-federation/uam-identity-federation.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.uam.es/uam/vida-universitaria/bibliotecas/repositorio
- group: other
  title: ''
  type: SingleSignOn
  url: https://id.uam.es/
- group: auth
  href: https://artifacts.apis.io/uam/authentication/uam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uam-authentication.yml
- group: design
  href: https://artifacts.apis.io/uam/conformance/uam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uam-conformance.yml
- group: build
  href: https://artifacts.apis.io/uam/examples/index.yml
  title: ''
  type: Examples
  url: examples/index.yml
- group: design
  href: https://artifacts.apis.io/uam/json-ld/uam-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uam-context.jsonld
- group: auth
  href: https://artifacts.apis.io/uam/security/uam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uam-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/uam/plans/uam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uam/rate-limits/uam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uam/finops/uam-finops.yml
  title: ''
  type: FinOps
  url: finops/uam-finops.yml
- group: other
  href: https://artifacts.apis.io/uam/review.yml
  title: ''
  type: Review
  url: review.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://es.linkedin.com/school/universidad-autonoma-de-madrid/
created: '2026-06-03'
description: 'The Autonomous University of Madrid (Universidad Autónoma de Madrid, UAM) is a public research university in Madrid, Spain, founded in 1968 and ranked #198 in the QS World University Rankings 2025. UAM publishes no developer portal, no API terms and no OpenAPI description of anything, and it issues no API keys — but unlike most institutions in this cohort its machine-readable surfaces are genuinely its own rather than a vendor''s contract running under its name. Every host carrying a surface below resolves inside RIPE inetnum 150.244.0.0 – 150.244.255.255, netname UAM, org ORG-UADM1-RIPE, with no CNAME to a vendor platform: UAM licenses DSpace, Open Journal Systems and Moodle and runs them on its own address space. What is anonymously consumable today is the Biblos-e Archivo repository (a DSpace 7.6.5 HAL REST API, an OAI-PMH 2.0 endpoint and an OpenSearch descriptor) and a second OAI-PMH 2.0 endpoint over the university''s Open Journal Systems journals portal at revistas.uam.es.
  Beyond that, UAM operates a Shibboleth service provider on its own repository host, is registered as an identity provider in SIR/eduGAIN through RedIRIS, runs two Moodle instances that publish live LTI 1.3 signing keys, and is a Crossref member minting DOIs under prefix 10.15366. No vendor product specification is stored in this repository: a generic DSpace, OJS or Moodle contract describes the vendor''s engineering, not UAM''s.'
examples:
- key_count: 6
  name: Autonomous University of Madrid Biblos Dspace Root Example
  slug: uam-biblos-dspace-root-example
- key_count: 1
  name: Autonomous University of Madrid Moodle Lti Jwks Example
  slug: uam-moodle-lti-jwks-example
finops:
- has_sources: true
  method: generated
  name: Autonomous University of Madrid Finops
  primary_unit: ''
  service_category: Education
  slug: uam-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uam.png
jsonld:
- class_count: 8
  name: Uam Context
  property_count: 0
  slug: uam-context
layout: provider
modified: '2026-09-01'
name: Autonomous University of Madrid
nav: Providers
network: true
overview: 'Autonomous University of Madrid is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Spain, and Public Research University.


  The Autonomous University of Madrid catalog on APIs.io includes 1 JSON-LD context.


  Autonomous University of Madrid''s developer surface includes documentation, authentication, code examples, and 12 more developer resources.'
plans:
- name: Autonomous University of Madrid Plans Pricing
  plan_count: 2
  slug: uam-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Autonomous University of Madrid Rate Limits
  slug: uam-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.06
      facet: regulatory
      mean: 18.4
      score: 11.3
      weight: 0.15
    base: 18.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.71
  coverage:
    artifact_dirs: 13
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 23.9
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 17.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uam/uam-2026-06-20T195920.png
security:
- kind: authentication
  name: Autonomous University of Madrid Authentication
  slug: uam-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Autonomous University of Madrid Domain Security
  slug: uam-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uam
tags:
- University
- Higher Education
- Education
- Spain
- Public Research University
- Institutional Repository
- Research Data
- Open Access
- OAI-PMH
- Identity Federation
- LMS
- DSpace
- Open Journal Systems
- Shibboleth
website: https://www.uam.es/
---
