---
access_model:
  confidence: medium
  gated: none
  gated_conflict: 'x-api-posture: private but 6 published API entries'
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LSE operates its own SAML2 Shibboleth identity provider for staff, students and library resource access, registered in the UK Access Management Federation under entityID https://lse.ac.uk/idp with the
  name: LSE Shibboleth Identity Provider (UK Access Management Federation)
  slug: identity-federation
- description: LSE Research Online is LSE's institutional repository — LSE's research outputs, LSE's metadata, LSE's registered OAI-PMH base URL and admin contact (lseresearchonline@lse.ac.uk). It is not LSE's engin
  name: LSE Research Online (EPrints, OAI-PMH)
  slug: research-online-oai
- description: LSE library discovery runs on Ex Libris Primo VE at librarysearch.lse.ac.uk, which CNAMEs to lse.primo.exlibrisgroup.com and then eu00.primo.exlibrisgroup.com, under LSE's institutional view identifie
  name: LSE Library Search (Ex Libris Primo VE / Alma)
  slug: library-search
- description: The LSE Digital Library publishes digitised and born-digital material from LSE Library collections. The host CNAMEs to lse.custom.url.quartexcollections.com, an LSE tenancy on Adam Matthew Digital's Q
  name: LSE Digital Library (Quartex — IIIF / OAI-PMH)
  slug: digital-library
- description: The LSE Library archive catalogue at archives.lse.ac.uk runs on Epexio, a hosted archival discovery platform, served from AWS behind a certificate issued to LSE's own hostname. The page markup carries
  name: LSE Archives Catalogue (Epexio)
  provenance: unpublished
  slug: archives-catalogue
- description: LSE is a registered DataCite provider — member identifier lcqr, "London School of Economics", memberType consortium_organization, region EMEA, registered 2020-09-01, linked to ROR https://ror.org/0090
  name: LSE DOI Registration (DataCite)
  slug: datacite-doi
- baseURL: https://gate.library.lse.ac.uk/idp/shibboleth
  baseurl_source: declared
  conformant_ops: 0
  description: IMS Global Learning Tools Interoperability 1.3 / LTI Advantage platform endpoints.
  name: London School of Economics and Political Science LTI API
  slug: lse-lti-api
artifact_total: 16
common:
- group: company
  title: ''
  type: Website
  url: https://www.lse.ac.uk/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lse.ac.uk/lse-information/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lse.ac.uk/lse-information/privacy-policy
- group: other
  title: ''
  type: IdentityFederation
  url: https://gate.library.lse.ac.uk/idp/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://researchonline.lse.ac.uk/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://librarysearch.lse.ac.uk/discovery/search?vid=44LSE_INST
- group: other
  title: ''
  type: AIPolicy
  url: https://info.lse.ac.uk/staff/divisions/Eden-Centre/Artificial-Intelligence-Education-and-Assessment/School-position-on-generative-AI
- group: auth
  href: https://artifacts.apis.io/lse/authentication/lse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lse-authentication.yml
- group: design
  href: https://artifacts.apis.io/lse/conformance/lse-domain-standards.yml
  title: ''
  type: Conformance
  url: conformance/lse-domain-standards.yml
- group: design
  href: https://artifacts.apis.io/lse/vocabulary/lse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lse-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lse/lifecycle/lse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lse-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lse/errors/lse-errors.yml
  title: ''
  type: Errors
  url: errors/lse-errors.yml
- group: auth
  href: https://artifacts.apis.io/lse/security/lse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lse-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/the-london-school-of-economics-and-political-science/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/LSEnews
- group: commercial
  href: https://artifacts.apis.io/lse/plans/lse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lse/rate-limits/lse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lse/finops/lse-finops.yml
  title: ''
  type: FinOps
  url: finops/lse-finops.yml
- group: other
  href: https://artifacts.apis.io/lse/review.yml
  title: ''
  type: Review
  url: review.yml
- group: company
  title: ''
  type: Blog
  url: https://blogs.lse.ac.uk/
- group: company
  title: ''
  type: BlogRSS
  url: https://blogs.lse.ac.uk/feed/
- group: design
  href: https://artifacts.apis.io/lse/json-ld/lse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lse-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/lse/terms/lse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lse/privacy/lse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lse/eligibility/lse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lse/data-license/lse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lse-data-license.yml
created: '2026-06-03'
description: 'The London School of Economics and Political Science (LSE) is a public research university in London, United Kingdom, a member of the Russell Group and the University of London, ranked in the QS World University Rankings top 40 and specialised in the social sciences. LSE operates no public developer portal, no open data portal, no course-catalog or timetable API, and no official GitHub organisation — github.com/lse is an unrelated systems-programming lab. Re-profiled on 2026-08-19 against the operator axis, its genuinely institution-operated machine-readable footprint is two things: a SAML2 Shibboleth identity provider registered in the UK Access Management Federation under entityID https://lse.ac.uk/idp, and an IMS LTI 1.3 platform on its own Moodle VLE serving a live JWKS, OAuth 2.0 token endpoint and OIDC authorization endpoint. Everything else that appears to be an LSE API is a vendor contract running under an LSE tenancy — EPrints Services hosts the research repository,
  Ex Libris Primo VE the library discovery layer, Quartex the digital library, Epexio the archive catalogue, and DataCite the DOI registration. Those tenancies are real institutional facts and are recorded as such; the contracts behind them belong to the vendors, not to LSE.'
examples:
- key_count: 1
  name: London School of Economics and Political Science Lti Jwks Response
  slug: lse-lti-jwks-response
finops:
- has_sources: true
  method: generated
  name: London School of Economics and Political Science Finops
  primary_unit: ''
  service_category: Education
  slug: lse-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lse.png
json_schemas:
- name: LSE Moodle LTI 1.3 Platform JSON Web Key Set
  property_count: 1
  slug: lse-lti-jwks
jsonld:
- class_count: 13
  name: Lse Context
  property_count: 10
  slug: lse-context
layout: provider
modified: '2026-08-19'
name: London School of Economics and Political Science
nav: Providers
network: true
overview: 'London School of Economics and Political Science publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: LTI API. Tagged areas include University, Higher Education, Education, United Kingdom, and Russell Group.


  The London School of Economics and Political Science catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  London School of Economics and Political Science''s developer surface includes authentication, engineering blog, and 24 more developer resources.'
plans:
- name: London School of Economics and Political Science Plans Pricing
  plan_count: 2
  slug: lse-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: London School of Economics and Political Science Rate Limits
  slug: lse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: London School of Economics and Political Science API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: lse-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 18.4
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 63.0
    catalog_earned_first_party: 5.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 28.8
    contract_quality: 28.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 28.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lse/lse-2026-06-20T184742.png
security:
- kind: authentication
  name: London School of Economics and Political Science Authentication
  slug: lse-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: London School of Economics and Political Science Domain Security
  slug: lse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lse
tags:
- University
- Higher Education
- Education
- United Kingdom
- Russell Group
- Social Sciences
- Identity Federation
- LMS
- Research Repository
- Library
- Open Research
- OAI-PMH
- SAML
- LTI
- IIIF
website: https://www.lse.ac.uk/
---
