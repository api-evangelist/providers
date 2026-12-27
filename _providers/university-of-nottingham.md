---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Keyless, read-only HAL+JSON REST API of the university's self-hosted DSpace 8.2 / DSpace-CRIS (cris-2024.02.04) institutional repository, served from the university's own domain at repository.nottingh
  name: Repository@Nottingham DSpace REST API
  slug: repository-rest
- description: OAI-PMH 2.0 metadata-harvesting provider of the institution-hosted DSpace repository. Verified live 2026-08-30 — verb=Identify returns 200 text/xml with repositoryName "University of Nottingham Reposi
  name: Repository@Nottingham OAI-PMH (DSpace, institution-hosted)
  slug: repository-dspace-oai
- description: Institution-operated Shibboleth SAML 2.0 identity provider, registered and published as machine-readable metadata in the UK Access Management Federation aggregate. EntityID https://idp.nottingham.ac.u
  name: University of Nottingham Shibboleth Identity Provider (UK Access Management Federation)
  slug: identity-federation
- description: OAI-PMH 2.0 interface for the Worktribe-hosted Repository@Nottingham research-outputs showcase. Confirmed live 2026-08-30 — verb=Identify returns 200 with repositoryName "Repository@Nottingham", admin
  name: Repository@Nottingham OAI-PMH (Worktribe tenant)
  slug: repository-oai
- description: Library discovery and resource management on Ex Libris Alma and Primo VE, operated as a Nottingham tenant across all three campuses. Registered in the UK Access Management Federation as SAML service p
  name: NUsearch library discovery (Ex Libris Alma / Primo VE tenant)
  slug: library-discovery
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://www.nottingham.ac.uk/
- group: docs
  title: ''
  type: APIReference
  url: https://repository.nottingham.ac.uk/server/api
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.nottingham.ac.uk/library/research/open-access/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://nusearch.nottingham.ac.uk/
- group: other
  title: ''
  type: IdentityFederation
  url: https://www.ukfederation.org.uk/
- group: other
  title: ''
  type: OpenData
  url: https://citydataconnector.nottingham.ac.uk/
- group: other
  title: ''
  type: ResearchComputing
  url: https://digitalresearch.nottingham.ac.uk/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.nottingham.ac.uk/studyingeffectively/ai/ai.aspx
- group: docs
  title: ''
  type: Documentation
  url: https://www.nottingham.ac.uk/research/open-research/open-research.aspx
- group: build
  title: ''
  type: GitHub
  url: https://github.com/UniversityOfNottingham
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Health-Informatics-UoN
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nottingham-CTU
- group: operate
  title: ''
  type: Support
  url: https://www.nottingham.ac.uk/dts/help/it-support.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nottingham.ac.uk/utilities/terms.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nottingham.ac.uk/utilities/privacy/privacy.aspx
- group: company
  title: ''
  type: BlogRSS
  url: https://digitalresearch.nottingham.ac.uk/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-nottingham/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/UniofNottingham
- group: design
  href: https://artifacts.apis.io/university-of-nottingham/conformance/university-of-nottingham-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-nottingham-conformance.yml
- group: auth
  href: https://artifacts.apis.io/university-of-nottingham/security/university-of-nottingham-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-nottingham-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-nottingham/plans/university-of-nottingham-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-nottingham-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-nottingham/rate-limits/university-of-nottingham-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-nottingham-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-nottingham/finops/university-of-nottingham-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-nottingham-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-nottingham/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-nottingham/terms/university-of-nottingham-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-nottingham-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-nottingham/privacy/university-of-nottingham-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-nottingham-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/university-of-nottingham/eligibility/university-of-nottingham-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/university-of-nottingham-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-nottingham/data-license/university-of-nottingham-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-nottingham-data-license.yml
created: '2026-06-03'
description: 'The University of Nottingham is a public research university in Nottingham, United Kingdom — a founding Russell Group member with campuses in the UK, Malaysia (UNM) and Ningbo, China (UNNC). It runs no public developer portal and publishes no OpenAPI, and this profile does not pretend otherwise. What it does operate, on its own nottingham.ac.uk hosts, is three genuinely institution-run machine surfaces: a self-hosted DSpace 8.2 / DSpace-CRIS repository at repository.nottingham.ac.uk exposing a keyless read-only HAL+JSON REST API and an OAI-PMH 2.0 provider (oai_dc, qdc, mets, rdf, dim, etdms, uketd_dc and RIOXX v3.0, plus an OpenAIRE CERIF 1.1 base URL), and a Shibboleth SAML 2.0 identity provider registered in the UK Access Management Federation for all three campuses. Its ORCID member integration and its DataCite prefix 10.17639 (1,609 DOIs resolving to its own repository) are verifiable from public endpoints. Alongside these it is a tenant on two vendor platforms — a Worktribe-hosted
  Repository@Nottingham OAI-PMH interface and Ex Libris Alma/Primo VE library discovery (NUsearch) — whose contracts belong to those vendors, not to Nottingham. Student records, timetabling, module enrolment and the VLE are behind SSO and are not publicly documented APIs. Notably, the repository''s human Angular UI is behind an AWS WAF human-verification challenge while its machine API is entirely open.'
finops:
- has_sources: true
  method: generated
  name: University of Nottingham Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-nottingham-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-nottingham.png
jsonld:
- class_count: 8
  name: University Of Nottingham Context
  property_count: 5
  slug: university-of-nottingham-context
layout: provider
modified: '2026-08-30'
name: University of Nottingham
nav: Providers
network: true
overview: 'University of Nottingham is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, Russell Group, and United Kingdom.


  The University of Nottingham catalog on APIs.io includes 1 JSON-LD context.


  University of Nottingham''s developer surface includes API reference, documentation, GitHub presence, support, and 24 more developer resources.'
plans:
- name: University of Nottingham Plans Pricing
  plan_count: 2
  slug: university-of-nottingham-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: University of Nottingham Rate Limits
  slug: university-of-nottingham-rate-limits
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 18.4
      score: 21.7
      weight: 0.15
    base: 24.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.34
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 16.8
    developer_ergonomics: 20.9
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
  previous_composite: 25.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/university-of-nottingham/university-of-nottingham-2026-06-20T200211.png
security:
- kind: domain-security
  name: University of Nottingham Domain Security
  slug: university-of-nottingham-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-nottingham
tags:
- Education
- Higher Education
- University
- Russell Group
- United Kingdom
- Research
- Research Repository
- Open Access
- OAI-PMH
- Identity Federation
- Library
- Research Computing
website: https://www.nottingham.ac.uk/
---
