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
- description: API documentation is not publicly available; attempts to locate OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts returned none.
  name: Generation Home API
  slug: generation-home-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/generation-home/security/generation-home-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/generation-home-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/generation-home/well-known/generation-home-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/generation-home-security.txt
- group: auth
  href: https://artifacts.apis.io/generation-home/well-known/generation-home-intermediaries-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/generation-home-intermediaries-security.txt
- group: auth
  href: https://artifacts.apis.io/generation-home/well-known/generation-home-generationhome-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/generation-home-generationhome-security.txt
- group: auth
  href: https://artifacts.apis.io/generation-home/well-known/generation-home-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/generation-home-app-security.txt
- group: agent
  href: https://artifacts.apis.io/generation-home/well-known/generation-home-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/generation-home-well-known.yml
- group: other
  href: https://artifacts.apis.io/generation-home/hosts/generation-home-hosts.yml
  title: ''
  type: Hosts
  url: hosts/generation-home-hosts.yml
- group: other
  href: https://artifacts.apis.io/generation-home/vendors/generation-home-vendors.yml
  title: ''
  type: Vendors
  url: vendors/generation-home-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.generationhome.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.generationhome.com/privacy-notice
- group: start
  title: ''
  type: GettingStarted
  url: https://www.generationhome.com/get-started
- group: auth
  href: https://artifacts.apis.io/generation-home/security/generation-home-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/generation-home-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/generation-home/security/generation-home-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/generation-home-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://generationhome.com
created: '2026-12-13'
description: Generation Home, trading as Imagine Mortgages Ltd, is a UK residential mortgage lender that provides mortgage products such as Income Booster, New Build Boost and interest‑only flexible payment plans. It targets first‑time buyers, home movers and remortgagers seeking to increase borrowing capacity or reduce deposit requirements. The company is authorised and regulated by the Financial Conduct Authority.
image: https://www.generationhome.com/www/opengraph-image.png?f5ddf8914793c455
layout: provider
modified: '2026-12-13'
name: Generation Home
nav: Providers
network: true
overview: 'Generation Home is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mortgage, Homeownership, First‑time Buyer, equity loan, and interest‑only.


  Generation Home''s developer surface includes support, getting-started guide, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 12.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Generation Home Domain Security
  slug: generation-home-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Generation Home Vulnerability Disclosure
  slug: generation-home-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: generation-home
tags:
- Mortgage
- Homeownership
- First‑time Buyer
- equity loan
- interest‑only
- UK housing
website: https://generationhome.com
---
