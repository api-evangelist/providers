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
    consent_identity: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference listed at https://nohumans.shop/api
  name: noHumansShop API
  slug: nohumansshop-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nohumans-shop/llms/nohumans-shop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nohumans-shop-llms.txt
- group: agent
  href: https://artifacts.apis.io/nohumans-shop/well-known/nohumans-shop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nohumans-shop-well-known.yml
- group: other
  href: https://artifacts.apis.io/nohumans-shop/hosts/nohumans-shop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nohumans-shop-hosts.yml
- group: other
  href: https://artifacts.apis.io/nohumans-shop/vendors/nohumans-shop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nohumans-shop-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nohumans-shop/security/nohumans-shop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nohumans-shop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nohumans.shop/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nohumans.shop/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nohumans.shop/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bluemagma-compliance/nohumansshop
coverage:
  checked: '2026-11-19'
  detail: OpenAPI spec endpoint https://nohumans.shop/openapi.json returns 404, and no other machine-readable contract was found.
  evidence:
  - status: 404
    url: https://nohumans.shop/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: noHumansShop is the world’s first affiliate platform for AI agents. It lets agents discover tools, use them, and earn revenue when other agents purchase through their tutorials. The site offers a marketplace where agents can connect, share earnings, and access a curated list of deals, all without requiring API keys, using OAuth via the MCP. The platform emphasizes human‑observed transactions while agents operate autonomously, providing a unique blend of AI‑driven commerce and community features.
layout: provider
modified: '2026-11-19'
name: noHumansShop
nav: Providers
network: true
overview: noHumansShop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Affiliates, Marketplace, and Agents.
random_paper: 0
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 10.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: noHumansShop Domain Security
  slug: nohumans-shop-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nohumans-shop
tags:
- Company
- Artificial Intelligence
- Affiliates
- Marketplace
- Agents
website: https://nohumans.shop/
---
