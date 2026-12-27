---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Nibgate Agentic Access
  operation_count: 30
  slug: nibgate-xyz-agentic-access
  summary_line: 30 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.nibgate.xyz
  baseurl_source: declared
  description: Verified content discovery for humans and AI agents
  name: Nibgate Discovery API
  slug: nibgate-xyz-discovery-api
- baseURL: https://api.nibgate.xyz
  baseurl_source: declared
  description: 'JEV decision-layer helpers: LLM-scored options for deterministic decide(). Server-side only; provider keys never leave the hub.'
  name: Nibgate JEV API
  slug: nibgate-xyz-jev-api
- baseURL: https://api.nibgate.xyz
  baseurl_source: declared
  description: Public activity feed of views, unlocks, payments, tips (including pending funded holds), and ratings
  name: Nibgate Ledger API
  slug: nibgate-xyz-ledger-api
- baseURL: https://api.nibgate.xyz
  baseurl_source: declared
  description: Platform-wide stats and site indexes
  name: Nibgate Platform API
  slug: nibgate-xyz-platform-api
- baseURL: https://api.nibgate.xyz
  baseurl_source: declared
  description: Onchain reputation and leaderboards
  name: Nibgate Reputation API
  slug: nibgate-xyz-reputation-api
- baseURL: https://api.nibgate.xyz
  baseurl_source: declared
  description: 'Nib Tip: pay the creator of any page. Resolved creators are settled instantly; unresolved/external creators are held in a no-key per-domain box, claimable by them and refundable by the payer until cla'
  name: Nibgate Tips API
  slug: nibgate-xyz-tips-api
- baseURL: https://api.nibgate.xyz
  baseurl_source: declared
  description: 'x402 paid unlocks: pay USDC, receive content'
  name: Nibgate Unlocks API
  slug: nibgate-xyz-unlocks-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/nibgate-xyz/capabilities/nibgate-xyz-capability-edges.yml
  title: Nibgate Business Capability Map
  type: CapabilityMap
  url: capabilities/nibgate-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nibgate-xyz/agentic-access/nibgate-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nibgate-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nibgate-xyz/rules/nibgate-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/nibgate-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/nibgate-xyz/json-ld/nibgate-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nibgate-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/nibgate-xyz/vocabulary/nibgate-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nibgate-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nibgate-xyz/data-model/nibgate-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nibgate-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/nibgate-xyz/errors/nibgate-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nibgate-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nibgate-xyz/conformance/nibgate-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nibgate-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nibgate-xyz/llms/nibgate-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nibgate-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/nibgate-xyz/mcp/nibgate-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nibgate-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/nibgate-xyz/hosts/nibgate-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nibgate-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/nibgate-xyz/vendors/nibgate-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nibgate-xyz-vendors.yml
- group: build
  href: https://artifacts.apis.io/nibgate-xyz/packages/nibgate-xyz-packages.yml
  title: ''
  type: SDKs
  url: packages/nibgate-xyz-packages.yml
- group: build
  href: https://artifacts.apis.io/nibgate-xyz/packages/nibgate-xyz-packages.yml
  title: ''
  type: Packages
  url: packages/nibgate-xyz-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://nibgate.xyz/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.nibgate.xyz</span
- group: auth
  href: https://artifacts.apis.io/nibgate-xyz/authentication/nibgate-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nibgate-xyz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nibgate-xyz/security/nibgate-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nibgate-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nibgate.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nibgate.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://api.nibgate.xyz/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nibgate.xyz/quick-start
- group: company
  title: ''
  type: Blog
  url: https://nibgate.xyz/blog
- group: operate
  title: ''
  type: Support
  url: https://nibgate.xyz/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nibgate.xyz/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nibgate.xyz/terms
created: '2026-11-19'
description: Nibgate is a platform that enables creators to monetize their content through paid, creator‑owned routes on the Arc blockchain. It provides tools for content protection, tip payments in USDC, and discovery via leaderboards and explorer pages. The service includes a browser extension, SDKs, and an API for integrating unlockable content, analytics, and reputation signals for creators.
image: https://nibgate.xyz/og-image?v=3
jsonld:
- class_count: 3
  name: Nibgate Xyz Context
  property_count: 44
  slug: nibgate-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.nibgate.xyz.
  name: Nibgate MCP Server
  slug: nibgate-xyz-mcp-yml
modified: '2026-11-19'
name: Nibgate
nav: Providers
network: true
overview: 'Nibgate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Discovery API, JEV API, Ledger API, and 4 more. Tagged areas include Paid Content, USDC, Arc, and Content Discovery.


  The Nibgate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nibgate''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, and 20 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Nibgate API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 3
  slug: nibgate-xyz-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.97
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 54.7
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nibgate Authentication
  slug: nibgate-xyz-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nibgate Domain Security
  slug: nibgate-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nibgate-xyz
tags:
- Paid Content
- USDC
- Arc
- Content Discovery
website: https://nibgate.xyz/
---
