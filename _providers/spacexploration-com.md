---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer guides for SPACEXPLORATION API covering listing, selling, leasing commercial properties.
  name: SPACEXPLORATION API
  slug: spacexploration-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/spacexploration-com/plans/spacexploration-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spacexploration-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/spacexploration-com/security/spacexploration-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/spacexploration-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spacexploration-com/authentication/spacexploration-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spacexploration-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/spacexploration-com/llms/spacexploration-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spacexploration-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/spacexploration-com/well-known/spacexploration-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spacexploration-com-security.txt
- group: agent
  href: https://artifacts.apis.io/spacexploration-com/well-known/spacexploration-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spacexploration-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/spacexploration-com/hosts/spacexploration-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spacexploration-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spacexploration-com/vendors/spacexploration-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spacexploration-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spacexploration.com/terms
- group: operate
  title: ''
  type: Support
  url: https://spacexploration.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spacexploration.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://spacexploration.com/pricing
- group: start
  title: ''
  type: Login
  url: https://spacexploration.com/login
- group: other
  title: ''
  type: Leadership
  url: https://spacexploration.com/team/bills-team
- group: docs
  title: ''
  type: Documentation
  url: https://spacexploration.com/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spacexploration
- group: auth
  href: https://artifacts.apis.io/spacexploration-com/security/spacexploration-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spacexploration-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spacexploration-com/security/spacexploration-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spacexploration-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spacexploration.com/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, GraphQL, AsyncAPI, or other contract found despite documentation pages.
  evidence:
  - status: 404
    url: https://api.spacexploration.com/openapi.json
  - status: 404
    url: https://api.spacexploration.com/openapi.yaml
  - status: 404
    url: https://api.spacexploration.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SPACEXPLORATION is a free commercial real estate listing platform that enables brokers and owners to list office, retail, industrial, land and multifamily properties for sale or lease. Founded by Bogdan Kharchenko and Nick Gromicko, it offers AI‑driven search, public record integration, and a marketplace where anyone can discover or list commercial spaces without broker fees.
image: https://spacexploration.com/og-image.png?v=d1e47a92
layout: provider
modified: '2026-11-25'
name: SPACEXPLORATION
nav: Providers
network: true
overview: 'SPACEXPLORATION is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Listings, Commercial, Artificial Intelligence, and Marketplace.


  SPACEXPLORATION''s developer surface includes authentication, support, pricing, documentation, and 15 more developer resources.'
plans:
- name: SPACEXPLORATION Plans Pricing
  plan_count: 1
  slug: spacexploration-com-plans-pricing
random_paper: 32
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 25.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 76.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SPACEXPLORATION Authentication
  slug: spacexploration-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SPACEXPLORATION Domain Security
  slug: spacexploration-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SPACEXPLORATION Vulnerability Disclosure
  slug: spacexploration-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: spacexploration-com
tags:
- Real Estate
- Listings
- Commercial
- Artificial Intelligence
- Marketplace
website: https://spacexploration.com/
---
