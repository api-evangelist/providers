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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/slashr-dev/well-known/slashr-dev-nullrabbit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slashr-dev-nullrabbit-security.txt
- group: auth
  title: ''
  type: Security
  url: https://nullrabbit.ai/research
- group: agent
  href: https://artifacts.apis.io/slashr-dev/llms/slashr-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slashr-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/slashr-dev/well-known/slashr-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slashr-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/slashr-dev/well-known/slashr-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slashr-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/slashr-dev/hosts/slashr-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slashr-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/slashr-dev/vendors/slashr-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slashr-dev-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://slashr.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.slashr.dev/
- group: auth
  href: https://artifacts.apis.io/slashr-dev/security/slashr-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slashr-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slashr-dev/security/slashr-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slashr-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slashr.dev/
coverage:
  checked: '2026-11-25'
  detail: API endpoints require authentication, returning 401 for OpenAPI and GraphQL introspection.
  evidence:
  - status: 401
    url: https://api.slashr.dev/openapi.json
  - status: 401
    url: https://slashr.dev/api/graphql
  reason: auth-required
  state: gated
created: '2026-11-24'
description: Slashr provides a validator risk index and live slashing feed for blockchain networks. It aggregates incident data, stake information, and performance metrics across validators, offering continuous monitoring for staking operators, risk teams, and treasury desks. The platform tracks events such as slashing, downtime, and commission changes across multiple networks, delivering actionable insights via a public API and web interface.
image: https://slashr.dev/og-image.png
layout: provider
modified: '2026-11-24'
name: Slashr
nav: Providers
network: true
overview: 'Slashr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Risk Management, Validator, and Monitoring.


  Slashr''s developer surface includes documentation and 11 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 8.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Slashr Domain Security
  slug: slashr-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Slashr Vulnerability Disclosure
  slug: slashr-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: slashr-dev
tags:
- Blockchain
- Risk Management
- Validator
- Monitoring
website: https://slashr.dev/
---
