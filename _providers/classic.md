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
    agent_skills: documented
    agentic_access: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.shapeshift.com
  baseurl_source: declared
  description: The Affiliate API from Classic — 5 operation(s) for affiliate.
  name: Classic Affiliate API
  slug: classic-affiliate-api
- baseURL: https://api.shapeshift.com
  baseurl_source: declared
  description: The Auth API from Classic — 2 operation(s) for auth.
  name: Classic Auth API
  slug: classic-auth-api
- baseURL: https://api.shapeshift.com
  baseurl_source: declared
  conformant_ops: 3
  description: The Supported Assets API from Classic — 3 operation(s) for supported assets.
  name: Classic Supported Assets API
  slug: classic-supported-assets-api
- baseURL: https://api.shapeshift.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Supported Chains API from Classic — 2 operation(s) for supported chains.
  name: Classic Supported Chains API
  slug: classic-supported-chains-api
- baseURL: https://api.shapeshift.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Swaps API from Classic — 3 operation(s) for swaps.
  name: Classic Swaps API
  slug: classic-swaps-api
artifact_total: 15
collections:
- collection_type: open
  name: ShapeShift Public Affiliate API
  slug: open-classic-affiliate-api
- collection_type: open
  name: ShapeShift Public Affiliate Auth API
  slug: open-classic-auth-api
- collection_type: open
  name: ShapeShift Public Affiliate Supported Assets API
  slug: open-classic-supported-assets-api
- collection_type: open
  name: ShapeShift Public Affiliate Supported Chains API
  slug: open-classic-supported-chains-api
- collection_type: open
  name: ShapeShift Public Affiliate Swaps API
  slug: open-classic-swaps-api
common:
- group: company
  title: ''
  type: Website
  url: https://og.shapeshift.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.shapeshift.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.shapeshift.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.shapeshift.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shapeshift
- group: company
  title: ''
  type: Blog
  url: https://shapeshift.com/blog
- group: operate
  title: ''
  type: Support
  url: https://shapeshift.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shapeshift.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shapeshift.com/privacy-policy
- group: docs
  href: https://artifacts.apis.io/classic/openapi/_original/classic-shapeshift-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/classic-shapeshift-openapi-original.json
- group: other
  href: https://artifacts.apis.io/classic/overlays/classic-shapeshift-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/classic-shapeshift-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/classic/authentication/classic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/classic-authentication.yml
- group: design
  href: https://artifacts.apis.io/classic/conventions/classic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/classic-conventions.yml
- group: design
  href: https://artifacts.apis.io/classic/errors/classic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/classic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/classic/conformance/classic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/classic-conformance.yml
- group: design
  href: https://artifacts.apis.io/classic/lifecycle/classic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/classic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/classic/data-model/classic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/classic-data-model.yml
- group: auth
  href: https://artifacts.apis.io/classic/security/classic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/classic-domain-security.yml
- group: build
  href: https://artifacts.apis.io/classic/packages/classic-packages.yml
  title: ''
  type: Packages
  url: packages/classic-packages.yml
- group: build
  href: https://artifacts.apis.io/classic/packages/classic-packages.yml
  title: ''
  type: SDKs
  url: packages/classic-packages.yml
- group: agent
  href: https://artifacts.apis.io/classic/well-known/classic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/classic-well-known.yml
- group: agent
  href: https://artifacts.apis.io/classic/mcp/classic-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/classic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/classic/llms/classic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/classic-llms.txt
- group: agent
  href: https://artifacts.apis.io/classic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Classic (a.k.a. "OG") is the legacy ShapeShift crypto swap interface at classic.shapeshift.com, now redirecting to og.shapeshift.com. ShapeShift is a self-custody, multichain crypto platform and DEX aggregator. Its Public API (api.shapeshift.com) exposes supported assets and chains (identified with CAIP-19/CAIP-2), indicative swap rates and executable swap quotes, swap-status tracking, and an affiliate/partner program authenticated with Sign-In With Ethereum (EIP-4361, returning a JWT bearer token). Surfaced as a portfolio company of Pantera Capital and enriched into the API Evangelist network.
image: https://github.com/shapeshift.png
layout: provider
modified: '2026-07-18'
name: Classic
nav: Providers
network: true
overview: 'Classic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Affiliate API, Auth API, Supported Assets API, and 2 more. Tagged areas include Company, Cryptocurrency, DEX Aggregator, Swap, and Blockchain.


  The Classic catalog on APIs.io includes 1 Spectral governance ruleset.


  Classic''s developer surface includes documentation, API reference, engineering blog, support, authentication, and 19 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Classic API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: classic-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.56
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 48.8
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 35.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/classic/classic-2026-07-25T205521.png
security:
- kind: authentication
  name: Classic Authentication
  slug: classic-authentication
  summary_line: siwe/http-bearer-jwt · 3 schemes
- kind: domain-security
  name: Classic Domain Security
  slug: classic-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: Onboard a ShapeShift affiliate and read stats
  slug: classic-affiliate-onboarding
  url: https://artifacts.apis.io/classic/skills/classic-affiliate-onboarding.md
- name: Get and track a ShapeShift swap
  slug: classic-swap-quote
  url: https://artifacts.apis.io/classic/skills/classic-swap-quote.md
slug: classic
tags:
- Company
- Cryptocurrency
- DEX Aggregator
- Swap
- Blockchain
- Wallets
- Self-Custody
website: https://og.shapeshift.com/
---
