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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/knock-com:443/llms/knock-com:443-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knock-com:443-llms.txt
- group: other
  href: https://artifacts.apis.io/knock-com:443/hosts/knock-com:443-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knock-com:443-hosts.yml
- group: other
  href: https://artifacts.apis.io/knock-com:443/vendors/knock-com:443-vendors.yml
  title: ''
  type: Vendors
  url: vendors/knock-com:443-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.knock.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.knock.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.knock.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.knock.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.knock.com/
- group: auth
  href: https://artifacts.apis.io/knock-com:443/security/knock-com:443-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knock-com:443-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.knock.com
coverage:
  checked: '2026-12-14'
  detail: All API endpoints require authentication, returning 401 for unauthenticated requests.
  evidence:
  - status: 401
    url: https://partners.knock.com/api/graphql
  reason: auth-required
  state: gated
created: '2026-12-14'
description: Knock offers the Knock Bridge Loan, allowing homeowners to use the equity tied up in their current home to purchase their next one before the old one sells. The company partners with lenders and real‑estate agents to provide cash flow, certainty, convenience and competitiveness for buyers and sellers in the United States. Founded in 2015, Knock Lending, LLC operates nationwide, offering bridge loans and related services to streamline home‑buying transitions.
image: https://sb-assets.knock.com/f/1005183/1200x630/2acfb49289/fb_cover.jpg/m/
layout: provider
modified: '2026-12-14'
name: Knock
nav: Providers
network: true
overview: 'Knock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Fintech, Mortgage, Home Buying, and Bridge Loans.


  Knock''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Knock Domain Security
  slug: knock-com:443-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: knock-com:443
tags:
- Real Estate
- Fintech
- Mortgage
- Home Buying
- Bridge Loans
website: https://www.knock.com
---
