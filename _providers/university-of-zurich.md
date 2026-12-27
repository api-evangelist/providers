---
access_model:
  confidence: high
  label: Free · No signup required for public metadata endpoints
  onboarding: self-serve
  pricing: free
  public: true
  source:
  - plans
  - conformance
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Zurich Open Repository and Archive (ZORA) is UZH's institutional repository for the peer-reviewed research output of the university. Its OAI-PMH 2.0 interface serves metadata for harvesting with n
  name: ZORA Repository OAI-PMH
  slug: zora-oai
- description: ZORA runs DSpace 8.0 and exposes the standard DSpace REST API (application/hal+json) for programmatic discovery of communities, collections and items representing UZH research output. Community and co
  name: ZORA DSpace REST API
  slug: zora-rest
- description: KlickerUZH is the university's open-source audience-response and interactive-learning platform, developed and hosted by the UZH Department of Banking and Finance. Its backend is a single Apollo GraphQ
  name: KlickerUZH GraphQL API
  slug: klicker-graphql
- description: UZH's SAML 2.0 identity provider is delivered by SWITCH edu-ID as a hosted, UZH-scoped IdP and registered in the SWITCHaai federation with mdui:DisplayName "University of Zurich". The federation metad
  name: University of Zurich Identity Provider (SWITCH edu-ID, tenant)
  slug: eduid-idp
artifact_total: 9
common:
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/uzh-bf/klicker-uzh/blob/v3/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.uzh.ch/en.html
- group: company
  title: ''
  type: About
  url: https://www.uzh.ch/en/about.html
- group: company
  title: ''
  type: Blog
  url: https://www.news.uzh.ch/en.html
- group: operate
  title: ''
  type: Support
  url: https://www.zi.uzh.ch/en/support.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uzh.ch/en/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uzh.ch/en/impressum.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uzh
- group: build
  title: ''
  type: GitHub
  url: https://github.com/uzh
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/uzh
- group: company
  title: ''
  type: Twitter
  url: https://x.com/UZH_en
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.zora.uzh.ch/
- group: other
  title: ''
  type: IdentityFederation
  url: https://metadata.aai.switch.ch/metadata.switchaai.xml
- group: learn
  title: ''
  type: CourseCatalog
  url: https://courses.uzh.ch/
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.zi.uzh.ch/en/teaching-and-research/science-it/computing/sciencecluster.html
- group: other
  title: ''
  type: AIPolicy
  url: https://www.uzh.ch/en/explore/basics/ai/recommendations.html
- group: auth
  title: ''
  type: Authentication
  url: https://www.zi.uzh.ch/en/support/identity-access/eduid-faq.html
- group: design
  href: https://artifacts.apis.io/university-of-zurich/conformance/university-of-zurich-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-zurich-conformance.yml
- group: auth
  href: https://artifacts.apis.io/university-of-zurich/security/university-of-zurich-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-zurich-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-zurich/plans/university-of-zurich-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-zurich-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-zurich/rate-limits/university-of-zurich-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-zurich-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-zurich/finops/university-of-zurich-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-zurich-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-zurich/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/university-of-zurich/privacy/university-of-zurich-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-zurich-privacy-policy.yml
created: '2026-06-03'
description: 'The University of Zurich (UZH) is Switzerland''s largest university, founded in 1833, with roughly 28,000 students across seven faculties. UZH operates no central developer portal, publishes no OpenAPI description of its own, and offers no API key or self-service onboarding of any kind. Its real programmable footprint is four institution-run endpoints that speak someone else''s contract: the ZORA repository''s OAI-PMH 2.0 interface and DSpace 8 REST API at www.zora.uzh.ch, the KlickerUZH audience-response GraphQL API at api.klicker.uzh.ch built and run by the Department of Banking and Finance, and a self-hosted GitLab at gitlab.uzh.ch whose v4 REST API answers unauthenticated reads of public projects. Federated identity is a tenancy, not an operation: the UZH SAML entity aai-idp.uzh.ch is UZH''s namespace but its SSO endpoints run on SWITCH''s hosted edu-ID platform at uzh.login.eduid.ch. The course catalogue, the OLAT learning platform and swisscovery library discovery are
  web and SSO surfaces with no documented public API.'
finops:
- has_sources: true
  method: generated
  name: University of Zurich Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-zurich-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-zurich.png
layout: provider
modified: '2026-08-30'
name: University of Zurich
nav: Providers
network: true
overview: 'University of Zurich is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, Public Research University, and Switzerland.


  University of Zurich''s developer surface includes engineering blog, support, GitHub presence, authentication, and 20 more developer resources.'
plans:
- name: University of Zurich Plans Pricing
  plan_count: 2
  slug: university-of-zurich-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: University of Zurich Rate Limits
  slug: university-of-zurich-rate-limits
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    base: 23.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.76
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.3
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 5.2
    developer_ergonomics: 27.9
    discoverability: 89.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 21.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/university-of-zurich/university-of-zurich-2026-06-20T200336.png
security:
- kind: domain-security
  name: University of Zurich Domain Security
  slug: university-of-zurich-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: University of Zurich Vulnerability Disclosure
  slug: university-of-zurich-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: university-of-zurich
tags:
- Education
- Higher Education
- University
- Public Research University
- Switzerland
- Europe
- League of European Research Universities
- Open Access
- Research Repository
- OAI-PMH
- Identity Federation
- GraphQL
- Research Computing
website: https://www.uzh.ch/en.html
---
