---
access_model:
  confidence: high
  label: Free · anonymous read on the research repositories, SSO or bearer token elsewhere
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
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
  score: 28.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public REST API of the TU Wien Research Data repository, running InvenioRDM 14.0. Records, communities, affiliations, funders and vocabularies are readable anonymously; /api/names returns 403 without '
  name: TU Wien Research Data REST API
  slug: researchdata-api
- description: OAI-PMH 2.0 harvesting interface for the TU Wien Research Data repository. Verified live on 2026-08-30 with Identify and ListMetadataFormats; serves oai_dc, datacite and oai_datacite.
  name: TU Wien Research Data OAI-PMH
  slug: researchdata-oai
- description: OAI-PMH 2.0 interface for reposiTUm, the open-access institutional repository of TU Wien, implemented on DSpace-CRIS by TU Wien Campus IT. Serves oai_dc and oai_openaire, with an earliest datestamp of
  name: reposiTUm OAI-PMH
  slug: repositum-oai
- description: 'The DSpace 7 REST layer of reposiTUm is deployed but fronted by a crawler filter: /server/api returned 503 and /server/api/core/items returned 416 with the body "please respect nofollow and noindex he'
  name: reposiTUm DSpace REST API
  slug: repositum-rest
- description: REST API of TISS, TU Wien's Information Systems & Services platform — the course catalogue, curricula, org units, people and room data behind tiss.tuwien.ac.at. The edge is reachable anonymously and r
  name: TISS REST API
  slug: tiss-api
- description: Keycloak realm TU Wien operates as the identity broker for the Austrian RIS Synergy network, with SAML brokering endpoints for eleven Austrian universities. Its OpenID Connect discovery document is pu
  name: RIS Synergy Identity Broker (OpenID Connect)
  slug: ris-synergy-oidc
- description: 'TU Wien''s institutional identity provider, registered in the Austrian ACOnet/eduID.at federation and interfederated into eduGAIN. Machine-readable SAML 2.0 metadata, re-signed daily by the federation '
  name: TU Wien SAML 2.0 Identity Provider (eduID.at / eduGAIN)
  slug: saml-idp
- description: TU Wien's library discovery layer. Recorded as a tenant relationship, which is a real institutional fact, so that no Ex Libris contract is ever scored as TU Wien engineering. No spec is saved under th
  name: CatalogPlus library discovery (Ex Libris Primo, OBVSG-hosted)
  slug: catalogplus
- baseURL: https://researchdata.tuwien.ac.at/api
  baseurl_source: declared
  description: RIS Synergy Funding API
  name: TU Wien Public API
  slug: tu-wien-public-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/tu-wien/capabilities/tu-wien-capability-edges.yml
  title: TU Wien Business Capability Map
  type: CapabilityMap
  url: capabilities/tu-wien-capability-edges.yml
- group: commercial
  title: EUPL-1.2
  type: License
  url: https://github.com/tuwien-csd/fundify/blob/develop/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.tuwien.at/en/
- group: docs
  title: ''
  type: Documentation
  url: https://researchdata.tuwien.ac.at/tuw/about/api
- group: docs
  href: https://artifacts.apis.io/tu-wien/openapi/_original/tu-wien-fundify-api-openapi.yml
  title: ''
  type: APIReference
  url: openapi/_original/tu-wien-fundify-api-openapi.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tuwien-csd
- group: other
  title: ''
  type: ResearchRepository
  url: https://researchdata.tuwien.ac.at/
- group: other
  title: ''
  type: ResearchRepository
  url: https://repositum.tuwien.at/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://tiss.tuwien.ac.at/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://catalogplus.tuwien.at/
- group: other
  title: ''
  type: IdentityFederation
  url: https://eduid.at/md/aconet-registered.xml
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.it.tuwien.ac.at/en/services/research/high-performance-computing/datalab
- group: other
  title: ''
  type: AIPolicy
  url: https://www.tuwien.at/en/studies/teaching-at-tu-wien/digitally-supported-teaching/artificial-intelligence-in-education
- group: build
  title: ''
  type: AITooling
  url: https://github.com/TU-Wien-dataLAB
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tuwien.at/fileadmin/Datenschutz/Data_Protection_Declaration_Websites.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tuwien.at/en/imprint
- group: company
  title: ''
  type: Blog
  url: https://www.tuwien.at/en/tu-wien/news/news-articles
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/tuwien
- group: auth
  href: https://artifacts.apis.io/tu-wien/security/tu-wien-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tu-wien-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tu-wien/security/tu-wien-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tu-wien-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tu-wien/authentication/tu-wien-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tu-wien-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tu-wien/scopes/tu-wien-scopes.yml
  title: ''
  type: Scopes
  url: scopes/tu-wien-scopes.yml
- group: design
  href: https://artifacts.apis.io/tu-wien/errors/tu-wien-errors.yml
  title: ''
  type: Errors
  url: errors/tu-wien-errors.yml
- group: design
  href: https://artifacts.apis.io/tu-wien/conformance/tu-wien-education-standards.yml
  title: ''
  type: Conformance
  url: conformance/tu-wien-education-standards.yml
- group: design
  href: https://artifacts.apis.io/tu-wien/lifecycle/tu-wien-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tu-wien-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/tu-wien/examples/tu-wien-examples.yml
  title: ''
  type: Examples
  url: examples/tu-wien-examples.yml
- group: docs
  href: https://artifacts.apis.io/tu-wien/json-schema/tu-wien-fundify-funding.json
  title: ''
  type: JSONSchema
  url: json-schema/tu-wien-fundify-funding.json
- group: design
  href: https://artifacts.apis.io/tu-wien/rules/tu-wien-spectral.yml
  title: ''
  type: Rules
  url: rules/tu-wien-spectral.yml
- group: design
  href: https://artifacts.apis.io/tu-wien/vocabulary/tu-wien-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tu-wien-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tu-wien/json-ld/tu-wien-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tu-wien-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/tu-wien/plans/tu-wien-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tu-wien-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tu-wien/rate-limits/tu-wien-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tu-wien-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tu-wien/finops/tu-wien-finops.yml
  title: ''
  type: FinOps
  url: finops/tu-wien-finops.yml
- group: other
  href: https://artifacts.apis.io/tu-wien/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/tu-wien/terms/tu-wien-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tu-wien-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tu-wien/privacy/tu-wien-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tu-wien-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/tu-wien/data-license/tu-wien-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tu-wien-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tu-wien-datalab/aqueduct
created: '2026-06-03'
description: 'TU Wien (Vienna University of Technology) is Austria''s largest science and technology university, founded in 1815, with more than 30,000 students across eight faculties. It operates no central developer portal, publishes no API key issuance page and offers no unified developer credential, and most of what looks like a TU Wien API is a product it bought rather than built. What it does operate is real and unusually varied for the cohort: a self-hosted InvenioRDM research-data repository whose REST API answers anonymously, two live OAI-PMH endpoints, a DSpace-CRIS institutional repository, the TISS student-information REST API (versioned, structured errors, documentation behind TU Wien SSO), a SAML 2.0 identity provider registered in the ACOnet/eduID.at federation and interfederated into eduGAIN, and — the one genuinely engineered contract — the FUNDify funding API, written and maintained by TU Wien Campus Software Development for the Austrian RIS Synergy network the university
  led. Its library discovery layer is a tenant surface on the OBVSG consortium''s Ex Libris Primo platform, not TU Wien engineering. Conformance is concentrated in research infrastructure: OAI-PMH 2.0, DataCite, ORCID and SAML are all verified live; SCIM, LTI, OneRoster, Ed-Fi, Caliper and QTI are absent.'
finops:
- has_sources: true
  method: generated
  name: TU Wien Finops
  primary_unit: ''
  service_category: Education
  slug: tu-wien-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tu-wien.png
json_schemas:
- name: FUNDify / RIS Synergy funding objects
  property_count: 0
  slug: tu-wien-fundify-funding
jsonld:
- class_count: 13
  name: Tu Wien Context
  property_count: 7
  slug: tu-wien-context
layout: provider
modified: '2026-08-30'
name: TU Wien
nav: Providers
network: true
overview: 'TU Wien publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Public API, and 8 more. Tagged areas include University, Higher Education, Education, Technical University, and Austria.


  The TU Wien catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TU Wien''s developer surface includes documentation, API reference, engineering blog, authentication, code examples, and 33 more developer resources.'
plans:
- name: TU Wien Plans Pricing
  plan_count: 2
  slug: tu-wien-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: TU Wien Rate Limits
  slug: tu-wien-rate-limits
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: TU Wien — spectral rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: tu-wien-spectral
scopes:
- name: TU Wien Scopes
  scope_count: 4
  slug: tu-wien-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.11
      facet: regulatory
      mean: 18.4
      score: 39.1
      weight: 0.15
    - against: base
      contribution: 2.12
      facet: open_source
      score: 60.0
      weight: 0.1
    base: 38.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.01
  coverage:
    artifact_dirs: 24
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 15.2
    contract_quality: 56.8
    developer_ergonomics: 36.5
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  open_source:
    applies: true
    score: 60.0
  previous_composite: 44.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tu-wien/tu-wien-2026-06-20T195820.png
security:
- kind: authentication
  name: TU Wien Authentication
  slug: tu-wien-authentication
  summary_line: 7 schemes
- kind: domain-security
  name: TU Wien Domain Security
  slug: tu-wien-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TU Wien Vulnerability Disclosure
  slug: tu-wien-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tu-wien
tags:
- University
- Higher Education
- Education
- Technical University
- Austria
- Europe
- Research Data
- Research Repository
- Open Access
- OAI-PMH
- Identity Federation
- Research Computing
- InvenioRDM
- DataCite
- ORCID
- SAML
- RIS Synergy
website: https://www.tuwien.at/en/
---
