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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/forge-rewards/llms/forge-rewards-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forge-rewards-llms.txt
- group: agent
  href: https://artifacts.apis.io/forge-rewards/well-known/forge-rewards-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forge-rewards-well-known.yml
- group: other
  href: https://artifacts.apis.io/forge-rewards/hosts/forge-rewards-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forge-rewards-hosts.yml
- group: other
  href: https://artifacts.apis.io/forge-rewards/vendors/forge-rewards-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forge-rewards-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinforge.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinforge.app/privacypolicy
- group: company
  title: ''
  type: Blog
  url: https://www.joinforge.app/blog
- group: auth
  href: https://artifacts.apis.io/forge-rewards/security/forge-rewards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forge-rewards-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinforge.app/
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at the API host.
  evidence:
  - status: 404
    url: https://api.joinforge.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Forge Rewards operates a loyalty and rewards platform that partners with restaurants to offer customers points, discounts, and membership benefits through a mobile app. The service enables users to earn and redeem rewards, manage memberships, and track orders placed with participating eateries. Forge’s public site provides support resources, privacy policy details, and contact information, reflecting its focus on enhancing dining experiences via digital incentives.
layout: provider
modified: '2026-12-16'
name: Forge Rewards
nav: Providers
network: true
overview: 'Forge Rewards is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Forge Rewards'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 9.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 9.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Forge Rewards Domain Security
  slug: forge-rewards-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forge-rewards
tags:
- Company
website: https://www.joinforge.app/
---
