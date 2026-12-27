---
access_model:
  confidence: high
  label: Free · Open repository and harvesting endpoints · no signup
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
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
api_count: 5
apis:
- description: DSpace 7.6.1 HAL/JSON REST API for the University of Adelaide institutional repository "Adelaide Research & Scholarship", exposing communities, collections, items, bundles, bitstreams, discovery searc
  name: Adelaide Research & Scholarship REST API
  slug: dspace-rest
- description: 'OAI-PMH 2.0 metadata harvesting endpoint for the "Adelaide Research & Scholarship" repository, on the same institution-operated host. Confirmed live 2026-08-30: Identify returns repositoryName "Adelai'
  name: Adelaide Research & Scholarship OAI-PMH
  slug: dspace-oai-pmh
- description: 'The institution''s own Shibboleth SAML 2.0 Identity Provider, serving machine-readable EntityDescriptor metadata from its own host. Confirmed live 2026-08-30: entityID urn:mace:federation.org.au:testfe'
  name: Adelaide University Shibboleth Identity Provider (SAML 2.0)
  slug: saml-idp
- description: The University's research-data repository runs on Figshare at the institution-specific host adelaide.figshare.com. The DATA, the DOIs and the curation are Adelaide's; the CONTRACT, the object model an
  name: Adelaide Figshare Research Data Repository — Adelaide tenancy
  slug: figshare-tenancy
- description: The University's LMS runs on Instructure Canvas at myuni.adelaide.edu.au. The tenancy, roster and course content are Adelaide's; the API contract is Instructure's. It is recorded because it carries th
  name: MyUni Learning Management System (Instructure Canvas) — Adelaide tenancy
  slug: myuni-canvas
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://adelaide.edu.au/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/universityofadelaide
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/school/uniofadelaide/
- group: other
  title: ''
  type: ResearchRepository
  url: https://digital.library.adelaide.edu.au/
- group: other
  title: ''
  type: ResearchRepository
  url: https://adelaide.figshare.com/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://adelaide.edu.au/library/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://adelaide.edu.au/study/
- group: other
  title: ''
  type: IdentityFederation
  url: https://au-idp.adelaide.edu.au/idp/shibboleth
- group: other
  title: ''
  type: IdentityFederation
  url: https://md.aaf.edu.au/aaf-metadata.xml
- group: other
  title: ''
  type: ResearchComputing
  url: https://adelaide.edu.au/about/support/technology/
- group: other
  title: ''
  type: AIPolicy
  url: https://adelaide.edu.au/about/policies/academic-integrity-policy/
- group: other
  title: ''
  type: AIPolicy
  url: https://adelaide.edu.au/about/policies/cyber-security-policy/
- group: build
  title: ''
  type: AITooling
  url: https://app.chatmate.adelaide.edu.au/
- group: auth
  title: ''
  type: Authentication
  url: https://login.adelaide.edu.au/cas/login
- group: auth
  href: https://artifacts.apis.io/university-of-adelaide/authentication/university-of-adelaide-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-adelaide-authentication.yml
- group: design
  href: https://artifacts.apis.io/university-of-adelaide/conformance/university-of-adelaide-education-standards.yml
  title: ''
  type: Conformance
  url: conformance/university-of-adelaide-education-standards.yml
- group: design
  href: https://artifacts.apis.io/university-of-adelaide/vocabulary/university-of-adelaide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-adelaide-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/university-of-adelaide/examples/university-of-adelaide-examples.yml
  title: ''
  type: Examples
  url: examples/university-of-adelaide-examples.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adelaide.edu.au/about/policies/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adelaide.edu.au/about/disclaimer/
- group: company
  title: ''
  type: Blog
  url: https://adelaide.edu.au/about/news/
- group: auth
  href: https://artifacts.apis.io/university-of-adelaide/security/university-of-adelaide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-adelaide-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-adelaide/plans/university-of-adelaide-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-adelaide-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-adelaide/rate-limits/university-of-adelaide-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-adelaide-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-adelaide/finops/university-of-adelaide-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-adelaide-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-adelaide/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-adelaide/terms/university-of-adelaide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-adelaide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-adelaide/privacy/university-of-adelaide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-adelaide-privacy-policy.yml
created: '2026-06-03'
description: 'The University of Adelaide is a public research university in Adelaide, South Australia, founded in 1874 and a member of the Group of Eight. Since January 2026 it has been superseded by Adelaide University, the merged institution formed with the University of South Australia: ROR records the University of Adelaide (https://ror.org/00892tw58) as inactive with successor Adelaide University (https://ror.org/028g18b61), adelaide.edu.au now serves the merged institution, and its DataCite and Australian Access Federation records both read "Adelaide University". It operates no public developer program. A full crawl of the 10,326-URL adelaide.edu.au sitemap on 2026-08-30 returned no developer portal, no API reference, no open-data portal, and no OpenAPI under any path. Its genuinely institution-operated machine-readable surfaces are three: the DSpace 7.6.1 "Adelaide Research & Scholarship" repository at digital.library.adelaide.edu.au, which serves a keyless HAL/JSON REST API and a
  live OAI-PMH 2.0 endpoint under the institution''s own Handle prefix 2440; and the institution''s Shibboleth SAML 2.0 Identity Provider at au-idp.adelaide.edu.au, registered in the Australian Access Federation and scoped to adelaide.edu.au. Everything else that looks like an Adelaide API is a vendor contract running under an Adelaide name: adelaide.figshare.com is a Figshare tenancy, myuni.adelaide.edu.au is an Instructure Canvas tenancy exposing LTI 1.3 and OIDC discovery, and access.adelaide.edu.au is a PeopleSoft student system behind Okta SSO. This profile is deliberately thin because the footprint is thin.'
examples:
- key_count: 6
  name: University of Adelaide Dspace Rest Root Response
  slug: university-of-adelaide-dspace-rest-root-response
finops:
- has_sources: true
  method: generated
  name: University of Adelaide Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-adelaide-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-adelaide.png
layout: provider
modified: '2026-08-30'
name: University of Adelaide
nav: Providers
network: true
overview: 'University of Adelaide is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Australia, and Group of Eight.


  University of Adelaide''s developer surface includes authentication, code examples, engineering blog, and 25 more developer resources.'
plans:
- name: University of Adelaide Plans Pricing
  plan_count: 2
  slug: university-of-adelaide-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: University of Adelaide Rate Limits
  slug: university-of-adelaide-rate-limits
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 18.4
      score: 18.7
      weight: 0.15
    base: 22.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.57
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 3.8
    contract_quality: 12.3
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 22.6
  provenance:
    conformance: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/university-of-adelaide/university-of-adelaide-2026-06-20T200125.png
security:
- kind: authentication
  name: University of Adelaide Authentication
  slug: university-of-adelaide-authentication
  summary_line: saml2/cas/oidc · 4 schemes
- kind: domain-security
  name: University of Adelaide Domain Security
  slug: university-of-adelaide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-adelaide
tags:
- University
- Higher Education
- Education
- Australia
- Group of Eight
- Research Repository
- Research Data
- Library
- OAI-PMH
- DSpace
- Identity Federation
- Shibboleth
- Metadata
- Course Catalog
website: https://adelaide.edu.au/
---
