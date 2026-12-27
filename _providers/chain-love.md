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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Chain.Love Agentic Access
  operation_count: 5
  slug: chain-love-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://www.chain.love
  baseurl_source: declared
  description: Text files and manifests for AI crawlers and agents.
  name: Chain.Love AI Context API
  slug: chain-love-ai-context-api
- baseURL: https://www.chain.love
  baseurl_source: declared
  conformant_ops: 1
  description: Public endpoints for discovering Chain.Love resources.
  name: Chain.Love Discovery API
  slug: chain-love-discovery-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/chain-love/agentic-access/chain-love-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chain-love-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/chain-love/rules/chain-love-rules.yml
  title: ''
  type: Spectral
  url: rules/chain-love-rules.yml
- group: design
  href: https://artifacts.apis.io/chain-love/vocabulary/chain-love-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chain-love-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/chain-love/conformance/chain-love-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chain-love-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chain-love/llms/chain-love-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chain-love-llms.txt
- group: agent
  href: https://artifacts.apis.io/chain-love/well-known/chain-love-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chain-love-well-known.yml
- group: other
  href: https://artifacts.apis.io/chain-love/hosts/chain-love-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chain-love-hosts.yml
- group: other
  href: https://artifacts.apis.io/chain-love/vendors/chain-love-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chain-love-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chain.love/
- group: auth
  title: ''
  type: Security
  url: https://app.chain.love/toolbox/security
- group: build
  title: ''
  type: SDKs
  url: https://app.chain.love/toolbox/sdks
- group: auth
  href: https://artifacts.apis.io/chain-love/security/chain-love-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chain-love-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chain.love/
- group: docs
  title: ''
  type: APIReference
  url: https://www.chain.love/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.chain.love/about
- group: operate
  title: ''
  type: Support
  url: https://www.chain.love/contact-us
- group: company
  title: ''
  type: Blog
  url: https://chain-love.gitbook.io/chain-love-docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Chain-Love/chain-love
created: '2026-11-03'
description: Chain.Love helps developers and AI agents discover Web3 infrastructure across 15 categories, including MCP servers, APIs, wallets, bridges, and SDKs. Founded in 2018, it offers a discovery platform, MCP gateway, and AI context services for global users.
image: https://www.chain.love/chainlove.png
layout: provider
modified: '2026-11-03'
name: Chain.Love
nav: Providers
network: true
overview: 'Chain.Love publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: AI Context API and Discovery API. Tagged areas include Web3 Infrastructure, RPC, Indexing, Oracle, and Bridge.


  The Chain.Love catalog on APIs.io includes 1 Spectral governance ruleset.


  Chain.Love''s developer surface includes API reference, getting-started guide, support, engineering blog, and 14 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Chain.Love API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: chain-love-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 32.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.47
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/chain-love/chain-love-2026-12-08T195747.png
security:
- kind: domain-security
  name: Chain.Love Domain Security
  slug: chain-love-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chain-love
tags:
- Web3 Infrastructure
- RPC
- Indexing
- Oracle
- Bridge
- Developer Tools
- Marketplace
website: https://www.chain.love/
---
