---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Starl3xx Labs LLC Agentic Access
  operation_count: 9
  slug: walletlink-social-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- baseURL: https://walletlink.social/api/v1
  baseurl_source: declared
  description: Index coverage and your own usage. Both are free.
  name: Starl3xx Labs LLC Account API
  slug: walletlink-social-account-api
- baseURL: https://walletlink.social/api/v1
  baseurl_source: declared
  description: The async surface. Submit a list, poll it, collect the results. A job resolves wallets the index has not checked against live sources, which the synchronous lookups never do.
  name: Starl3xx Labs LLC Jobs API
  slug: walletlink-social-jobs-api
- baseURL: https://walletlink.social/api/v1
  baseurl_source: declared
  description: Address in, identities out.
  name: Starl3xx Labs LLC Lookups API
  slug: walletlink-social-lookups-api
- baseURL: https://walletlink.social/api/v1
  baseurl_source: declared
  description: A one-time check of which wallets an account has linked to itself, not a way to follow a person over time. Identity in, addresses out. Paginated, and weighted double against your rate limit.
  name: Starl3xx Labs LLC Reverse lookups API
  slug: walletlink-social-reverse-lookups-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/walletlink-social/capabilities/walletlink-social-capability-edges.yml
  title: Starl3xx Labs LLC Business Capability Map
  type: CapabilityMap
  url: capabilities/walletlink-social-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/walletlink-social/agentic-access/walletlink-social-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/walletlink-social-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/walletlink-social/plans/walletlink-social-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/walletlink-social-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/walletlink-social/rules/walletlink-social-rules.yml
  title: ''
  type: Spectral
  url: rules/walletlink-social-rules.yml
- group: design
  href: https://artifacts.apis.io/walletlink-social/json-ld/walletlink-social-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/walletlink-social-context.jsonld
- group: design
  href: https://artifacts.apis.io/walletlink-social/vocabulary/walletlink-social-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/walletlink-social-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/walletlink-social/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/walletlink-social/data-model/walletlink-social-data-model.yml
  title: ''
  type: DataModel
  url: data-model/walletlink-social-data-model.yml
- group: design
  href: https://artifacts.apis.io/walletlink-social/conventions/walletlink-social-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/walletlink-social-conventions.yml
- group: design
  href: https://artifacts.apis.io/walletlink-social/conventions/walletlink-social-conventions.yml
  title: ''
  type: Conventions
  url: conventions/walletlink-social-conventions.yml
- group: auth
  href: https://artifacts.apis.io/walletlink-social/authentication/walletlink-social-authentication.yml
  title: ''
  type: Authentication
  url: authentication/walletlink-social-authentication.yml
- group: design
  href: https://artifacts.apis.io/walletlink-social/errors/walletlink-social-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/walletlink-social-problem-types.yml
- group: design
  href: https://artifacts.apis.io/walletlink-social/conformance/walletlink-social-conformance.yml
  title: ''
  type: Conformance
  url: conformance/walletlink-social-conformance.yml
- group: agent
  href: https://artifacts.apis.io/walletlink-social/llms/walletlink-social-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/walletlink-social-llms.txt
- group: other
  href: https://artifacts.apis.io/walletlink-social/a2a/walletlink-social-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/walletlink-social-a2a.yml
- group: agent
  href: https://artifacts.apis.io/walletlink-social/mcp/walletlink-social-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/walletlink-social-mcp.yml
- group: auth
  href: https://artifacts.apis.io/walletlink-social/well-known/walletlink-social-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/walletlink-social-security.txt
- group: agent
  href: https://artifacts.apis.io/walletlink-social/well-known/walletlink-social-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/walletlink-social-well-known.yml
- group: other
  href: https://artifacts.apis.io/walletlink-social/hosts/walletlink-social-hosts.yml
  title: ''
  type: Hosts
  url: hosts/walletlink-social-hosts.yml
- group: other
  href: https://artifacts.apis.io/walletlink-social/vendors/walletlink-social-vendors.yml
  title: ''
  type: Vendors
  url: vendors/walletlink-social-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://walletlink.social/terms
- group: auth
  title: ''
  type: Security
  url: https://walletlink.social/.well-known/security.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://walletlink.social/privacy
- group: company
  title: ''
  type: Blog
  url: https://walletlink.social/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.walletlink.social/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.walletlink.social/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.walletlink.social/llms.txt
- group: auth
  href: https://artifacts.apis.io/walletlink-social/security/walletlink-social-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/walletlink-social-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/walletlink-social/security/walletlink-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walletlink-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://walletlink.social/
- group: commercial
  title: ''
  type: Pricing
  url: https://walletlink.social/pricing
created: '2026-11-28'
description: Starl3xx Labs LLC operates walletlink.social, an identity index that resolves EVM wallet addresses to their associated X (Twitter) and Farcaster profiles across eight chains. Backed by an index of over 4.8 million wallets, it enables teams to discover DeFi users, NFT holders, and AI agents for outreach without sales calls. The service is free for up to 100 matches per 30‑day window, with paid trial options available.
image: https://walletlink.social/opengraph-image?a4eaac786cc1bdda
json_schemas:
- name: BatchMeta
  property_count: 5
  slug: walletlink-social-batch-meta
- name: Estimate
  property_count: 5
  slug: walletlink-social-estimate
- name: JobMeta
  property_count: 6
  slug: walletlink-social-job-meta
- name: JobStatus
  property_count: 9
  slug: walletlink-social-job-status
- name: Stats
  property_count: 5
  slug: walletlink-social-stats
- name: Usage
  property_count: 5
  slug: walletlink-social-usage
jsonld:
- class_count: 23
  name: Walletlink Social Context
  property_count: 66
  slug: walletlink-social-context
layout: provider
mcp_servers:
- description: Remote MCP server at walletlink.social.
  name: Starl3xx Labs LLC MCP Server
  slug: walletlink-social-mcp-yml
modified: '2026-11-28'
name: Starl3xx Labs LLC
nav: Providers
network: true
overview: 'Starl3xx Labs LLC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Jobs API, Lookups API, and 1 more. Tagged areas include Company, Cryptocurrency, Identity, Social, and EVM.


  The Starl3xx Labs LLC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Starl3xx Labs LLC''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, pricing, and 25 more developer resources.'
plans:
- name: Starl3xx Labs LLC Plans Pricing
  plan_count: 5
  slug: walletlink-social-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Starl3xx Labs LLC API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: walletlink-social-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.23
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Starl3xx Labs LLC Authentication
  slug: walletlink-social-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Starl3xx Labs LLC Domain Security
  slug: walletlink-social-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Starl3xx Labs LLC Vulnerability Disclosure
  slug: walletlink-social-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-wallet
  slug: walletlink-social-getwallet
  url: https://artifacts.apis.io/walletlink-social/skills/walletlink-social-getwallet.md
slug: walletlink-social
tags:
- Company
- Cryptocurrency
- Identity
- Social
- EVM
website: https://walletlink.social/
---
