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
api_count: 6
apis:
- description: Western's institutional identity provider, publishing machine-readable SAML 2.0 metadata through the Canadian Access Federation. entityID https://shibidp.uwo.ca/idp/shibboleth, mdui:DisplayName "Unive
  name: Western University Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: identity-federation
- description: Western Technology Services operates an Apereo CAS server at ssocas.uwo.ca. The CAS 3.0 protocol is publicly reachable — /cas/p3/serviceValidate returns a well-formed cas:serviceResponse to an anonymo
  name: Western Single Sign-On (Apereo CAS — CAS 3.0, SAML2, OIDC)
  slug: sso-cas
- description: The HAL+JSON REST API of Western University's Open Repository, reachable anonymously at https://uwo.scholaris.ca/server/api. The root document self-reports dspaceName "Western University's Open Reposi
  name: Scholarship@Western on Scholaris — DSpace REST API (tenant)
  slug: scholaris-rest
- description: OAI-PMH 2.0 metadata harvesting for Western University's Open Repository. Identify returns repositoryName "Western University's Open Repository", repositoryIdentifier uwo.scholaris.ca, adminEmail rscl
  name: Scholarship@Western OAI-PMH 2.0 provider (tenant)
  slug: scholaris-oai-pmh
- description: Western's research data repository, a Dataverse collection with alias "westernu" and affiliation "Western University" on Borealis, the Canadian Dataverse Repository operated by Scholars Portal. Reacha
  name: Western University Repository on Borealis — Dataverse API (tenant)
  slug: borealis-dataverse
- description: Western Libraries' discovery layer is Omni, the Ontario Council of University Libraries' shared Ex Libris Alma/Primo VE deployment. Western's view is ocul-uwo.primo.exlibrisgroup.com with vid=01OCUL_U
  name: Omni library discovery — Ex Libris Primo VE (tenant)
  slug: omni-primo
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://www.uwo.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://wts.uwo.ca/services/index.html
- group: operate
  title: ''
  type: Support
  url: https://wts.uwo.ca/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uwo.ca/legalcounsel/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/school/westernuniversity/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/westernu
- group: company
  title: ''
  type: Blog
  url: https://news.westernu.ca/
- group: company
  title: ''
  type: BlogRSS
  url: https://news.westernu.ca/feed
- group: other
  title: ''
  type: IdentityFederation
  url: https://ssocas.uwo.ca/cas/idp/metadata
- group: other
  title: ''
  type: ResearchRepository
  url: https://uwo.scholaris.ca/home
- group: build
  title: ''
  type: LibraryCatalog
  url: https://ocul-uwo.primo.exlibrisgroup.com/discovery/search?vid=01OCUL_UWO:UWO_DEFAULT
- group: learn
  title: ''
  type: CourseCatalog
  url: https://westerncalendar.uwo.ca/
- group: other
  title: ''
  type: AIPolicy
  url: https://ai.uwo.ca/governance/policies.html
- group: build
  title: ''
  type: AITooling
  url: https://ai.uwo.ca/resources/ai-tools.html
- group: auth
  href: https://artifacts.apis.io/western/authentication/western-authentication.yml
  title: ''
  type: Authentication
  url: authentication/western-authentication.yml
- group: design
  href: https://artifacts.apis.io/western/conformance/western-conformance.yml
  title: ''
  type: Conformance
  url: conformance/western-conformance.yml
- group: build
  href: https://artifacts.apis.io/western/examples/western-shibboleth-idp-caf-metadata-example.xml
  title: ''
  type: Examples
  url: examples/western-shibboleth-idp-caf-metadata-example.xml
- group: design
  href: https://artifacts.apis.io/western/json-ld/western-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/western-context.jsonld
- group: auth
  href: https://artifacts.apis.io/western/security/western-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/western-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/western/plans/western-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/western-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/western/rate-limits/western-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/western-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/western/finops/western-finops.yml
  title: ''
  type: FinOps
  url: finops/western-finops.yml
- group: other
  href: https://artifacts.apis.io/western/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Western University is a public research university in London, Ontario, Canada, ranked #120 in the QS World University Rankings order used by this cohort. Like almost every university, Western is a federation of buyers rather than an API producer: it runs no developer portal, no institutional API gateway (api.uwo.ca and developer.uwo.ca do not resolve), publishes no OpenAPI for anything, and serves no llms.txt or security.txt. What it genuinely operates is identity. Western Technology Services runs a Shibboleth Identity Provider, entityID https://shibidp.uwo.ca/idp/shibboleth, registered in the Canadian Access Federation since 2012 under CANARIE and exported to eduGAIN, declaring the REFEDS Research and Scholarship entity category and Sirtfi assurance — machine-readable SAML 2.0 metadata that is the single most consequential surface Western publishes. Alongside it runs an Apereo CAS server at ssocas.uwo.ca with a live CAS 3.0 validation endpoint and a second SAML descriptor
  whose entityID is still the stock Apereo placeholder. Both are end-user login federations, not developer authorization surfaces; OIDC is advertised by WTS but its discovery document returns 403. Western''s two readable data surfaces are tenancies, not engineering: Scholarship@Western moved in 2025 to Scholaris, the national shared DSpace 8.4 service run by Scholars Portal (OCUL), exposing a HAL REST API and a conformant OAI-PMH 2.0 provider across thirteen metadata formats at uwo.scholaris.ca; and Western''s research data lives in a 1,504-dataset collection on Borealis, the Canadian Dataverse Repository, minting DataCite DOIs on Scholars Portal''s 10.5683 prefix. Library discovery is an Ex Libris Primo VE view on OCUL''s shared platform. All four are recorded here as tenant relationships and deliberately not credited as Western engineering. There is no official course, timetable or open-data API: the academic calendar at westerncalendar.uwo.ca blocks every AI and search crawler in robots.txt,
  the undergraduate timetable is scrape-only, and the only APIs over that data are unofficial student projects on GitHub that Western does not endorse.'
finops:
- has_sources: true
  method: generated
  name: Western University Finops
  primary_unit: ''
  service_category: Education
  slug: western-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/western.png
jsonld:
- class_count: 7
  name: Western Context
  property_count: 9
  slug: western-context
layout: provider
modified: '2026-08-30'
name: Western University
nav: Providers
network: true
overview: 'Western University is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Research, and Canada.


  The Western University catalog on APIs.io includes 1 JSON-LD context.


  Western University''s developer surface includes documentation, support, engineering blog, authentication, code examples, and 18 more developer resources.'
plans:
- name: Western University Plans Pricing
  plan_count: 2
  slug: western-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Western University Rate Limits
  slug: western-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.77
      facet: regulatory
      mean: 18.4
      score: 23.5
      weight: 0.15
    base: 22.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 23.9
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/western/western-2026-06-20T201359.png
security:
- kind: authentication
  name: Western University Authentication
  slug: western-authentication
  summary_line: saml2/cas/oauth2/oidc · 4 schemes
- kind: domain-security
  name: Western University Domain Security
  slug: western-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: western
tags:
- University
- Higher Education
- Education
- Research
- Canada
- Ontario
- U15
- Identity Federation
- Research Repository
- Research Data
- Open Access
- OAI-PMH
- Library
website: https://www.uwo.ca/
---
