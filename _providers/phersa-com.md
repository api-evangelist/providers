---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Phersa platform.
  name: Phersa API
  slug: phersa-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/phersa-com/plans/phersa-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phersa-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/phersa-com/cli/phersa-com-cli.yml
  title: ''
  type: CLI
  url: cli/phersa-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/phersa-com/security/phersa-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/phersa-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/phersa-com/llms/phersa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phersa-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/phersa-com/well-known/phersa-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/phersa-com-security.txt
- group: agent
  href: https://artifacts.apis.io/phersa-com/well-known/phersa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phersa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/phersa-com/hosts/phersa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phersa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/phersa-com/vendors/phersa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phersa-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phersa.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phersa.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.phersa.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phersa
- group: docs
  title: ''
  type: Documentation
  url: https://phersa.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://phersa.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://phersa.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/phersa-com/security/phersa-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/phersa-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/phersa-com/security/phersa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phersa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phersa.com/
coverage:
  checked: '2026-11-20'
  detail: Documentation is available at https://phersa.com/docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://phersa.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Phersa is a platform for building and monetizing AI personas. It enables creators to find existing video personas performing on Instagram and Facebook, craft their own AI-driven personas, and monetize them through various channels. The service offers tools for video sourcing, AI model integration, and revenue management, targeting creators, marketers, and brands looking to leverage AI in social media content. Phersa aims to simplify the creation and commercialization of AI personas, providing a marketplace and analytics to maximize engagement and earnings.
image: https://phersa.com/og-image.png
layout: provider
modified: '2026-11-20'
name: Phersa
nav: Providers
network: true
overview: 'Phersa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Video, Monetization, and Social Media.


  Phersa''s developer surface includes CLI, documentation, pricing, getting-started guide, and 14 more developer resources.'
plans:
- name: Phersa Plans Pricing
  plan_count: 2
  slug: phersa-com-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 15.1
      score: 26.6
      weight: 0.15
    base: 26.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.76
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Phersa Domain Security
  slug: phersa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Phersa Vulnerability Disclosure
  slug: phersa-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: phersa-com
tags:
- Artificial Intelligence
- Platform
- Video
- Monetization
- Social Media
website: https://phersa.com/
---
