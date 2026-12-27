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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides free JSON price data for TLDs without authentication.
  name: Domain price API
  slug: domain-price-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tldmath-com/llms/tldmath-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tldmath-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tldmath-com/hosts/tldmath-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tldmath-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tldmath-com/vendors/tldmath-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tldmath-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tldmath.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tldmath.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.tldmath.com/tld/news
- group: other
  title: ''
  type: Leadership
  url: https://www.tldmath.com/tld/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tldmath.com/developers
- group: company
  title: ''
  type: Blog
  url: https://www.tldmath.com/tld/blog
- group: auth
  href: https://artifacts.apis.io/tldmath-com/security/tldmath-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tldmath-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tldmath.com/
coverage:
  checked: '2026-11-26'
  detail: The developer portal provides a free JSON API but no OpenAPI or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://www.tldmath.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TLDMath provides a transparent view of domain registration costs, showing both first‑year prices and renewal fees across multiple registrars. By aggregating live pricing data, it helps users understand the true long‑term cost of owning a domain, avoid promotional traps, and make informed purchasing decisions. The service also offers tools for domain name brainstorming, renewal tracking, and price comparison, aiming to bring clarity to the often opaque domain market.
image: https://www.tldmath.com/opengraph-image?768f8a22b45a8f71
layout: provider
modified: '2026-11-26'
name: TLDMath
nav: Providers
network: true
overview: 'TLDMath is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Domain, Pricing, Tools, and Transparency.


  TLDMath''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TLDMath Domain Security
  slug: tldmath-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tldmath-com
tags:
- Company
- Domain
- Pricing
- Tools
- Transparency
website: https://tldmath.com/
---
