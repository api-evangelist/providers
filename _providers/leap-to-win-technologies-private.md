---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Undocumented, authentication-required API gateway serving the Propico web application. Observed on 2026-07-19: an unauthenticated GET /health returns 200 and reports a gateway fronting four internal s'
  name: Propico Platform API
  provenance: unpublished
  slug: propico-platform
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://propico.in/
- group: company
  title: ''
  type: About
  url: https://propico.in/about
- group: operate
  title: ''
  type: Support
  url: https://propico.in/contact-us
- group: company
  title: ''
  type: Blog
  url: https://propico.in/blog
- group: start
  title: ''
  type: SignUp
  url: https://propico.in/list-property
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propico.in/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propico.in/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://propico.in/refund-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/propico_in
- group: agent
  href: https://artifacts.apis.io/leap-to-win-technologies-private/llms/leap-to-win-technologies-private-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leap-to-win-technologies-private-llms.txt
- group: auth
  href: https://artifacts.apis.io/leap-to-win-technologies-private/security/leap-to-win-technologies-private-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leap-to-win-technologies-private-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/leap-to-win-technologies-private/terms/leap-to-win-technologies-private-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leap-to-win-technologies-private-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leap-to-win-technologies-private/privacy/leap-to-win-technologies-private-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leap-to-win-technologies-private-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leap-to-win-technologies-private/eligibility/leap-to-win-technologies-private-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leap-to-win-technologies-private-eligibility.yml
created: '2026-07-17'
description: Leap To Win Technologies Private Limited is a Bengaluru, India company incorporated on 26 June 2024 (CIN U62090KA2024PTC190203) that operates Propico (propico.in), a rental guarantee and property management service. For property owners Propico underwrites a fixed guaranteed monthly rent with zero-vacancy risk, handling tenant screening and placement, rent collection, inspections, maintenance coordination and legal compliance; for tenants it sells rental protection plans covering unfair security-deposit deductions and surprise move-out costs. The company markets two packages - a Premium Guaranteed plan and a Standard property-management plan - and serves Bangalore, Hyderabad, Mumbai, Delhi NCR and Pune. Propico runs a marketing and customer web app backed by an authenticated multi-service API gateway at api.propico.in, but publishes no public developer portal, API documentation, SDKs or OpenAPI definition. It does publish a well-formed llms.txt, making it agent-discoverable as
  a content surface even though it exposes no programmable interface.
image: https://propico.in/lovable-uploads/202e7a7e-e459-4302-b6e8-be33ce8b7430.png
layout: provider
modified: '2026-07-20'
name: Leap To Win Technologies Private
nav: Providers
network: true
overview: 'Leap To Win Technologies Private publishes no API. The 1 entry listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Company, Real Estate, PropTech, Property Management, and Rentals.


  Leap To Win Technologies Private''s developer surface includes support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 16.6
      score: 1.0
      weight: 0.15
    base: 9.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leap-to-win-technologies-private/leap-to-win-technologies-private-2026-07-25T224746.png
security:
- kind: domain-security
  name: Leap To Win Technologies Private Domain Security
  slug: leap-to-win-technologies-private-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leap-to-win-technologies-private
tags:
- Company
- Real Estate
- PropTech
- Property Management
- Rentals
- Insurance
- India
- Consumer
website: https://propico.in/
---
