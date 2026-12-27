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
- description: Provides endpoints for credit card reward data and recommendations as documented in the Guides section.
  name: RightCard API
  slug: rightcard-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://rightcard.ai/contact
- group: auth
  href: https://artifacts.apis.io/rightcard-ai/well-known/rightcard-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rightcard-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/rightcard-ai/well-known/rightcard-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rightcard-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rightcard-ai/hosts/rightcard-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rightcard-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rightcard-ai/vendors/rightcard-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rightcard-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rightcard.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://rightcard.ai/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rightcard.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://rightcard.ai/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://rightcard.ai/safari-setup
- group: auth
  href: https://artifacts.apis.io/rightcard-ai/security/rightcard-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rightcard-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rightcard-ai/security/rightcard-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rightcard-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rightcard.ai/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC specifications were found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.rightcard.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: RightCard provides a free iPhone app and Chrome extension that helps users identify which of their credit cards offers the best rewards at a given store or spending category, without requiring any bank login. It aggregates publicly available card reward data from US, Canada, and the UK banks, and presents the optimal card choice for each purchase. The service is built and maintained by an independent developer in New York, and aims to simplify reward maximization for everyday shoppers.
image: https://rightcard.ai/assets/og-image-v4.png
layout: provider
modified: '2026-11-23'
name: RightCard
nav: Providers
network: true
overview: 'RightCard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Rewards, Mobile App, Chrome Extension, and iOS.


  RightCard''s developer surface includes support, documentation, getting-started guide, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 16.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.57
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RightCard Domain Security
  slug: rightcard-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RightCard Vulnerability Disclosure
  slug: rightcard-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rightcard-ai
tags:
- Finance
- Rewards
- Mobile App
- Chrome Extension
- iOS
website: https://rightcard.ai/
---
