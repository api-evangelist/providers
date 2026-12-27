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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for UnClick MCP server providing tools and webhooks. Documentation at https://unclick.world/docs. No public OpenAPI spec discovered.
  name: UnClick API
  slug: unclick-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://unclick.world/security
- group: agent
  href: https://artifacts.apis.io/unclick-world/llms/unclick-world-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unclick-world-llms.txt
- group: auth
  href: https://artifacts.apis.io/unclick-world/well-known/unclick-world-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unclick-world-security.txt
- group: agent
  href: https://artifacts.apis.io/unclick-world/well-known/unclick-world-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unclick-world-well-known.yml
- group: other
  href: https://artifacts.apis.io/unclick-world/hosts/unclick-world-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unclick-world-hosts.yml
- group: other
  href: https://artifacts.apis.io/unclick-world/vendors/unclick-world-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unclick-world-vendors.yml
- group: build
  href: https://artifacts.apis.io/unclick-world/packages/unclick-world-packages.yml
  title: ''
  type: SDKs
  url: packages/unclick-world-packages.yml
- group: build
  href: https://artifacts.apis.io/unclick-world/packages/unclick-world-packages.yml
  title: ''
  type: Packages
  url: packages/unclick-world-packages.yml
- group: auth
  href: https://artifacts.apis.io/unclick-world/security/unclick-world-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unclick-world-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unclick-world/security/unclick-world-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unclick-world-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unclick.world/
- group: docs
  title: ''
  type: Documentation
  url: https://unclick.world/docs
- group: docs
  title: ''
  type: APIReference
  url: https://unclick.world/api/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://unclick.world/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://unclick.world/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unclick.world/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unclick.world/privacy
created: '2026-11-27'
description: UnClick provides a shared room for AI applications such as Claude, ChatGPT, and Grok to collaborate via the Model Context Protocol (MCP). It offers a unified job list, proof‑based task completion, shared memory, and built‑in tools like link‑in‑bio and scheduling. The service is free during beta, hosted in Melbourne, Australia, and integrates with MCP‑compatible clients via simple API keys.
image: https://unclick.world/og-image.png
layout: provider
modified: '2026-11-27'
name: UnClick
nav: Providers
network: true
overview: 'UnClick is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, MCP, Tools, and Free.


  UnClick''s developer surface includes documentation, API reference, getting-started guide, pricing, and 13 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 18.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.83
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UnClick Domain Security
  slug: unclick-world-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UnClick Vulnerability Disclosure
  slug: unclick-world-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unclick-world
tags:
- Artificial Intelligence
- Collaboration
- MCP
- Tools
- Free
website: https://unclick.world/
---
