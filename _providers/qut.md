---
access_model:
  confidence: high
  label: Free and public for the harvesting and discovery surfaces; no public onboarding for the authorization server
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
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: QUT's self-hosted Shibboleth SAML 2.0 identity provider. Publishes per-entity metadata that dereferences from its own entityID, asserts shibmd:Scope qut.edu.au, and is registered in the Australian Acc
  name: QUT Shibboleth Identity Provider
  slug: qut-shibboleth-identity-provider
- description: A public agent plugin marketplace published by QUT eResearch, carrying one MCP server definition that wraps the QUT eResearch documentation site. Institution-authored and a rare find for a university.
  name: QUT eResearch Agent Plugin Marketplace
  slug: qut-eresearch-agent-plugin-marketplace
- description: QUT's library discovery layer runs on Ex Libris Primo VE / Alma under view id 61QUT_INST:QUT. The collection and the configuration are QUT's; the platform and any API contract are Ex Libris's. QUT pub
  name: QUT Library Discovery (Ex Libris Primo VE tenant)
  slug: qut-library-discovery-ex-libris-primo-ve-tenant
- description: QUT's learning management system, an Instructure Canvas tenancy on a QUT hostname, front-ended by Microsoft Entra ID sign-in. Canvas is an LTI 1.3 platform and exposes Instructure's REST API, but that
  name: QUT Canvas LMS (Instructure tenant)
  slug: qut-canvas-lms-instructure-tenant
- description: QUT contributes a named group to the Australian Research Data Commons national registry. A live query for group "Queensland University of Technology" returns 926 registry objects — 484 collections, 39
  name: QUT collection in ARDC Research Data Australia
  slug: qut-collection-in-ardc-research-data-australia
- description: 'QUT registers persistent identifiers with DataCite through the ARDC consortium. Two clients are evidenced: ARDCX.QUT1, a repository client registered 2020 holding 535 DOIs, and UUAG.IXKMSM, a RAiD reg'
  name: DataCite DOI and RAiD registration
  slug: datacite-doi-and-raid-registration
- description: QUT is a Crossref member, id 3230, primary-name "Queensland University of Technology", verified live against Crossref's member API. Recorded as a membership; Crossref's API is not QUT's contract.
  name: Crossref membership
  slug: crossref-membership
- description: QUT's Research Organization Registry identifier is https://ror.org/03pnv4752. The canonical machine-readable identifier for the institution itself, used across DataCite, Crossref and ORCID metadata.
  name: ROR registration
  slug: ror-registration
- description: QUT is a member of the Australian Access Federation, which is interfederated with eduGAIN. Five entity descriptors naming QUT appear in the production aggregate; three are QUT-operated (the IdP at idp
  name: Australian Access Federation membership
  slug: australian-access-federation-membership
- baseURL: https://eprints.qut.edu.au/cgi/oai2
  baseurl_source: declared
  description: OAuth 2.0 authorization and device / CIBA initiation.
  name: Queensland University of Technology Authorization API
  slug: qut-authorization-api
- baseURL: https://eprints.qut.edu.au/cgi/oai2
  baseurl_source: declared
  description: OpenID Connect Dynamic Client Registration.
  name: Queensland University of Technology Client Registration API
  slug: qut-client-registration-api
- baseURL: https://eprints.qut.edu.au/cgi/oai2
  baseurl_source: declared
  description: EPrints REST dataset navigation.
  name: Queensland University of Technology Datasets API
  slug: qut-datasets-api
- baseURL: https://eprints.qut.edu.au/cgi/oai2
  baseurl_source: declared
  conformant_ops: 3
  description: Provider metadata documents.
  name: Queensland University of Technology Discovery API
  slug: qut-discovery-api
- baseURL: https://eprints.qut.edu.au/cgi/oai2
  baseurl_source: declared
  description: End-user claims and session termination.
  name: Queensland University of Technology Identity API
  slug: qut-identity-api
- baseURL: https://eprints.qut.edu.au/cgi/oai2
  baseurl_source: declared
  description: The six OAI-PMH 2.0 verbs, all dispatched from a single /oai2 resource by the `verb` parameter.
  name: Queensland University of Technology OAI PMH API
  slug: qut-oai-pmh-api
- baseURL: https://eprints.qut.edu.au/cgi/oai2
  baseurl_source: declared
  description: Token issuance, inspection and revocation.
  name: Queensland University of Technology Token API
  slug: qut-token-api
artifact_total: 27
common:
- group: company
  title: ''
  type: Website
  url: https://www.qut.edu.au/
- group: other
  href: https://artifacts.apis.io/qut/identity-federation/qut-identity-federation.yml
  title: ''
  type: IdentityFederation
  url: identity-federation/qut-identity-federation.yml
- group: design
  href: https://artifacts.apis.io/qut/conformance/qut-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qut-conformance.yml
- group: auth
  href: https://artifacts.apis.io/qut/authentication/qut-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qut-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qut/scopes/qut-scopes.yml
  title: ''
  type: Scopes
  url: scopes/qut-scopes.yml
- group: design
  href: https://artifacts.apis.io/qut/errors/qut-errors.yml
  title: ''
  type: Errors
  url: errors/qut-errors.yml
- group: design
  href: https://artifacts.apis.io/qut/lifecycle/qut-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qut-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qut/rules/qut-openapi-rules.yml
  title: ''
  type: Rules
  url: rules/qut-openapi-rules.yml
- group: design
  href: https://artifacts.apis.io/qut/vocabulary/qut-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qut-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/qut/json-ld/qut-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qut-context.jsonld
- group: agent
  href: https://artifacts.apis.io/qut/mcp/qut-eresearch-docs-mcp.yml
  title: ''
  type: MCP
  url: mcp/qut-eresearch-docs-mcp.yml
- group: other
  title: ''
  type: ResearchRepository
  url: https://eprints.qut.edu.au/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://qut.primo.exlibrisgroup.com/discovery/search?vid=61QUT_INST:QUT
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.qut.edu.au/research/office-of-eresearch
- group: docs
  title: ''
  type: Documentation
  url: https://www.library.qut.edu.au/about/collections/qut-eprints/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/eresearchqut
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/qcr
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/school/queensland-university-of-technology/
- group: auth
  href: https://artifacts.apis.io/qut/security/qut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qut-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/qut/plans/qut-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qut-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qut/rate-limits/qut-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qut-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qut/finops/qut-finops.yml
  title: ''
  type: FinOps
  url: finops/qut-finops.yml
- group: other
  href: https://artifacts.apis.io/qut/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Queensland University of Technology (QUT) is a public research university in Brisbane, Australia, serving around 50,000 students with an applied emphasis in teaching and research. It is not an API producer and it publishes no developer portal, no API keys and no OpenAPI of its own — but it is one of the few institutions in this cohort whose machine-readable surfaces are genuinely its own engineering rather than a vendor''s contract running under its name. Three surfaces were verified live on QUT-owned infrastructure inside APNIC allocation QUT-AU (AS7575), with no CNAME to a managed platform: the QUT ePrints OAI-PMH 2.0 repository interface at eprints.qut.edu.au, fully public and advertising oai_dc, oai_bibl, oai_openaire and uketd_dc; a self-hosted Shibboleth SAML 2.0 identity provider at idp.qut.edu.au registered in the Australian Access Federation and asserting the qut.edu.au scope; and a Keycloak OpenID Connect authorization server at esoe.qut.edu.au publishing a complete
  discovery document, JWKS, RFC 8414 metadata, dynamic client registration, PAR, CIBA and certificate-bound tokens, brokering interactive login to Microsoft Entra ID. QUT eResearch additionally publishes a public agent plugin marketplace carrying an MCP server definition, which is rare for a university — though the documentation host it targets, docs.eres.qut.edu.au, resolves publicly to an RFC 1918 private address and is unreachable from outside QUT. Everything else is bought: library discovery is an Ex Libris Primo VE tenancy, the LMS is Instructure Canvas, research data is contributed to ARDC''s national registry, and identity is registered in DataCite, Crossref and ROR. Those relationships are recorded here; their contracts are not, because they are not QUT''s. There is no open data portal, no course or timetable API, and no public route to a credential for the one authorization server QUT does run.'
examples:
- key_count: 55
  name: Queensland University of Technology Esoe Openid Configuration
  slug: qut-esoe-openid-configuration
finops:
- has_sources: true
  method: generated
  name: Queensland University of Technology Finops
  primary_unit: ''
  service_category: Education
  slug: qut-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qut.png
json_schemas:
- name: QUT ESOE OpenID Provider Metadata
  property_count: 24
  slug: qut-esoe-openid-configuration
- name: QUT ePrints OAI-PMH Identify Response
  property_count: 9
  slug: qut-oai-pmh-identify
- name: QUT ePrints OAI-PMH Metadata Format
  property_count: 3
  slug: qut-oai-pmh-metadata-format
jsonld:
- class_count: 24
  name: Qut Context
  property_count: 3
  slug: qut-context
layout: provider
modified: '2026-09-01'
name: Queensland University of Technology
nav: Providers
network: true
overview: 'Queensland University of Technology publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Authorization API, Client Registration API, Datasets API, and 13 more. Tagged areas include University, Higher Education, Education, Australia, and Research.


  The Queensland University of Technology catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Queensland University of Technology''s developer surface includes authentication, documentation, GitHub presence, and 20 more developer resources.'
plans:
- name: Queensland University of Technology Plans Pricing
  plan_count: 2
  slug: qut-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Queensland University of Technology Rate Limits
  slug: qut-rate-limits
rules:
- authorship: derived
  effective_rule_count: 9
  extends: []
  name: Queensland University of Technology — openapi rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: qut-openapi-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 18.4
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.71
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 11.4
    contract_quality: 29.2
    developer_ergonomics: 20.9
    discoverability: 82.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 21.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qut/qut-2026-10-11T113103.png
security:
- kind: authentication
  name: Queensland University of Technology Authentication
  slug: qut-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Queensland University of Technology Domain Security
  slug: qut-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qut
tags:
- University
- Higher Education
- Education
- Australia
- Research
- Research Repository
- Identity Federation
- OAI-PMH
- SAML
- Institutional Repository
- Open Access
website: https://www.qut.edu.au/
---
