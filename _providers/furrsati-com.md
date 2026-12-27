---
access_model:
  confidence: low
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/furrsati-com/conformance/furrsati-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/furrsati-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/furrsati-com/llms/furrsati-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/furrsati-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/furrsati-com/well-known/furrsati-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/furrsati-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/furrsati-com/hosts/furrsati-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/furrsati-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://furrsati.com/blog/tag/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://furrsati.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://furrsati.com/app/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://furrsati.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://furrsati.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://furrsati.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://furrsati.com/blog/accounting-software-setup-small-business-lebanon
- group: auth
  href: https://artifacts.apis.io/furrsati-com/security/furrsati-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/furrsati-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://furrsati.com/
coverage:
  checked: '2026-11-09'
  detail: No public developer program or API documentation was found; attempts to fetch OpenAPI spec at the API host returned 404.
  evidence:
  - status: 404
    url: https://api.furrsati.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-09'
description: Furrsati is a freelancing marketplace for Lebanon, launched in 2024 and operated from Beirut. It is registered in England as Furrsati LTD (company number 17100100) and offers secure USD contracts and local payouts for freelancers. The platform connects clients with talent in web development, graphic design, digital marketing, content writing and more, emphasizing trust and secure payments.
layout: provider
modified: '2026-11-09'
name: Furrsati
nav: Providers
network: true
overview: 'Furrsati is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Freelancing, Marketplace, Lebanon, Payments, and Remote Work.


  Furrsati''s developer surface includes signup flow, pricing, engineering blog, getting-started guide, and 9 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 19.5
      score: 26.1
      weight: 0.15
    base: 18.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - lebanon
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/furrsati-com/furrsati-com-2026-12-08T211124.png
security:
- kind: domain-security
  name: Furrsati Domain Security
  slug: furrsati-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: furrsati-com
tags:
- Freelancing
- Marketplace
- Lebanon
- Payments
- Remote Work
website: https://furrsati.com/
---
