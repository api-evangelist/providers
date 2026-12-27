---
access_model:
  confidence: high
  label: Free · public read endpoints, no signup
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 11
apis:
- description: The institution's research open-data repository, run by the Institute for the Future of Education on the institution's own host (datahub.tec.mx, an Azure deployment whose internal name prod031azms01.i
  name: Datahub Tec de Monterrey — Dataverse Research Data Repository API
  slug: datahub-dataverse
- description: OAI-PMH 2.0 harvesting endpoint for the Tecnológico de Monterrey Dataverse OAI Archive, re-verified live on 2026-09-01. The Identify verb returns repositoryName "Tecnológico de Monterrey Dataverse OAI
  name: Datahub Tec de Monterrey — OAI-PMH Metadata Harvesting Endpoint
  slug: datahub-oai
- description: RITEC (repositorio.tec.mx) is the institution's DSpace 8.0 institutional repository, holding 86,310 discoverable objects across theses, articles and academic works. Its HAL+JSON REST API is public and
  name: RITEC Institutional Repository — DSpace REST API
  slug: ritec-dspace-rest
- description: OAI-PMH 2.0 endpoint for RITEC, verified live on 2026-09-01. Identify returns repositoryName "Repositorio Institucional del Tecnológico de Monterrey", repositoryIdentifier repositorio.tec.mx and an ea
  name: RITEC Institutional Repository — OAI-PMH Endpoint
  slug: ritec-oai
- description: The institution's own SAML 2.0 / WS-Federation / OpenID Connect identity provider, on its own registrable domain itesm.mx. Signed SAML metadata is served at the standard AD FS path with Content-Type a
  name: Tec de Monterrey AD FS Identity Provider (fs.itesm.mx)
  slug: adfs-identity-provider
- description: A second institution-operated SAML 2.0 identity provider, a NetIQ/Micro Focus Access Manager deployment on tec.mx. It publishes signed SAML 2.0 metadata (entityID https://amfs.tec.mx/nidp/saml2/metada
  name: Tec de Monterrey Access Manager Identity Provider (amfs.tec.mx)
  slug: amfs-identity-provider
- description: 'A Shibboleth Service Provider operated in front of RITEC on the institution''s own host. The DSpace REST API advertises it explicitly in a WWW-Authenticate header (shibboleth realm="DSpace REST API"), '
  name: RITEC Shibboleth Service Provider
  slug: ritec-shibboleth-sp
- description: 'The institution''s Microsoft Entra ID tenant, c65a3ea6-0f7c-400b-8934-5a6dc1705645, covering both tec.mx and itesm.mx, with signed SAML 2.0 federation metadata and an OpenID Connect discovery document '
  name: Microsoft Entra ID Tenant Federation Metadata (tec.mx / itesm.mx)
  slug: entra-tenant-federation
- description: Tecnológico de Monterrey is a DataCite consortium organization, symbol ITESM, active, region AMER, country MX, linked to ROR 03ayjn504, holding DOI prefix 10.57687 and operating three registered repos
  name: DataCite Membership — ITESM
  slug: datacite-membership
- description: Registered Crossref member 25649, "Instituto Tecnologico y de Estudios Superiores de Monterrey", Monterrey, Nuevo Leon, Mexico, holding DOI prefix 10.46530 with 430 deposited DOIs (176 current, 254 ba
  name: Crossref Membership — member 25649
  slug: crossref-membership
- description: Research Organization Registry identifier https://ror.org/03ayjn504, established 1943, domain tec.mx, located in Monterrey, Nuevo León, Mexico, cross-referenced to GRID grid.419886.a, ISNI 0000 0001 2
  name: ROR Registration — 03ayjn504
  slug: ror-registration
artifact_total: 21
common:
- group: company
  title: ''
  type: Website
  url: https://tec.mx/en
- group: other
  title: ''
  type: OpenData
  url: https://datahub.tec.mx/
- group: other
  title: ''
  type: ResearchRepository
  url: https://repositorio.tec.mx/
- group: other
  title: ''
  type: IdentityFederation
  url: https://fs.itesm.mx/FederationMetadata/2007-06/FederationMetadata.xml
- group: other
  title: ''
  type: AIPolicy
  url: https://tec.mx/en/academic-integrity/artificial-intelligence
- group: other
  title: Lineamientos para el uso de IA — profesores (PDF, Spanish)
  type: AIPolicy
  url: https://tec.mx/sites/default/files/repositorio/integridad-academica/lineamientos-ia-profesores-tec-de-monterrey.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tecnologico-de-monterrey-oficial
- group: company
  title: ''
  type: Blog
  url: https://conecta.tec.mx/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tec.mx/en/privacy-notices
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tec.mx/es/terminos-y-condiciones
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/tecdemonterrey/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/tecdemonterrey
- group: design
  href: https://artifacts.apis.io/tecnologico-de-monterrey/conformance/tecnologico-de-monterrey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tecnologico-de-monterrey-conformance.yml
- group: other
  href: https://artifacts.apis.io/tecnologico-de-monterrey/capabilities/tecnologico-de-monterrey-capability-edges.yml
  title: Tecnológico de Monterrey Business Capability Map
  type: CapabilityMap
  url: capabilities/tecnologico-de-monterrey-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/tecnologico-de-monterrey/security/tecnologico-de-monterrey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tecnologico-de-monterrey-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tecnologico-de-monterrey/plans/tecnologico-de-monterrey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tecnologico-de-monterrey-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tecnologico-de-monterrey/rate-limits/tecnologico-de-monterrey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tecnologico-de-monterrey-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tecnologico-de-monterrey/finops/tecnologico-de-monterrey-finops.yml
  title: ''
  type: FinOps
  url: finops/tecnologico-de-monterrey-finops.yml
- group: other
  href: https://artifacts.apis.io/tecnologico-de-monterrey/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/tecnologico-de-monterrey/terms/tecnologico-de-monterrey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tecnologico-de-monterrey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tecnologico-de-monterrey/eligibility/tecnologico-de-monterrey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tecnologico-de-monterrey-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tecnologico-de-monterrey/ai-preferences/tecnologico-de-monterrey-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tecnologico-de-monterrey-ai-preferences.yml
created: '2026-06-03'
description: 'Tecnológico de Monterrey (ITESM) is a private Mexican multi-campus university system headquartered in Monterrey, Nuevo León, ranked #185 in the QS World University Rankings 2025. Its programmable footprint is real but narrow, and it is entirely infrastructure the institution runs rather than software it wrote. Two research surfaces are live and public: a Dataverse 5.9 research data repository at datahub.tec.mx and a DSpace 8 institutional repository (RITEC) at repositorio.tec.mx holding 86,310 works, each with a working OAI-PMH 2.0 endpoint. Its strongest institution-operated machine-readable surface is identity: two SAML 2.0 identity providers on its own domains (fs.itesm.mx AD FS, amfs.tec.mx NetIQ Access Manager) plus a Shibboleth Service Provider in front of RITEC. It is a registered DataCite consortium organization (ITESM, prefix 10.57687, three repositories), a Crossref member (25649, prefix 10.46530) and is registered in ROR as 03ayjn504. What it does NOT have is a working
  public API programme: the gated institutional API developer portal formerly at api.tec.mx no longer resolves in DNS, and no OpenAPI in this profile is authored by the institution — the repository contracts are generated by the Dataverse and DSpace software and are recorded here as deployments, not as the institution''s engineering.'
examples:
- key_count: 2
  name: Tecnológico de Monterrey Search Example
  slug: tecnologico-de-monterrey-search-example
- key_count: 2
  name: Tecnológico de Monterrey Version Example
  slug: tecnologico-de-monterrey-version-example
finops:
- has_sources: true
  method: generated
  name: Tecnológico de Monterrey Finops
  primary_unit: ''
  service_category: Education
  slug: tecnologico-de-monterrey-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tecnologico-de-monterrey.png
json_schemas:
- name: SearchResult
  property_count: 2
  slug: tecnologico-de-monterrey-searchresult
json_structures:
- name: Tecnológico de Monterrey Searchitem Structure
  property_count: 10
  slug: tecnologico-de-monterrey-searchitem-structure
jsonld:
- class_count: 14
  name: Tecnologico De Monterrey Context
  property_count: 1
  slug: tecnologico-de-monterrey-context
layout: provider
modified: '2026-09-01'
name: Tecnológico de Monterrey
nav: Providers
network: true
overview: 'Tecnológico de Monterrey is listed with 11 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Mexico, and Private Research University.


  The Tecnológico de Monterrey catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tecnológico de Monterrey''s developer surface includes engineering blog and 21 more developer resources.'
plans:
- name: Tecnológico de Monterrey Plans Pricing
  plan_count: 2
  slug: tecnologico-de-monterrey-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Tecnológico de Monterrey Rate Limits
  slug: tecnologico-de-monterrey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tecnológico de Monterrey — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tecnologico-de-monterrey-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    base: 24.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.24
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.7
    catalog_earned_first_party: 0.0
    catalog_gap: 54.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 9.8
    contract_quality: 28.1
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 24.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tecnologico-de-monterrey/tecnologico-de-monterrey-2026-06-20T195020.png
security:
- kind: domain-security
  name: Tecnológico de Monterrey Domain Security
  slug: tecnologico-de-monterrey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tecnologico-de-monterrey
tags:
- University
- Higher Education
- Education
- Mexico
- Private Research University
- Research Data
- Open Data
- Research Repository
- Institutional Repository
- Identity Federation
- OAI-PMH
- Dataverse
- DSpace
- SAML
- Shibboleth
- DataCite
- Crossref
website: https://tec.mx/en
---
