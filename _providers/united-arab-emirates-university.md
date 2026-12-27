---
access_model:
  confidence: high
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
  - scopes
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The university's own single sign-on service, running on UAEU's registrable domain under a certificate issued to *.uaeu.ac.ae. It is the login point for UAEU applications — Banner Self-Service at ssb.u
  name: UAEU Enterprise Identity Service (OIDC / SAML 2.0 / SCIM 2.0)
  slug: uaeu-identity-service
- description: OAI-PMH 2.0 metadata harvesting endpoint for Scholarworks@UAEU, the university's open-access institutional repository. Verified live returning valid OAI-PMH XML with repositoryName "Scholarworks@UAEU"
  name: Scholarworks@UAEU OAI-PMH Repository Endpoint
  slug: scholarworks-oai-pmh
- description: UAEU's research information system and public research portal, at research.uaeu.ac.ae, which CNAMEs to uaeu.elsevierpure.com. The deployment serves a complete OpenAPI 3.0.1 document at /ws/api/openapi
  name: UAEU Research Portal (Elsevier Pure) — tenant deployment
  slug: pure-research-portal
- description: UAEU publishes open datasets as an organization account on the UAE federal open data portal operated by the Federal Competitiveness and Statistics Centre, built on CKAN. The operator is the UAE federa
  name: UAEU Open Data on the UAE Federal Open Data Portal (CKAN)
  slug: fcsc-open-data
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://www.uaeu.ac.ae/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uitsws
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/united-arab-emirates-university/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uaeu.ac.ae/en/website/terms_of_use.shtml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uaeu.ac.ae/en/website/privacy_policy.shtml
- group: company
  title: ''
  type: Blog
  url: https://www.uaeu.ac.ae/en/news/
- group: other
  title: ''
  type: IdentityFederation
  url: https://eisprod.uaeu.ac.ae/identity/metadata/saml2
- group: other
  title: ''
  type: ResearchRepository
  url: https://scholarworks.uaeu.ac.ae/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://uaeu.on.worldcat.org/discovery
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.uaeu.ac.ae/en/catalog/
- group: other
  title: ''
  type: OpenData
  url: https://www.uaeu.ac.ae/en/open-data/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.uaeu.ac.ae/en/about/pdfs/policies-2025/generative-ai-policy.pdf
- group: build
  title: ''
  type: Library
  url: https://www.uaeu.ac.ae/en/library/
- group: other
  title: ''
  type: Research
  url: https://research.uaeu.ac.ae/
- group: auth
  href: https://artifacts.apis.io/united-arab-emirates-university/authentication/united-arab-emirates-university-authentication.yml
  title: ''
  type: Authentication
  url: authentication/united-arab-emirates-university-authentication.yml
- group: auth
  href: https://artifacts.apis.io/united-arab-emirates-university/scopes/united-arab-emirates-university-scopes.yml
  title: ''
  type: Scopes
  url: scopes/united-arab-emirates-university-scopes.yml
- group: design
  href: https://artifacts.apis.io/united-arab-emirates-university/conformance/united-arab-emirates-university-domain-standards.yml
  title: ''
  type: Conformance
  url: conformance/united-arab-emirates-university-domain-standards.yml
- group: auth
  href: https://artifacts.apis.io/united-arab-emirates-university/security/united-arab-emirates-university-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/united-arab-emirates-university-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/united-arab-emirates-university/plans/united-arab-emirates-university-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/united-arab-emirates-university-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/united-arab-emirates-university/rate-limits/united-arab-emirates-university-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/united-arab-emirates-university-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/united-arab-emirates-university/finops/united-arab-emirates-university-finops.yml
  title: ''
  type: FinOps
  url: finops/united-arab-emirates-university-finops.yml
- group: other
  href: https://artifacts.apis.io/united-arab-emirates-university/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/united-arab-emirates-university/terms/united-arab-emirates-university-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/united-arab-emirates-university-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/united-arab-emirates-university/privacy/united-arab-emirates-university-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/united-arab-emirates-university-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/united-arab-emirates-university/eligibility/united-arab-emirates-university-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/united-arab-emirates-university-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/united-arab-emirates-university/data-license/united-arab-emirates-university-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/united-arab-emirates-university-data-license.yml
coverage:
  detail: 'UAEU operates no public API program — no developer portal, no API key self-service, no UAEU-authored OpenAPI, and no agent surface. What machine readability exists falls into two buckets, neither of which is an API product. First, three standards-mandated discovery documents on the university''s own identity service (eisprod.uaeu.ac.ae): OIDC discovery, SAML 2.0 IdP metadata and a SCIM 2.0 ServiceProviderConfig, all 200 unauthenticated. These are saved as artifacts and are the only institution-operated machine-readable surface found. Second, a stack of vendor tenancies — bepress Digital Commons, Elsevier Pure, Blackboard, OCLC WorldCat, Springshare LibGuides, Ellucian Banner, and an organization account on the UAE federal open data portal. The Pure deployment publishes a complete Elsevier OpenAPI without authentication; it was found, read and deliberately not saved, because the contract is Elsevier''s. Every agent and API well-known path on www.uaeu.ac.ae (llms.txt, ai.txt, apis.json,
    openapi.json, .well-known/agent.json, .well-known/mcp.json, .well-known/ai-plugin.json, .well-known/security.txt) returns HTTP 200 with the site''s ~112KB HTML 404 page — soft-404s, credited to nothing.'
  evidence:
  - status: 200
    url: https://eisprod.uaeu.ac.ae/oauth2/oidcdiscovery/.well-known/openid-configuration
  - status: 200
    url: https://eisprod.uaeu.ac.ae/identity/metadata/saml2
  - status: 200
    url: https://eisprod.uaeu.ac.ae/scim2/ServiceProviderConfig
  - status: 200
    url: https://scholarworks.uaeu.ac.ae/do/oai/?verb=Identify
  - status: 200
    url: https://research.uaeu.ac.ae/ws/api/openapi.json
  - status: 401
    url: https://research.uaeu.ac.ae/ws/api/524/persons
  - status: 403
    url: https://opendata.fcsc.gov.ae/api/3/action/package_search?q=uaeu
  - status: 200
    url: https://www.uaeu.ac.ae/llms.txt
  - status: 200
    url: https://www.uaeu.ac.ae/.well-known/agent.json
  - status: 200
    url: https://api.github.com/orgs/uitsws/repos
  reason: no-developer-program
  state: none
created: '2026-06-03'
description: 'United Arab Emirates University (UAEU) is the UAE''s national public research university, founded 1976 in Al Ain, Abu Dhabi. Its machine-readable footprint is small, and almost all of what appears under its name is a vendor''s contract running on a UAEU-branded host. Exactly one surface is institution-operated: the UAEU enterprise identity service at eisprod.uaeu.ac.ae, a WSO2 Identity Server deployment on the university''s own domain and certificate, which serves unauthenticated OpenID Connect discovery, SAML 2.0 IdP metadata and a SCIM 2.0 ServiceProviderConfig. Everything else is a tenancy. Scholarworks@UAEU (scholarworks.uaeu.ac.ae) answers OAI-PMH 2.0 but CNAMEs to dcuaeu.bepress.com and reports adminEmail dc-support@elsevier.com — bepress Digital Commons. research.uaeu.ac.ae CNAMEs to uaeu.elsevierpure.com and serves a complete 827-path Elsevier "Pure API" OpenAPI at /ws/api/openapi.json; that contract is Elsevier''s and is deliberately NOT saved in this repository. The
  LMS is a Blackboard tenant, library discovery is OCLC WorldCat, and UAEU''s open data is published as an organization account on the UAE federal portal rather than on its own infrastructure. UAEU does hold its own DataCite provider account (MIWJ) and Crossref membership (prefix 10.36771). There is no public developer portal, no self-service API program, no UAEU-authored OpenAPI, and no agent surface — every well-known path probed returns the site''s soft-404 page.'
finops:
- has_sources: true
  method: generated
  name: United Arab Emirates University Finops
  primary_unit: ''
  service_category: Education
  slug: united-arab-emirates-university-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/united-arab-emirates-university.png
jsonld:
- class_count: 13
  name: United Arab Emirates University Context
  property_count: 6
  slug: united-arab-emirates-university-context
layout: provider
modified: '2026-08-30'
name: United Arab Emirates University
nav: Providers
network: true
overview: 'United Arab Emirates University is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, United Arab Emirates, and Middle East.


  The United Arab Emirates University catalog on APIs.io includes 1 JSON-LD context.


  United Arab Emirates University''s developer surface includes engineering blog, authentication, and 24 more developer resources.'
plans:
- name: United Arab Emirates University Plans Pricing
  plan_count: 2
  slug: united-arab-emirates-university-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: United Arab Emirates University Rate Limits
  slug: united-arab-emirates-university-rate-limits
scopes:
- name: United Arab Emirates University Scopes
  scope_count: 10
  slug: united-arab-emirates-university-scopes
  summary_line: 10 scopes
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 18.4
      score: 29.1
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.02
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 16.8
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 27.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/united-arab-emirates-university/united-arab-emirates-university-2026-06-20T200041.png
security:
- kind: authentication
  name: United Arab Emirates University Authentication
  slug: united-arab-emirates-university-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: United Arab Emirates University Domain Security
  slug: united-arab-emirates-university-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: united-arab-emirates-university
tags:
- University
- Higher Education
- Education
- United Arab Emirates
- Middle East
- Public Research University
- Identity Federation
- Research Repository
- Open Data
- OAI-PMH
- SCIM
- SAML
website: https://www.uaeu.ac.ae/en/
---
