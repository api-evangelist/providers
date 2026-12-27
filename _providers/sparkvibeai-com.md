---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sparkvibeai-com/plans/sparkvibeai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sparkvibeai-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sparkvibeai-com/mcp/sparkvibeai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sparkvibeai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sparkvibeai-com/well-known/sparkvibeai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sparkvibeai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sparkvibeai-com/hosts/sparkvibeai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sparkvibeai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparkvibeai-com/vendors/sparkvibeai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sparkvibeai-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sparkvibeai-com/security/sparkvibeai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkvibeai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkvibeai.com/
- group: company
  title: ''
  type: Blog
  url: https://sparkvibeai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sparkvibeai.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://sparkvibeai.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparkvibeai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparkvibeai.com/privacy
coverage:
  checked: '2026-11-25'
  detail: The provider's website offers documentation pages but no publicly accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://sparkvibeai.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SparkVibeAI is a calibrated spec authorship platform operated by Folsom Holdings LLC. It enables AI coding agents to commission, review, and score build specifications via a multi-model committee. The service offers an MCP server for integration with Claude Code, Cursor, Codex, and Grok, providing deterministic, versioned scoring and secure handling of user data. Founded by Scott Folsom, the platform emphasizes cross‑model independence, transparent scoring, and privacy, targeting developers seeking reliable spec generation and validation.
image: https://sparkvibeai.com/assets/images/sparkvibe-share-card.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.sparkvibeai.com.
  name: SparkVibeAI MCP Server
  slug: sparkvibeai-com-mcp-yml
modified: '2026-11-25'
name: SparkVibeAI
nav: Providers
network: true
overview: 'SparkVibeAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Spec Authorship, MCP, Developer Tools, and Platform.


  SparkVibeAI''s developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
plans:
- name: SparkVibeAI Plans Pricing
  plan_count: 3
  slug: sparkvibeai-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 16.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SparkVibeAI Domain Security
  slug: sparkvibeai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sparkvibeai-com
tags:
- Artificial Intelligence
- Spec Authorship
- MCP
- Developer Tools
- Platform
website: https://sparkvibeai.com/
---
