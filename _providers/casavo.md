---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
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
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Versioned REST API behind Realisti.co, the virtual-tour and property-imaging platform Casavo operates as Casavo Virtual Tools. Casavo's own help centre documented it as the integration path for estate
  name: Casavo Virtual Tools (Realisti.co) API
  slug: virtual-tools
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://casavo.com/
- group: start
  title: ''
  type: SignUp
  url: https://my.casavo.com/
- group: start
  title: ''
  type: Login
  url: https://editor.realisti.co/login/
- group: operate
  title: ''
  type: Support
  url: https://casavo.com/en/contact/
- group: company
  title: ''
  type: Blog
  url: https://blog.casavo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/casavo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://casavo.com/en/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://casavo.com/pdf/privacy-policy-en.pdf
- group: operate
  title: ''
  type: StatusPage
  url: https://uptime.casavo.com/
- group: company
  title: ''
  type: Careers
  url: https://casavo.com/en/careers/
- group: other
  title: ''
  type: Engineering
  url: https://casavo.com/en/engineering/
- group: agent
  href: https://artifacts.apis.io/casavo/llms/casavo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/casavo-llms.txt
- group: design
  href: https://artifacts.apis.io/casavo/conformance/casavo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/casavo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/casavo/security/casavo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casavo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/casavo/terms/casavo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/casavo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/casavo/privacy/casavo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/casavo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/casavo/eligibility/casavo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/casavo-eligibility.yml
coverage:
  checked: '2026-08-09'
  detail: Casavo's Virtual Tools (Realisti.co) REST API is live and its v4 collection index is served anonymously, but the API reference Casavo published to integrators (editor.realisti.co/api/v4/docs/) now 404s, the whole HubSpot help centre that pointed at it 404s, every resource collection answers 401, and API use is a per-account plan entitlement (plan.can_api_use_api_key) reachable only through a login-gated Freshdesk support portal.
  evidence:
  - status: 200
    url: https://editor.realisti.co/api/v4/
  - status: 404
    url: https://editor.realisti.co/api/v4/docs/
  - status: 401
    url: https://editor.realisti.co/api/v4/house/
  - status: 404
    url: https://help.casavo.com/documentazione-api
  - status: 302
    url: https://support.casavo.com/
  reason: customer-only-docs
  state: gated
created: '2026-08-09'
description: 'Casavo Management S.p.A. is an Italian proptech company founded in Milan in 2017 by Giorgio Tinacci that operates a digital residential real estate platform across Italy, Spain, France and Portugal. It began as an iBuyer — instantly valuing, buying, renovating and reselling homes — and has since shifted to a marketplace and brokerage model that connects sellers, buyers and partner estate agents, wrapping the transaction in mortgage brokerage, document management and renovation services. Casavo''s developer-facing surface is not its consumer marketplace but the virtual-tour platform it acquired, Realisti.co (marketed as Casavo Virtual Tools): a versioned REST API at editor.realisti.co that lets partner agencies and property-management software create virtual tours, retrieve tour URLs, and activate or deactivate a tour at the end of a mandate. The company also runs a public GitHub organization of DevOps tooling, Helm charts, Terraform modules and the Habitat design system, and
  an engineering blog.'
image: https://casavo-wine.imgix.net/images/seo/casavo-og-image.png
layout: provider
modified: '2026-08-09'
name: Casavo
nav: Providers
network: true
overview: 'Casavo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Marketplace, and Virtual Tours.


  Casavo''s developer surface includes signup flow, support, engineering blog, and 14 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 21.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.21
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    - italy
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
    - italy-southern-europe
  previous_composite: 22.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/casavo/casavo-2026-09-02T145020.png
security:
- kind: authentication
  name: Casavo Authentication
  slug: casavo-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Casavo Domain Security
  slug: casavo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: casavo
tags:
- Company
- Real Estate
- PropTech
- Marketplace
- Virtual Tours
- Property Listings
- Italy
- Spain
- France
- Mortgage
website: https://casavo.com/
---
