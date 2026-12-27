---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: false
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 1
  name: University of Edinburgh Agentic Access
  operation_count: 14
  slug: university-of-edinburgh-agentic-access
  summary_line: 14 operations · 1 human-in-the-loop
api_count: 6
apis:
- baseURL: https://elm.edina.ac.uk/api/v1
  baseurl_source: declared
  description: OpenAI-compatible generative-AI gateway built and run by EDINA at the University of Edinburgh, described by its own metadata as delivering generative AI to UK tertiary education. /api/v1/models and /a
  name: ELM — Edinburgh Language Models API
  slug: elm-api
- description: 'Shibboleth Identity Provider publishing SAML 2.0 entity metadata unauthenticated at a stable URL, entityID https://idp.ed.ac.uk/shibboleth. Advertises the full SAML 2.0 binding set for SSO and Single '
  name: University of Edinburgh Shibboleth Identity Provider
  slug: identity-federation
- description: The University's Enterprise APIs programme — Student Records, Timetabling and Staff APIs — runs on a WSO2 Choreo gateway at api.ed.ac.uk. The gateway is live and Edinburgh-operated, but every probed p
  name: Enterprise API Gateway (gated)
  slug: enterprise-api-gateway
- description: Edinburgh Research Explorer is the University's public research information portal, running on Elsevier Pure. The research outputs, the people and the DOIs are Edinburgh's; the API contract is Elsevie
  name: Edinburgh Research Explorer (Elsevier Pure) — tenant
  slug: pure-research-explorer
- description: DiscoverEd is the University Library's discovery layer, an Ex Libris Primo tenancy on an Edinburgh subdomain. The holdings are Edinburgh's; the search API is Ex Libris's product and is not saved under
  name: DiscoverEd Library Discovery (Ex Libris Primo) — tenant
  slug: discovered-primo
- baseURL: https://catalogue.eidf.ac.uk/api/3/action
  baseurl_source: contract
  conformant_ops: 4
  description: Read actions on the EIDF Data Catalogue
  name: University of Edinburgh Catalogue API
  slug: university-of-edinburgh-catalogue-api
- baseURL: https://datashare.ed.ac.uk/server/oai/request
  baseurl_source: declared
  description: OAI-PMH 2.0 metadata harvesting for Edinburgh DataShare
  name: University of Edinburgh OAI PMH API
  slug: university-of-edinburgh-oai-pmh-api
- baseURL: https://datashare.ed.ac.uk/server/api
  baseurl_source: declared
  conformant_ops: 4
  description: Service root, communities, collections and discovery for Edinburgh DataShare
  name: University of Edinburgh Repository API
  slug: university-of-edinburgh-repository-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/university-of-edinburgh/capabilities/university-of-edinburgh-capability-edges.yml
  title: University of Edinburgh Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-edinburgh-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.ed.ac.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ed.ac.uk/information-services/enterprise-architecture/application-integration/apis-and-connectors
- group: build
  title: ''
  type: GitHub
  url: https://github.com/uoe-is-apps
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-edinburgh/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ed.ac.uk/about/website/website-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ed.ac.uk/data-protection
- group: operate
  title: ''
  type: Support
  url: https://www.ed.ac.uk/information-services/help-consultancy
- group: company
  title: ''
  type: Blog
  url: https://libraryblogs.is.ed.ac.uk/datablog/
- group: other
  title: ''
  type: ResearchRepository
  url: https://datashare.ed.ac.uk/
- group: other
  title: ''
  type: ResearchRepository
  url: https://era.ed.ac.uk/
- group: other
  title: ''
  type: OpenData
  url: https://catalogue.eidf.ac.uk/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.ed.ac.uk/idp/shibboleth
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.drps.ed.ac.uk/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://discovered.ed.ac.uk/
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.epcc.ed.ac.uk/
- group: other
  title: ''
  type: ResearchComputing
  url: https://portal.eidf.ac.uk/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.ed.ac.uk/ai/guidance
- group: build
  title: ''
  type: AITooling
  url: https://information-services.ed.ac.uk/computing/comms-and-collab/elm
- group: auth
  href: https://artifacts.apis.io/university-of-edinburgh/authentication/university-of-edinburgh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-edinburgh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/university-of-edinburgh/scopes/university-of-edinburgh-scopes.yml
  title: ''
  type: Scopes
  url: scopes/university-of-edinburgh-scopes.yml
- group: design
  href: https://artifacts.apis.io/university-of-edinburgh/errors/university-of-edinburgh-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-edinburgh-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-edinburgh/lifecycle/university-of-edinburgh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-edinburgh-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-edinburgh/conformance/university-of-edinburgh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-edinburgh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/university-of-edinburgh/agentic-access/university-of-edinburgh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-edinburgh-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/university-of-edinburgh/security/university-of-edinburgh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-edinburgh-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-edinburgh/plans/university-of-edinburgh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-edinburgh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-edinburgh/rate-limits/university-of-edinburgh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-edinburgh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-edinburgh/finops/university-of-edinburgh-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-edinburgh-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-edinburgh/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-edinburgh/terms/university-of-edinburgh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-edinburgh-terms-of-service.yml
created: '2026-06-03'
description: 'The University of Edinburgh is a public research university in Scotland, founded in 1582, a member of the Russell Group and ranked #19 in the QS World University Rankings. Its programmable footprint is real but narrow, and it is not where the catalog previously said it was. Re-profiled on 2026-08-19 against the operator axis, the institution genuinely operates: two DSpace 8.3 research repositories on its own domain (Edinburgh DataShare and the Edinburgh Research Archive) each with a REST API and an OAI-PMH 2.0 endpoint minting DataCite DOIs under the University prefix 10.7488; a Shibboleth Identity Provider publishing SAML 2.0 metadata unauthenticated; a CKAN 2.11.3 open-data catalogue for the Edinburgh International Data Facility; and ELM (Edinburgh Language Models), an OpenAI-compatible generative-AI gateway that EDINA operates for UK tertiary education — the one surface here where Edinburgh is clearly a producer rather than a buyer. An Enterprise API programme runs on a
  WSO2 Choreo gateway at api.ed.ac.uk, which is live but exposes no public route, catalogue or developer portal, and whose own public project pages returned HTTP 500 on every probe. The library discovery layer (Ex Libris Primo) and the research information system (Elsevier Pure) are vendor platforms recorded here as tenant relationships, not as Edinburgh contracts. This profile is deliberately smaller than the June 2026 one: the seven OpenAPI documents previously held for this institution described the DSpace 6 legacy /rest API, which is retired and now returns 404.'
examples:
- key_count: 2
  name: University of Edinburgh Datashare 401 Example
  slug: university-of-edinburgh-datashare-401-example
- key_count: 2
  name: University of Edinburgh Datashare Collections Example
  slug: university-of-edinburgh-datashare-collections-example
- key_count: 2
  name: University of Edinburgh Datashare Communities Example
  slug: university-of-edinburgh-datashare-communities-example
- key_count: 2
  name: University of Edinburgh Datashare Root Example
  slug: university-of-edinburgh-datashare-root-example
- key_count: 2
  name: University of Edinburgh Eidf Package Show Example
  slug: university-of-edinburgh-eidf-package-show-example
- key_count: 2
  name: University of Edinburgh Era Communities Example
  slug: university-of-edinburgh-era-communities-example
finops:
- has_sources: true
  method: generated
  name: University of Edinburgh Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-edinburgh-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-edinburgh.png
json_schemas:
- name: EIDF Data Catalogue Dataset (CKAN package)
  property_count: 16
  slug: university-of-edinburgh-ckan-package
- name: DSpace 8 Community (Edinburgh DataShare / ERA)
  property_count: 8
  slug: university-of-edinburgh-dspace-community
jsonld:
- class_count: 4
  name: University Of Edinburgh Context
  property_count: 5
  slug: university-of-edinburgh-context
layout: provider
modified: '2026-08-19'
name: University of Edinburgh
nav: Providers
network: true
overview: 'University of Edinburgh publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including ELM — Edinburgh Language Models API, Catalogue API, OAI PMH API, and 5 more. Tagged areas include University, Higher Education, Education, United Kingdom, and Scotland.


  The University of Edinburgh catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of Edinburgh''s developer surface includes documentation, GitHub presence, support, engineering blog, authentication, and 26 more developer resources.'
plans:
- name: University of Edinburgh Plans Pricing
  plan_count: 2
  slug: university-of-edinburgh-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: University of Edinburgh Rate Limits
  slug: university-of-edinburgh-rate-limits
rules:
- authorship: derived
  effective_rule_count: 5
  extends: []
  name: University of Edinburgh — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: university-of-edinburgh-jsonschema-spectral-rules
- authorship: derived
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: University of Edinburgh API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 4
  slug: university-of-edinburgh-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 18.4
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.14
  coverage:
    artifact_dirs: 25
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 60.2
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/university-of-edinburgh/university-of-edinburgh-2026-06-20T200145.png
security:
- kind: authentication
  name: University of Edinburgh Authentication
  slug: university-of-edinburgh-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Edinburgh Domain Security
  slug: university-of-edinburgh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-edinburgh
tags:
- University
- Higher Education
- Education
- United Kingdom
- Scotland
- Russell Group
- Research Repository
- Open Data
- Identity Federation
- Research Computing
- OAI-PMH
- Artificial Intelligence
website: https://www.ed.ac.uk/
---
