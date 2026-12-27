---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REDU (Repositorio de Dados de Pesquisa da Unicamp) is Unicamp's institutional research data repository, self-hosted on the open-source Dataverse platform at redu.unicamp.br - a Unicamp-owned host, not
  name: REDU Dataverse Native & Search API
  slug: redu-dataverse-api
- description: 'OAI-PMH 2.0 metadata harvesting endpoint for REDU, on Unicamp''s own host. Verified live 2026-09-01: verb=Identify returns 200 for repository "Repositorio de Dados de Pesquisa da Unicamp Dataverse OAI '
  name: REDU OAI-PMH Metadata Endpoint
  slug: redu-oai-pmh
- description: 'Unicamp-operated Keycloak authorization server (realm `edat`) that issues the credentials for the EDAT data platform. Verified live 2026-09-01: the OIDC discovery document at /realms/edat/.well-known/'
  name: EDAT Keycloak OpenID Connect Provider
  slug: edat-keycloak-oidc
- description: Unicamp's own SAML 2.0 / Shibboleth identity provider, entityID https://cafe.unicamp.br/idp/shibboleth, registered in CAFe - RNP's Brazilian academic identity federation and an eduGAIN participant. Th
  name: Unicamp Shibboleth Identity Provider (CAFe)
  slug: cafe-shibboleth-idp
- description: Unicamp's library system (SBU) self-hosts the Portal de Periodicos Eletronicos Cientificos on Open Journal Systems 3.4.0.9 at periodicos.sbu.unicamp.br, with a per-journal OAI-PMH endpoint. Verified l
  name: SBU Journal Portal OAI-PMH Endpoints
  slug: sbu-periodicos-oai
- description: API host of the Diretoria Academica (DAC), Unicamp's registrar, which runs the course catalogs, enrollment and academic records. Resolves to Unicamp-operated addresses (177.220.121.139-141) and is liv
  name: DAC Registrar API (closed)
  slug: dac-registrar-api
- description: Unicamp's central API gateway. The hostname is Unicamp's; the gateway platform is Sensedia (api.unicamp.br CNAMEs to alias.b3r06ix53m-gateway-default.sensedia.net behind an AWS sa-east-1 load balancer
  name: Institutional API Gateway (api.unicamp.br)
  slug: institutional-api-gateway
- description: 'Unicamp is a DataCite provider (member) in its own right, not merely a client of one. Verified 2026-09-01: https://api.datacite.org/providers/unicamp returns 200 - id `unicamp`, symbol UNICAMP, member'
  name: DataCite Membership and DOI Registration
  slug: datacite-membership
- description: 'Unicamp is Crossref member 27633, "Universidade Estadual de Campinas", registering DOIs for its SBU journal portal and other scholarly output. Verified 2026-09-01: https://api.crossref.org/members/276'
  name: Crossref Membership
  slug: crossref-membership
- description: Unicamp is registered in the Research Organization Registry as https://ror.org/04wffgt70, with domain unicamp.br, established 1966, and cross-references to GRID (grid.411087.b), ISNI (0000 0001 0723 2
  name: ROR Organization Registration
  slug: ror-registration
- baseURL: https://redu.unicamp.br/api
  baseurl_source: declared
  conformant_ops: 1
  description: Role and permission metadata backing the EDAT Superset dashboards.
  name: University of Campinas Authorization API
  slug: unicamp-authorization-api
- baseURL: https://redu.unicamp.br/api
  baseurl_source: declared
  conformant_ops: 0
  description: Support desk system registry.
  name: University of Campinas Support API
  slug: unicamp-support-api
artifact_total: 20
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.unicamp.br/feed/
- group: auth
  href: https://artifacts.apis.io/unicamp/security/unicamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unicamp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unicamp.br/
- group: company
  title: ''
  type: LinkedIn
  url: https://br.linkedin.com/school/universidade-estadual-de-campinas/
- group: commercial
  href: https://artifacts.apis.io/unicamp/plans/unicamp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unicamp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unicamp/rate-limits/unicamp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unicamp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unicamp/finops/unicamp-finops.yml
  title: ''
  type: FinOps
  url: finops/unicamp-finops.yml
- group: other
  href: https://artifacts.apis.io/unicamp/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  title: ''
  type: OpenData
  url: https://catalogo.dados.unicamp.br/
- group: other
  title: ''
  type: OpenData
  url: https://transparencia.unicamp.br/
- group: other
  title: ''
  type: ResearchRepository
  url: https://redu.unicamp.br/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.sbu.unicamp.br/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.dac.unicamp.br/portal/graduacao/catalogos-de-cursos
- group: other
  title: ''
  type: IdentityFederation
  url: https://cafe.unicamp.br/idp/shibboleth
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacidade.dados.unicamp.br/politica-de-privacidade/
- group: operate
  title: ''
  type: Support
  url: https://www.dados.unicamp.br/fale-com-o-edat/
- group: design
  href: https://artifacts.apis.io/unicamp/conformance/unicamp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unicamp-conformance.yml
created: '2026-06-03'
description: 'The University of Campinas (Universidade Estadual de Campinas, Unicamp) is a public research university in Campinas, Sao Paulo, Brazil, and one of Latin America''s largest producers of research output. It publishes no central developer portal and no public API documentation, but it does operate more machine-readable surface than that absence suggests, and all of it sits on its own registrable domain: REDU, a self-hosted Dataverse 6.2 research data repository with a live Native/Search API and an OAI-PMH endpoint over 2,149 datasets; the EDAT data platform, whose Kong gateway at api.dados.unicamp.br serves at least one publicly callable JSON endpoint and gates the rest behind Unicamp''s own Keycloak realm with full OIDC discovery; per-journal OAI-PMH across the SBU journal portal; and a Shibboleth identity provider registered in CAFe, Brazil''s academic identity federation. Two further gateways are live but closed - the registrar API at api.dac.unicamp.br (403 on every path)
  and an institutional Sensedia gateway at api.unicamp.br (routing but no public route). Unicamp is also a DataCite provider in its own right and a Crossref member. Nothing here is documented for third-party developers; the contracts in this repo were reconstructed by probe, not published by the university.'
finops:
- has_sources: true
  method: generated
  name: University of Campinas Finops
  primary_unit: ''
  service_category: Education
  slug: unicamp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unicamp.png
jsonld:
- class_count: 10
  name: Unicamp Context
  property_count: 4
  slug: unicamp-context
layout: provider
modified: '2026-10-06'
name: University of Campinas
nav: Providers
network: true
overview: 'University of Campinas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Authorization API, Support API, and 10 more. Tagged areas include Education, Higher Education, University, Public Research University, and Brazil.


  The University of Campinas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Campinas'' developer surface includes support and 16 more developer resources.'
plans:
- name: University of Campinas Plans Pricing
  plan_count: 2
  slug: unicamp-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: University of Campinas Rate Limits
  slug: unicamp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: University of Campinas API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: unicamp-rules
scopes:
- name: University of Campinas Edat Oidc Scopes
  scope_count: 13
  slug: unicamp-edat-oidc-scopes
  summary_line: 13 scopes
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 18.4
      score: 35.0
      weight: 0.15
    base: 37.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.27
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 67.7
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 40.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/unicamp/unicamp-2026-06-20T200024.png
security:
- kind: authentication
  name: University of Campinas Edat Oidc Authentication
  slug: unicamp-edat-oidc-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: University of Campinas Domain Security
  slug: unicamp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: unicamp
tags:
- Education
- Higher Education
- University
- Public Research University
- Brazil
- Latin America
- Research Data
- Open Data
- Research Repository
- Identity Federation
- OAI-PMH
- Dataverse
- Course Catalog
website: https://www.unicamp.br/
---
