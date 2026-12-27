---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: University of Cambridge Agentic Access
  operation_count: 39
  slug: university-of-cambridge-agentic-access
  summary_line: 39 operations
api_count: 1
apis:
- description: The University's central web authentication service. Raven OAuth2 conforms to OpenID Connect; applications register client credentials to authenticate Cambridge users. An identity/SSO interface rather
  name: Raven Authentication (OAuth2 / OpenID Connect)
  slug: raven
- description: UIS API Gateway (ALPHA) publishing read-oriented REST APIs — University Card, University Student (CamSIS-sourced), and University Human Resources (CHRIS-sourced). Interactive "try this API" docs on th
  name: Cambridge API Gateway (Card / Student / HR)
  slug: gateway
- description: Cambridge's open-access research repository (Apollo) on the DSpace platform, exposing OAI-PMH metadata harvesting and a DSpace REST API. Managed by Cambridge University Library Open Research Systems.
  name: Apollo Institutional Repository API (DSpace)
  slug: apollo
- baseURL: https://www.lookup.cam.ac.uk/api/v1/
  baseurl_source: declared
  description: 'Methods for querying and manipulating groups. #### The fetch parameter for groups All methods that return groups also accept an optional `fetch` parameter that may be used to request additional inform'
  name: University of Cambridge Group API
  slug: university-of-cambridge-group-api
- baseURL: https://www.lookup.cam.ac.uk/api/v1/
  baseurl_source: declared
  description: Common methods for searching for objects in the Lookup/Ibis database.
  name: University of Cambridge Ibis API
  slug: university-of-cambridge-ibis-api
- baseURL: https://www.lookup.cam.ac.uk/api/v1/
  baseurl_source: declared
  description: 'Methods for querying and manipulating institutions. #### The fetch parameter for institutions All methods that return institutions also accept an optional `fetch` parameter that may be used to request'
  name: University of Cambridge Institution API
  slug: university-of-cambridge-institution-api
- baseURL: https://www.lookup.cam.ac.uk/api/v1/
  baseurl_source: declared
  description: 'Methods for querying and manipulating people. #### Notes on the fetch parameter All methods that return people, institutions or groups also accept an optional `fetch` parameter that may be used to req'
  name: University of Cambridge Person API
  slug: university-of-cambridge-person-api
- description: The University's Shibboleth identity provider, publishing signed SAML 2.0 IdP metadata at https://shib.raven.cam.ac.uk/shibboleth. The EntityDescriptor carries entityID https://shib.raven.cam.ac.uk/sh
  name: Cambridge Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: shibboleth-idp
- description: OAI-PMH 2.0 harvesting interface for Apollo, the University's institutional repository, served from Cambridge's own host. Identify returns repositoryName "Apollo - University of Cambridge Repository",
  name: Apollo OAI-PMH metadata harvesting endpoint
  slug: apollo-oai-pmh
- description: The Cambridge University Library digital collections platform exposes IIIF Presentation API 2.1 manifests at cudl.lib.cam.ac.uk/iiif/<item-id> and IIIF Image API 2.1 endpoints at images.lib.cam.ac.uk/
  name: Cambridge Digital Library IIIF APIs
  slug: cudl-iiif
- description: Cambridge's library discovery layer runs on Ex Libris Primo VE. idiscover.lib.cam.ac.uk is a CNAME to cam.primo.exlibrisgroup.com -> eu00.primo.exlibrisgroup.com, and the landing URL redirects to /dis
  name: iDiscover library discovery (Ex Libris Primo VE) — TENANT
  slug: idiscover-primo
- description: 'Cambridge''s current research information system (CRIS) is Symplectic Elements, reached at elements.admin.cam.ac.uk. The host sits under cam.ac.uk but resolves via CNAME to cam.elements.symplectic.org '
  name: Symplectic Elements research information system — TENANT
  slug: elements-symplectic
artifact_total: 34
collections:
- collection_type: open
  name: Lookup/Ibis web service group API
  slug: open-university-of-cambridge-group-api
- collection_type: open
  name: Lookup/ web service group ibis API
  slug: open-university-of-cambridge-ibis-api
- collection_type: open
  name: Lookup/Ibis web service group institution API
  slug: open-university-of-cambridge-institution-api
- collection_type: open
  name: Lookup/Ibis web service group person API
  slug: open-university-of-cambridge-person-api
common:
- group: other
  href: https://artifacts.apis.io/university-of-cambridge/capabilities/university-of-cambridge-capability-edges.yml
  title: University of Cambridge Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-cambridge-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/university-of-cambridge/agentic-access/university-of-cambridge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-cambridge-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/university-of-cambridge/security/university-of-cambridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-cambridge-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/university-of-cambridge/authentication/university-of-cambridge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-cambridge-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.cam.ac.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.api.apps.cam.ac.uk/
- group: build
  title: ''
  type: SourceCode
  url: https://gitlab.developers.cam.ac.uk/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Cambridge_Uni
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-cambridge/
- group: commercial
  href: https://artifacts.apis.io/university-of-cambridge/plans/university-of-cambridge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-cambridge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-cambridge/rate-limits/university-of-cambridge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-cambridge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-cambridge/finops/university-of-cambridge-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-cambridge-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-cambridge/review.yml
  title: ''
  type: Review
  url: review.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cam.ac.uk/rss/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lookup.cam.ac.uk/doc/ws-doc/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.api.apps.cam.ac.uk/apis
- group: other
  title: ''
  type: IdentityFederation
  url: https://shib.raven.cam.ac.uk/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.repository.cam.ac.uk/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.lib.cam.ac.uk/idiscover
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.hpc.cam.ac.uk/
- group: other
  title: ''
  type: AIPolicy
  url: https://guidebook.devops.uis.cam.ac.uk/standards/genai-policy/
- group: build
  title: ''
  type: AITooling
  url: https://gitlab.developers.cam.ac.uk/uis/devops/ai/agent-skills
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.undergraduate.study.cam.ac.uk/courses
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cam.ac.uk/about-this-site/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cam.ac.uk/about-this-site/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help.uis.cam.ac.uk/
- group: design
  href: https://artifacts.apis.io/university-of-cambridge/conformance/university-of-cambridge-education-standards.yml
  title: ''
  type: Conformance
  url: conformance/university-of-cambridge-education-standards.yml
- group: design
  href: https://artifacts.apis.io/university-of-cambridge/lifecycle/university-of-cambridge-gateway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-cambridge-gateway-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-cambridge/errors/university-of-cambridge-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-cambridge-errors.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-cambridge/terms/university-of-cambridge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-cambridge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-cambridge/privacy/university-of-cambridge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-cambridge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/university-of-cambridge/eligibility/university-of-cambridge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/university-of-cambridge-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/university-of-cambridge/ai-preferences/university-of-cambridge-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/university-of-cambridge-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-cambridge/data-license/university-of-cambridge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-cambridge-data-license.yml
created: '2026-06-03'
description: 'The University of Cambridge (founded 1209) is a public collegiate research university and Russell Group member whose programmable footprint is unusually real for a university, and is operated in-house by University Information Services (UIS) rather than bought in. Verified institution-operated surfaces: the Lookup/Ibis directory web service, which publishes a first-party OpenAPI 3.0 document at www.lookup.cam.ac.uk/openapi-3.0.yaml (39 paths, byte-identical to the copy held here); an API Gateway on the University''s own domain (api.apps.cam.ac.uk) whose developer portal lists ten published APIs — Lookup, University Card, University Photo, University Student, University Human Resources, OAuth2, Raven device statistics, Institutional identifier mapping, Undergraduate Admissions and Staff On Costs — fronted by a live OpenID Connect discovery document; a Shibboleth SAML 2.0 identity provider publishing signed IdP metadata; the Apollo institutional repository, self-hosted DSpace
  8.1 on Cambridge IP space with a DSpace REST API and an OAI-PMH endpoint serving eleven metadata formats and minting DataCite DOIs under prefix 10.17863; and the Cambridge Digital Library IIIF Presentation and Image APIs. Honest limits: only the Lookup contract is published as a downloadable machine-readable spec, every gateway API requires registered client credentials before it will answer, and there is no public status page for the API platform. Library discovery (iDiscover, Ex Libris Primo VE) and the research information system (Symplectic Elements) run under Cambridge subdomains but are vendor platforms — they are recorded here as tenant relationships, not as Cambridge contracts.'
examples:
- key_count: 1
  name: University of Cambridge Group Example
  slug: university-of-cambridge-group-example
- key_count: 1
  name: University of Cambridge Institution Example
  slug: university-of-cambridge-institution-example
- key_count: 1
  name: University of Cambridge Person Example
  slug: university-of-cambridge-person-example
finops:
- has_sources: true
  method: generated
  name: University of Cambridge Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-cambridge-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-cambridge.png
json_schemas:
- name: Group
  property_count: 7
  slug: university-of-cambridge-group
- name: Institution
  property_count: 6
  slug: university-of-cambridge-institution
- name: Person
  property_count: 9
  slug: university-of-cambridge-person
json_structures:
- name: University of Cambridge Group Structure
  property_count: 6
  slug: university-of-cambridge-group-structure
- name: University of Cambridge Institution Structure
  property_count: 4
  slug: university-of-cambridge-institution-structure
- name: University of Cambridge Person Structure
  property_count: 8
  slug: university-of-cambridge-person-structure
jsonld:
- class_count: 22
  name: University Of Cambridge Context
  property_count: 2
  slug: university-of-cambridge-context
layout: provider
modified: '2026-08-19'
name: University of Cambridge
nav: Providers
network: true
overview: 'University of Cambridge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Group API, Ibis API, Institution API, and 9 more. Tagged areas include Education, Higher Education, University, Research, and United Kingdom.


  The University of Cambridge catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of Cambridge''s developer surface includes authentication, engineering blog, documentation, API reference, support, and 29 more developer resources.'
plans:
- name: University of Cambridge Plans Pricing
  plan_count: 2
  slug: university-of-cambridge-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: University of Cambridge Rate Limits
  slug: university-of-cambridge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: University of Cambridge — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: university-of-cambridge-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: University of Cambridge API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 3
  slug: university-of-cambridge-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 18.4
      score: 28.3
      weight: 0.15
    base: 44.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.03
  coverage:
    artifact_dirs: 32
    catalog_earned: 53.9
    catalog_earned_first_party: 0.0
    catalog_gap: 61.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 66.1
    developer_ergonomics: 39.5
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
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-cambridge/university-of-cambridge-2026-06-20T200140.png
security:
- kind: authentication
  name: University of Cambridge Authentication
  slug: university-of-cambridge-authentication
  summary_line: http/oauth2/openIdConnect/saml · 3 schemes
- kind: domain-security
  name: University of Cambridge Domain Security
  slug: university-of-cambridge-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: university-of-cambridge
tags:
- Education
- Higher Education
- University
- Research
- United Kingdom
- Russell Group
- Identity
- Identity Federation
- Research Data
- Open Access
- Research Repository
- Library
- Digital Collections
- Developer Tools
website: https://www.cam.ac.uk/
---
