---
access_model:
  confidence: high
  label: Free · No registration for public reads; federated identity otherwise
  onboarding: open
  pricing: free
  public: true
  source:
  - probed
  - authentication
  trial: false
  try_now: true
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: ENS-PSL runs its own Shibboleth identity provider under its own registrable domain. The SAML 2.0 entity descriptor is served at https://federation.ens.psl.eu/idp/shibboleth (HTTP 200, application/xml)
  name: ENS-PSL Identity Provider (SAML 2.0 / Shibboleth)
  slug: identity-federation
- description: 'The catalogue of the ten ENS-PSL libraries, hosted at catalogue.bib.ens.psl.eu under the institution''s own domain and integrated by BibLibre. Two machine-readable interfaces answer publicly. The Koha '
  name: ENS-PSL Library Catalogue (Koha REST + OAI-PMH)
  slug: library-catalog
- description: ENS research output is deposited into the ENS-PARIS collection of HAL, the French national open archive operated by CCSD (CNRS). The collection is real and substantial — HAL's ENS-scoped Search API re
  name: HAL-ENS Open Archive — ENS-PARIS collection
  slug: hal-ens
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/ens-paris/json-ld/ens-paris-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ens-paris-context.jsonld
- group: design
  href: https://artifacts.apis.io/ens-paris/vocabulary/ens-paris-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ens-paris-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ens-paris/mcp/ens-paris-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ens-paris-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ens-paris/well-known/ens-paris-services-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ens-paris-services-security.txt
- group: agent
  href: https://artifacts.apis.io/ens-paris/well-known/ens-paris-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ens-paris-well-known.yml
- group: other
  href: https://artifacts.apis.io/ens-paris/hosts/ens-paris-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ens-paris-hosts.yml
- group: build
  href: https://artifacts.apis.io/ens-paris/integrations/ens-paris-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ens-paris-integration-edges.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ens.psl.eu/politique-de-confidentialite
- group: docs
  title: ''
  type: Documentation
  url: https://doc.archives-ouvertes.fr/
- group: company
  title: ''
  type: Website
  url: https://www.ens.psl.eu
- group: company
  title: ''
  type: Website
  url: https://www.ens.psl.eu/en
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/ecole-normale-superieure/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ens.psl.eu/mentions-legales
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ens.psl.eu/en/rss.xml
- group: other
  title: ''
  type: IdentityFederation
  url: https://federation.ens.psl.eu/idp/shibboleth
- group: build
  title: ''
  type: LibraryCatalog
  url: https://catalogue.bib.ens.psl.eu/
- group: other
  title: ''
  type: ResearchRepository
  url: https://hal-ens.archives-ouvertes.fr/
- group: design
  href: https://artifacts.apis.io/ens-paris/conformance/ens-paris-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ens-paris-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ens-paris/authentication/ens-paris-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ens-paris-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ens-paris/security/ens-paris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ens-paris-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ens-paris/plans/ens-paris-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ens-paris-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ens-paris/rate-limits/ens-paris-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ens-paris-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ens-paris/finops/ens-paris-finops.yml
  title: ''
  type: FinOps
  url: finops/ens-paris-finops.yml
- group: other
  href: https://artifacts.apis.io/ens-paris/review.yml
  title: ''
  type: Review
  url: review.yml
- group: design
  href: https://artifacts.apis.io/ens-paris/vocabulary/ens-paris-vocabulary.yml
  title: ''
  type: x-vocabulary
  url: vocabulary/ens-paris-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ens-paris/json-ld/ens-paris-context.jsonld
  title: ''
  type: x-json-ld-context
  url: json-ld/ens-paris-context.jsonld
- group: company
  href: https://artifacts.apis.io/ens-paris/blogs/blogs.json
  title: ''
  type: x-blogs
  url: blogs/blogs.json
- group: commercial
  href: https://artifacts.apis.io/ens-paris/terms/ens-paris-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ens-paris-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/ens-paris/data-license/ens-paris-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ens-paris-data-license.yml
created: '2026-06-03'
description: 'École normale supérieure - PSL (ENS, rue d''Ulm) is a French grande école and constituent institution of Université PSL, running 15 departments, 35 research laboratories and a ten-library network in the Quartier latin of Paris. ENS publishes no developer portal, no OpenAPI description and no API key programme, and this profile does not pretend otherwise. What it does operate, verified live on 2026-08-30, is two machine-readable surfaces on its own domain: a SAML 2.0 / Shibboleth identity provider at federation.ens.psl.eu, registered in the RENATER Fédération Éducation-Recherche with scopes ens.fr and ens.psl.eu; and the ENS-PSL library catalogue at catalogue.bib.ens.psl.eu, a Koha deployment exposing an unauthenticated REST API and an OAI-PMH 2.0 provider whose Identify names the repository "bibliothèques de l''ENS-PSL". Alongside those, ENS holds one tenant relationship worth recording — the ENS-PARIS collection inside the national HAL open archive, operated by CCSD/CNRS,
  harvestable as the OAI-PMH set collection:ENS-PARIS and queryable through HAL''s ENS-scoped Search API. An earlier version of this profile credited ENS with the French Ministry of Higher Education''s Opendatasoft Explore API; that contract is Opendatasoft''s, deployed by the ministry, and it and everything derived from it were removed on 2026-08-30.'
finops:
- has_sources: true
  method: generated
  name: École Normale Supérieure de Paris Finops
  primary_unit: ''
  service_category: Education
  slug: ens-paris-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ens-paris.png
jsonld:
- class_count: 7
  name: Ens Paris Context
  property_count: 4
  slug: ens-paris-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.archives-ouvertes.fr.
  name: École Normale Supérieure de Paris MCP Server
  slug: ens-paris-mcp-yml
modified: '2026-08-30'
name: École Normale Supérieure de Paris
nav: Providers
network: true
overview: 'École Normale Supérieure de Paris is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, France, and Université PSL.


  The École Normale Supérieure de Paris catalog on APIs.io includes 1 JSON-LD context.


  École Normale Supérieure de Paris'' developer surface includes documentation, authentication, and 27 more developer resources.'
plans:
- name: École Normale Supérieure de Paris Plans Pricing
  plan_count: 2
  slug: ens-paris-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: École Normale Supérieure de Paris Rate Limits
  slug: ens-paris-rate-limits
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 18.4
      score: 25.4
      weight: 0.15
    base: 24.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.9
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 16.8
    developer_ergonomics: 20.9
    discoverability: 73.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 20.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ens-paris/ens-paris-2026-06-20T180723.png
security:
- kind: authentication
  name: École Normale Supérieure de Paris Authentication
  slug: ens-paris-authentication
  summary_line: saml/basic/none · 4 schemes
- kind: domain-security
  name: École Normale Supérieure de Paris Domain Security
  slug: ens-paris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ens-paris
tags:
- University
- Higher Education
- Education
- France
- Université PSL
- Research
- Identity Federation
- Library
- Open Access
- OAI-PMH
website: https://www.ens.psl.eu
---
