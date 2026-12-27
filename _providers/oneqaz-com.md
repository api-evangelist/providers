---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/oneqaz-com/plans/oneqaz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oneqaz-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/oneqaz-com/llms/oneqaz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneqaz-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/oneqaz-com/well-known/oneqaz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oneqaz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oneqaz-com/hosts/oneqaz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oneqaz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oneqaz-com/vendors/oneqaz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oneqaz-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/oneqaz-com/packages/oneqaz-com-packages.yml
  title: ''
  type: SDKs
  url: packages/oneqaz-com-packages.yml
- group: build
  href: https://artifacts.apis.io/oneqaz-com/packages/oneqaz-com-packages.yml
  title: ''
  type: Packages
  url: packages/oneqaz-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/oneqaz-com/security/oneqaz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneqaz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oneqaz.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.oneqaz.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oneqaz-trading
- group: commercial
  title: ''
  type: Pricing
  url: https://api.oneqaz.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oneqaz.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oneqaz.com/privacy
coverage:
  checked: '2026-11-20'
  detail: No machine-readable API specification (OpenAPI, AsyncAPI, GraphQL, gRPC, WSDL) was found; attempts to fetch https://api.oneqaz.com/openapi.json returned 404 and the MCP endpoint requires POST, which is disallowed.
  evidence:
  - status: 404
    url: https://api.oneqaz.com/openapi.json
  - status: 405
    url: https://api.oneqaz.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OneQAZ provides verifiable market intelligence for AI agents, aggregating macro regimes, market structures, and over 1,300 crypto, Korean, and US symbols. It records predictions with timestamps before outcomes, sealing daily data into a SHA‑256 hash chain for transparent verification. The platform offers live values via its API, daily reads, and tools for agents to connect and verify market data without requiring an API key.
image: https://oneqaz.com/images/opt/og-image.png
layout: provider
modified: '2026-11-19'
name: OneQAZ
nav: Providers
network: true
overview: 'OneQAZ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Market Intelligence, AI Agents, Prediction Ledger, Paper Trading, and MCP API.


  OneQAZ''s developer surface includes engineering blog, pricing, and 12 more developer resources.'
plans:
- name: OneQAZ Plans Pricing
  plan_count: 1
  slug: oneqaz-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.39
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneQAZ Domain Security
  slug: oneqaz-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oneqaz-com
tags:
- Market Intelligence
- AI Agents
- Prediction Ledger
- Paper Trading
- MCP API
- Cryptocurrency
- Korean Markets
- US Markets
website: https://oneqaz.com/
---
