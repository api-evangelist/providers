---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Vest Agentic Access
  operation_count: 8
  slug: getvest-ai-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.getvest.ai
  baseurl_source: declared
  description: The Claim API from Vest — 1 operation(s) for claim.
  name: Vest Claim API
  slug: getvest-ai-claim-api
- baseURL: https://app.getvest.ai
  baseurl_source: declared
  description: The Estimate API from Vest — 1 operation(s) for estimate.
  name: Vest Estimate API
  slug: getvest-ai-estimate-api
- baseURL: https://app.getvest.ai
  baseurl_source: declared
  description: The Stack API from Vest — 1 operation(s) for stack.
  name: Vest Stack API
  slug: getvest-ai-stack-api
- baseURL: https://app.getvest.ai
  baseurl_source: declared
  description: The Submit Tool API from Vest — 1 operation(s) for submit tool.
  name: Vest Submit Tool API
  slug: getvest-ai-submit-tool-api
- baseURL: https://app.getvest.ai
  baseurl_source: declared
  description: The Tools API from Vest — 3 operation(s) for tools.
  name: Vest Tools API
  slug: getvest-ai-tools-api
- baseURL: https://app.getvest.ai
  baseurl_source: declared
  description: The Wallet API from Vest — 1 operation(s) for wallet.
  name: Vest Wallet API
  slug: getvest-ai-wallet-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/getvest-ai/agentic-access/getvest-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getvest-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getvest-ai/plans/getvest-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getvest-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getvest-ai/rules/getvest-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/getvest-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/getvest-ai/errors/getvest-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getvest-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getvest-ai/conformance/getvest-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getvest-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getvest-ai/llms/getvest-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getvest-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/getvest-ai/mcp/getvest-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getvest-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getvest-ai/well-known/getvest-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getvest-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getvest-ai/hosts/getvest-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getvest-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getvest-ai/vendors/getvest-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getvest-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getvest.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getvest.ai/pricing
- group: auth
  href: https://artifacts.apis.io/getvest-ai/authentication/getvest-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getvest-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getvest-ai/security/getvest-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getvest-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getvest.ai/
created: '2026-11-10'
description: Vest helps businesses unlock new customers, distribution channels and markets through strategic partnerships. We identify the opportunities, build the relationships and manage execution, powered by our own technology. Vest is a partnership-led growth platform serving SaaS, AI, e‑commerce and service businesses.
layout: provider
mcp_servers:
- description: Remote MCP server at app.getvest.ai.
  name: Vest MCP Server
  slug: getvest-ai-mcp-yml
modified: '2026-11-10'
name: Vest
nav: Providers
network: true
overview: 'Vest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Claim API, Estimate API, Stack API, and 3 more. Tagged areas include Partnerships, Growth Platform, Channel Management, and Marketplace Integration.


  The Vest catalog on APIs.io includes 1 Spectral governance ruleset.


  Vest''s developer surface includes pricing, authentication, and 13 more developer resources.'
plans:
- name: Vest Plans Pricing
  plan_count: 4
  slug: getvest-ai-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Vest API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: getvest-ai-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.08
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 12.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 53.8
    developer_ergonomics: 11.6
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getvest-ai/getvest-ai-2026-12-08T212237.png
security:
- kind: authentication
  name: Vest Authentication
  slug: getvest-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vest Domain Security
  slug: getvest-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getvest-ai
tags:
- Partnerships
- Growth Platform
- Channel Management
- Marketplace Integration
website: https://getvest.ai/
---
