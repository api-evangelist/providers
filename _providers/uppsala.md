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
  - rate-limits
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Uppsala University Agentic Access
  operation_count: 7
  slug: uppsala-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: The Norse World REST-API, part of the Norse World research infrastructure at Uppsala University's Department of Scandinavian Languages, provides access to attestation and location records of foreign p
  name: Norse World REST-API
  slug: norseworld
- description: DiVA (Academic Archive On-line) is Uppsala University Library's institutional repository for publications and research data produced by the university's researchers and students. It exposes an OAI-PMH
  name: DiVA OAI-PMH
  slug: diva-oai
- description: Uppsala University runs its own Shibboleth Identity Provider and publishes its SAML 2.0 federation metadata as a machine-readable EntityDescriptor. It is registered in SWAMID, the Swedish identity fed
  name: Uppsala University SAML 2.0 Identity Provider Metadata
  slug: idp-saml
- baseURL: https://ucdpapi.pcr.uu.se/api/
  baseurl_source: declared
  description: The BattleDeaths API from Uppsala University — 1 operation(s) for battledeaths.
  name: Uppsala University BattleDeaths API
  phrasing_intents:
  - id: getApiBattleDeathsByVersion
    intent: Get battle deaths data
    question: How many battle deaths were recorded in a given year?
  phrasing_ops: 1
  slug: uppsala-battledeaths-api
- baseURL: https://ucdpapi.pcr.uu.se/api/
  baseurl_source: declared
  description: The Dyadic API from Uppsala University — 1 operation(s) for dyadic.
  name: Uppsala University Dyadic API
  phrasing_intents:
  - id: getApiDyadicByVersion
    intent: Get dyadic conflict data
    question: Can I get dyadic conflict data for a specific year?
  phrasing_ops: 1
  slug: uppsala-dyadic-api
- baseURL: https://ucdpapi.pcr.uu.se/api/
  baseurl_source: declared
  description: The GEDEvents API from Uppsala University — 1 operation(s) for gedevents.
  name: Uppsala University GEDEvents API
  phrasing_intents:
  - id: getApiGEDEventsByVersion
    intent: Get georeferenced armed conflict events
    question: How many battle-related deaths were recorded in a country in a given year?
  phrasing_ops: 1
  slug: uppsala-gedevents-api
- baseURL: https://ucdpapi.pcr.uu.se/api/
  baseurl_source: declared
  description: The NonState API from Uppsala University — 1 operation(s) for nonstate.
  name: Uppsala University NonState API
  phrasing_intents:
  - id: getApiNonStateByVersion
    intent: Get non-state conflict data for a version
    question: Where can I get non-state conflict events for a given year?
  phrasing_ops: 1
  slug: uppsala-nonstate-api
- baseURL: https://ucdpapi.pcr.uu.se/api/
  baseurl_source: declared
  description: The OneSided API from Uppsala University — 1 operation(s) for onesided.
  name: Uppsala University OneSided API
  phrasing_intents:
  - id: getApiOneSidedByVersion
    intent: Get one-sided violence data
    question: How many one-sided attacks happened in a country in a given year?
  phrasing_ops: 1
  slug: uppsala-onesided-api
- baseURL: https://ucdpapi.pcr.uu.se/api/
  baseurl_source: declared
  description: The OrganizedViolenceCY API from Uppsala University — 1 operation(s) for organizedviolencecy.
  name: Uppsala University OrganizedViolenceCY API
  phrasing_intents:
  - id: getApiOrganizedviolencecyByVersion
    intent: Get organized violence country-year data
    question: Can I get organized violence country-year data for a single year?
  phrasing_ops: 1
  slug: uppsala-organizedviolencecy-api
- baseURL: https://ucdpapi.pcr.uu.se/api/
  baseurl_source: declared
  description: The UcdpPrioConflict API from Uppsala University — 1 operation(s) for ucdpprioconflict.
  name: Uppsala University UcdpPrioConflict API
  phrasing_intents:
  - id: getApiUcdpPrioConflictByVersion
    intent: Get the UCDP/PRIO conflict dataset
    question: Where can I download the UCDP/PRIO armed conflict dataset?
  phrasing_ops: 1
  slug: uppsala-ucdpprioconflict-api
artifact_total: 40
collections:
- collection_type: open
  name: UCDP - The Public BattleDeaths API
  slug: open-uppsala-battledeaths-api
- collection_type: open
  name: UCDP - The Public BattleDeaths Dyadic API
  slug: open-uppsala-dyadic-api
- collection_type: open
  name: UCDP - The Public BattleDeaths GEDEvents API
  slug: open-uppsala-gedevents-api
- collection_type: open
  name: UCDP - The Public BattleDeaths NonState API
  slug: open-uppsala-nonstate-api
- collection_type: open
  name: UCDP - The Public BattleDeaths OneSided API
  slug: open-uppsala-onesided-api
- collection_type: open
  name: UCDP - The Public BattleDeaths OrganizedViolenceCY API
  slug: open-uppsala-organizedviolencecy-api
- collection_type: open
  name: UCDP - The Public BattleDeaths UcdpPrioConflict API
  slug: open-uppsala-ucdpprioconflict-api
common:
- group: design
  href: https://artifacts.apis.io/uppsala/rules/uppsala-rules.yml
  title: ''
  type: Spectral
  url: rules/uppsala-rules.yml
- group: design
  href: https://artifacts.apis.io/uppsala/rules/uppsala-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/uppsala-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/uppsala/data-model/uppsala-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uppsala-data-model.yml
- group: auth
  href: https://artifacts.apis.io/uppsala/security/uppsala-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/uppsala-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/uppsala/overlays/uppsala-battledeaths-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uppsala-battledeaths-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/uppsala/llms/uppsala-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uppsala-llms.txt
- group: auth
  href: https://artifacts.apis.io/uppsala/well-known/uppsala-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uppsala-security.txt
- group: agent
  href: https://artifacts.apis.io/uppsala/well-known/uppsala-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uppsala-well-known.yml
- group: other
  href: https://artifacts.apis.io/uppsala/hosts/uppsala-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uppsala-hosts.yml
- group: build
  href: https://artifacts.apis.io/uppsala/integrations/uppsala-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/uppsala-integration-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.uu.se/press
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.uppmax.uu.se/getting_started/get_started/
- group: company
  title: ''
  type: Website
  url: https://www.uu.se/
- group: docs
  title: ''
  type: Documentation
  url: https://ucdp.uu.se/apidocs/
- group: docs
  title: ''
  type: APIReference
  url: https://ucdp.uu.se/apidocs/
- group: other
  title: ''
  type: ResearchRepository
  url: https://uu.diva-portal.org/
- group: other
  title: ''
  type: IdentityFederation
  url: https://weblogin.uu.se/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://docs.uppmax.uu.se/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.uu.se/en/study/course
- group: build
  title: ''
  type: AITooling
  url: https://www.uu.se/en/staff/service-and-tools/ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uu.se/en/about-uu/data-protection-policy
- group: operate
  title: ''
  type: Support
  url: https://www.uu.se/en/contact-and-organisation
- group: company
  title: ''
  type: Blog
  url: https://www.uu.se/en/news
- group: build
  title: ''
  type: GitHub
  url: https://github.com/uppsala-university
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UppsalaConflictDataProgram
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/uppsala-university/
- group: design
  href: https://artifacts.apis.io/uppsala/conformance/uppsala-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uppsala-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uppsala/agentic-access/uppsala-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uppsala-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uppsala/security/uppsala-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uppsala-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uppsala/security/uppsala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uppsala-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uppsala/authentication/uppsala-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uppsala-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/uppsala/plans/uppsala-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uppsala-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uppsala/rate-limits/uppsala-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uppsala-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uppsala/finops/uppsala-finops.yml
  title: ''
  type: FinOps
  url: finops/uppsala-finops.yml
- group: other
  href: https://artifacts.apis.io/uppsala/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/uppsala/privacy/uppsala-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uppsala-privacy-policy.yml
coverage:
  checked: '2026-08-30'
  detail: 'Uppsala operates real, first-party machine-readable surfaces and all of them were reached live. The UCDP API answers 401 without the free x-ucdp-access-token header, which is the documented behaviour and grades live rather than dead. Norse World returns application/json and valid GeoJSON. DiVA answers a full OAI-PMH 2.0 Identify with adminEmail diva-support@ub.uu.se, eight metadata prefixes and eight sets. weblogin.uu.se serves a signed SAML 2.0 EntityDescriptor registered by SWAMID. What Uppsala does NOT have is a central developer portal or an open-data portal: data.uu.se, opendata.uu.se and api.uu.se do not resolve, and the course catalog at uu.se/en/study/course is a human-readable listing with no published API. The /.well-known/ security.txt served on uu.se is the SiteVision CMS vendor''s boilerplate (contact soc@sitevision.se), not an Uppsala vulnerability-disclosure programme, and is recorded as x-operator vendor so it is not credited to the institution.'
  evidence:
  - status: 401
    url: https://ucdpapi.pcr.uu.se/api/gedevents/24.1?pagesize=1
  - status: 200
    url: https://ucdp.uu.se/apidocs/
  - status: 200
    url: https://norseworld.nordiska.uu.se/shared/getLocationAPI.php?format=geojson
  - status: 200
    url: https://uu.diva-portal.org/dice/oai?verb=Identify
  - status: 200
    url: https://weblogin.uu.se/idp/shibboleth
  - status: 200
    url: https://docs.uppmax.uu.se/
  - status: 0
    url: https://data.uu.se/
  - status: 0
    url: https://api.uu.se/
  - status: 404
    url: https://www.uu.se/llms.txt
  reason: auth-required
  state: gated
created: '2026-06-03'
description: 'Uppsala University (Uppsala universitet) is Sweden''s oldest university, founded in 1477, and a public research university ranked #103 in the QS World University Rankings 2025. It operates no central developer portal and no institution-wide open-data portal — data.uu.se, opendata.uu.se and api.uu.se do not resolve — so its programmable footprint is decentralized, sitting inside individual research infrastructures, the university library, and IT services. Four surfaces were verified live as institution-operated: the Uppsala Conflict Data Program (UCDP) REST API at ucdpapi.pcr.uu.se, which is the university''s most substantial public API and requires a free token; the Norse World REST-API at norseworld.nordiska.uu.se, returning JSON, GeoJSON and JSON-LD; the DiVA OAI-PMH endpoint at uu.diva-portal.org, notable because Uppsala University Library builds and hosts the DiVA platform for the whole Swedish DiVA consortium rather than renting it from a vendor; and the university''s
  SWAMID-registered Shibboleth SAML 2.0 identity provider at weblogin.uu.se, which publishes machine-readable federation metadata. No Figshare, Elsevier Pure, Ex Libris or Dataverse contract is attributed to Uppsala in this profile.'
examples:
- key_count: 7
  name: Uppsala University Gedevents Example
  slug: uppsala-gedevents-example
- key_count: 7
  name: Uppsala University Ucdpprioconflict Example
  slug: uppsala-ucdpprioconflict-example
finops:
- has_sources: true
  method: derived
  name: Uppsala University Finops
  primary_unit: ''
  service_category: ''
  slug: uppsala-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uppsala.png
json_schemas:
- name: UcdpApiResponse
  property_count: 5
  slug: uppsala-apiresponse
- name: BattleDeathsDbAPIResponse
  property_count: 5
  slug: uppsala-battle-deaths-db-apiresponse
- name: DyadicDbAPIResponse
  property_count: 5
  slug: uppsala-dyadic-db-apiresponse
- name: GedDb
  property_count: 49
  slug: uppsala-gedevent
- name: NonStateDbAPIResponse
  property_count: 5
  slug: uppsala-non-state-db-apiresponse
- name: OneSidedDbAPIResponse
  property_count: 5
  slug: uppsala-one-sided-db-apiresponse
- name: OrganizedViolenceCYDbAPIResponse
  property_count: 5
  slug: uppsala-organized-violence-cydb-apiresponse
- name: OrganizedViolenceCYDb
  property_count: 74
  slug: uppsala-organizedviolencecy
- name: UcdpPrioConflictDb
  property_count: 28
  slug: uppsala-ucdpprioconflict
json_structures:
- name: Uppsala University Gedevent Structure
  property_count: 49
  slug: uppsala-gedevent-structure
- name: Uppsala University Ucdpprioconflict Structure
  property_count: 28
  slug: uppsala-ucdpprioconflict-structure
jsonld:
- class_count: 31
  name: Uppsala Context
  property_count: 3
  slug: uppsala-context
layout: provider
modified: '2026-08-30'
name: Uppsala University
nav: Providers
network: true
overview: 'Uppsala University publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including BattleDeaths API, Dyadic API, GEDEvents API, and 7 more. Tagged areas include University, Higher Education, Education, Sweden, and Public Research University.


  The Uppsala University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Uppsala University''s developer surface includes getting-started guide, documentation, API reference, support, engineering blog, GitHub presence, authentication, and 29 more developer resources.'
plans:
- name: Uppsala University Plans Pricing
  plan_count: 3
  slug: uppsala-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Uppsala University Rate Limits
  slug: uppsala-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Uppsala University — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: uppsala-jsonschema-spectral-rules
- authorship: derived
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Uppsala University API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: uppsala-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 18.4
      score: 34.6
      weight: 0.15
    base: 52.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.91
  coverage:
    artifact_dirs: 36
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.6
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 68.4
    developer_ergonomics: 46.5
    discoverability: 85.7
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/uppsala/uppsala-2026-06-20T200453.png
security:
- kind: authentication
  name: Uppsala University Authentication
  slug: uppsala-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Uppsala University Domain Security
  slug: uppsala-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Uppsala University Vulnerability Disclosure
  slug: uppsala-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: uppsala
tags:
- University
- Higher Education
- Education
- Sweden
- Public Research University
- Research Data
- Institutional Repository
- Identity Federation
- Research Computing
- Conflict Data
- Open Access
website: https://www.uu.se/
---
