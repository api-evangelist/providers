---
access_model:
  confidence: high
  label: Free · Institutional affiliation required for everything but OAI-PMH
  onboarding: unknown
  pricing: free
  public: false
  source:
  - authentication
  - conformance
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
api_count: 5
apis:
- description: Public OAI-PMH 2.0 endpoint for CityUHK Scholars, the university's research information system and institutional repository. The Identify verb returns repositoryName "CityUHK Scholars" with records fr
  name: CityUHK Scholars OAI-PMH
  slug: scholars-oai
- description: CityUHK's deployment of the Elsevier Pure REST web service, reachable at https://scholars.cityu.edu.hk/ws/api and gated by an api-key header. The deployment is CityUHK's; the contract is Elsevier's Pu
  name: CityUHK Scholars Pure Web Service (tenant deployment)
  slug: scholars-pure-ws
- description: CityUHK's own SAML 2.0 Identity Provider, running Shibboleth on the university's own host and publishing live IdP metadata with both an IDPSSODescriptor and an AttributeAuthorityDescriptor. Registered
  name: CityUHK Shibboleth Identity Provider
  slug: shibboleth-idp
- description: CityUHK's OpenID Connect and OAuth 2.0 authorization server on the university's own hostname auth.cityu.edu.hk, which CNAMEs to cityu.customdomains.okta.com. Serves an OpenID Connect Discovery 1.0 doc
  name: CityUHK Single Sign-On (OpenID Connect / OAuth 2.0)
  slug: auth-oidc
- description: CityUHK's Canvas tenant. canvas.cityu.edu.hk CNAMEs to cityuhk-vanity.instructure.com and redirects unauthenticated traffic to the university's Okta SSO with a SAMLRequest. The Canvas REST API and LTI
  name: CityUHK Canvas Learning Management System (tenant deployment)
  slug: canvas
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://www.cityu.edu.hk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cityu
- group: company
  title: ''
  type: LinkedIn
  url: https://hk.linkedin.com/school/cityu/
- group: other
  title: ''
  type: ResearchRepository
  url: https://scholars.cityu.edu.hk/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp2.cityu.edu.hk/idp/shibboleth
- group: other
  title: ''
  type: AIPolicy
  url: https://www.cityu.edu.hk/GenAI/guidelines.htm
- group: build
  title: ''
  type: AITooling
  url: https://www.cityu.edu.hk/GenAI/gpt-services.htm
- group: docs
  title: CityUHK IT Services — API Gateway and API Management
  type: Documentation
  url: https://www.cityu.edu.hk/its/services-facilities/api-gateway-and-api-management
- group: auth
  href: https://artifacts.apis.io/cityu/authentication/cityu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cityu-authentication.yml
- group: design
  href: https://artifacts.apis.io/cityu/conformance/cityu-education-standards-conformance.yml
  title: ''
  type: x-conformance
  url: conformance/cityu-education-standards-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cityu/security/cityu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cityu-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cityu/plans/cityu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cityu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cityu/rate-limits/cityu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cityu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cityu/finops/cityu-finops.yml
  title: ''
  type: FinOps
  url: finops/cityu-finops.yml
- group: other
  href: https://artifacts.apis.io/cityu/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'City University of Hong Kong (CityUHK) is a publicly funded (UGC) research university in Kowloon, Hong Kong SAR. IT Services runs a real API programme — a gateway and API management practice on MuleSoft Anypoint connecting campus systems — but none of it is published or callable outside the university, and there is no public developer portal. The publicly reachable machine-readable footprint is small and, with one exception, TENANTED rather than built: CityUHK Scholars is an Elsevier Pure deployment (scholars.cityu.edu.hk CNAMEs to cityu.elsevierpure.com) with an open OAI-PMH endpoint and a gated REST service on Elsevier''s contract; Canvas is an Instructure tenant; single sign-on is an Okta tenant at auth.cityu.edu.hk. The exception is the one contract CityUHK operates itself: its Shibboleth Identity Provider at idp2.cityu.edu.hk, registered in eduGAIN via the Hong Kong Access Federation. The official GitHub organisation publishes zero public repositories.'
finops:
- has_sources: true
  method: generated
  name: City University of Hong Kong Finops
  primary_unit: ''
  service_category: Education
  slug: cityu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cityu.png
layout: provider
modified: '2026-08-30'
name: City University of Hong Kong
nav: Providers
network: true
overview: 'City University of Hong Kong is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, Hong Kong, and China.


  City University of Hong Kong''s developer surface includes documentation, authentication, and 13 more developer resources.'
plans:
- name: City University of Hong Kong Plans Pricing
  plan_count: 2
  slug: cityu-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: City University of Hong Kong Rate Limits
  slug: cityu-rate-limits
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 18.4
      score: 6.7
      weight: 0.15
    base: 14.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 5.2
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 13.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cityu/cityu-2026-06-20T174434.png
security:
- kind: authentication
  name: City University of Hong Kong Authentication
  slug: cityu-authentication
  summary_line: saml/oidc/oauth2/anonymous · 4 schemes
- kind: domain-security
  name: City University of Hong Kong Domain Security
  slug: cityu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cityu
tags:
- Education
- Higher Education
- University
- Hong Kong
- China
- Research
- Institutional Repository
- OAI-PMH
- Identity Federation
- Research Data
- LMS
website: https://www.cityu.edu.hk/
---
