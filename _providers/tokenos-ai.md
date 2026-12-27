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
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Full public API for TokenOS platform, curated agent surface.
  name: TokenOS API
  slug: tokenos-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tokenos-ai/plans/tokenos-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tokenos-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tokenos-ai/changelog/tokenos-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tokenos-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/tokenos-ai/conformance/tokenos-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tokenos-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tokenos-ai/llms/tokenos-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tokenos-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/tokenos-ai/mcp/tokenos-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tokenos-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/tokenos-ai/hosts/tokenos-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tokenos-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tokenos-ai/vendors/tokenos-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tokenos-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tokenos.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tokenos.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://tokenos.ai/docs/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://tokenos.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://tokenos.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/tokenos-ai/security/tokenos-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokenos-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokenos.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://tokenos.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tokenos.ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://tokenos.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://tokenos.ai/blog
- group: commercial
  href: https://artifacts.apis.io/tokenos-ai/terms/tokenos-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tokenos-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tokenos-ai/privacy/tokenos-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tokenos-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tokenos-ai/eligibility/tokenos-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tokenos-ai-eligibility.yml
created: '2026-10-29'
description: TokenOS is an AI‑powered operating system for building, deploying and launching Web3 applications. It lets developers describe an app in plain language and generates full‑stack Solana and EVM dApps, handling smart‑contract compilation, wallet integration, and deployment to multiple chains. The platform includes a marketplace for AI agents, a P2P AI inference market, and tools for token launches, NFTs, DAOs, and more, all without custodial control of private keys.
image: https://tokenos.ai/og_tokenos.png
layout: provider
mcp_servers:
- description: Remote MCP server at tokenos.ai.
  name: tokenos-ai MCP Server
  slug: tokenos-ai-mcp-yml
modified: '2026-10-29'
name: tokenos-ai
nav: Providers
network: true
overview: 'tokenos-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Web3, Platform, Tokenization, and Decentralized.


  tokenos-ai''s developer surface includes changelog, getting-started guide, API reference, documentation, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: tokenos-ai Plans Pricing
  plan_count: 4
  slug: tokenos-ai-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 26.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.85
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tokenos-ai/tokenos-ai-2026-11-03T144838.png
security:
- kind: domain-security
  name: tokenos-ai Domain Security
  slug: tokenos-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tokenos-ai
tags:
- Artificial Intelligence
- Web3
- Platform
- Tokenization
- Decentralized
website: https://tokenos.ai/
---
