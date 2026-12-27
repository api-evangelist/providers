---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Skip Agentic Access
  operation_count: 15
  slug: skip-money-agentic-access
  summary_line: 15 operations · 10 acting
api_count: 2
apis:
- description: Skip:Connect oracle sidecar and chain modules exposing gRPC services for prices, currency pairs and the market map (connect.service.v2 Oracle, connect.oracle.v2 Query, connect.marketmap.v2 Query). Pub
  name: Skip:Connect Oracle gRPC API
  slug: skip-connect
- baseURL: https://api.skip.build
  baseurl_source: declared
  description: APIs swaps, transfers, and contract calls within the IBC/Cosmos Ecosystem, EVM ecosystem, and between them, including automatic DEX aggregation, bridge routing, and denom recommendation. Typical usage
  name: Skip Fungible API
  slug: skip-money-fungible-api
- baseURL: https://api.skip.build
  baseurl_source: declared
  description: APIs that return general information useful for a variety of operations
  name: Skip Info API
  slug: skip-money-info-api
- baseURL: https://api.skip.build
  baseurl_source: declared
  description: APIs for broadcasting transactions within the IBC/Cosmos ecosystem, EVM ecosystem, and between them, and tracking their status and any subsequent transfers if routing assets cross chain. Typical usage
  name: Skip Transaction API
  slug: skip-money-transaction-api
artifact_total: 21
common:
- group: build
  href: https://artifacts.apis.io/skip-money/integrations/skip-money-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/skip-money-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/skip-money/agentic-access/skip-money-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skip-money-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/skip-money/rate-limits/skip-money-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skip-money-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skip-money/plans/skip-money-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skip-money-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skip-money/rules/skip-money-rules.yml
  title: ''
  type: Spectral
  url: rules/skip-money-rules.yml
- group: design
  href: https://artifacts.apis.io/skip-money/json-ld/skip-money-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skip-money-context.jsonld
- group: design
  href: https://artifacts.apis.io/skip-money/vocabulary/skip-money-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skip-money-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skip-money/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skip-money/data-model/skip-money-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skip-money-data-model.yml
- group: design
  href: https://artifacts.apis.io/skip-money/components/skip-money-components.yml
  title: ''
  type: Components
  url: components/skip-money-components.yml
- group: operate
  href: https://artifacts.apis.io/skip-money/changelog/skip-money-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skip-money-changelog.yml
- group: design
  href: https://artifacts.apis.io/skip-money/conventions/skip-money-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skip-money-conventions.yml
- group: start
  href: https://artifacts.apis.io/skip-money/sandbox/skip-money-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/skip-money-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/skip-money/security/skip-money-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/skip-money-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skip-money/security/skip-money-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skip-money-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skip-money/authentication/skip-money-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skip-money-authentication.yml
- group: operate
  href: https://artifacts.apis.io/skip-money/lifecycle/skip-money-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/skip-money-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skip-money/lifecycle/skip-money-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skip-money-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skip-money/errors/skip-money-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/skip-money-error-codes.yml
- group: design
  href: https://artifacts.apis.io/skip-money/errors/skip-money-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skip-money-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skip-money/conformance/skip-money-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skip-money-conformance.yml
- group: other
  href: https://artifacts.apis.io/skip-money/overlays/skip-money-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skip-money-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skip-money/llms/skip-money-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skip-money-llms.txt
- group: other
  href: https://artifacts.apis.io/skip-money/a2a/skip-money-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/skip-money-a2a.yml
- group: other
  href: https://artifacts.apis.io/skip-money/hosts/skip-money-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skip-money-hosts.yml
- group: other
  href: https://artifacts.apis.io/skip-money/vendors/skip-money-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skip-money-vendors.yml
- group: build
  href: https://artifacts.apis.io/skip-money/packages/skip-money-packages.yml
  title: ''
  type: SDKs
  url: packages/skip-money-packages.yml
- group: build
  href: https://artifacts.apis.io/skip-money/packages/skip-money-packages.yml
  title: ''
  type: Packages
  url: packages/skip-money-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://cosmos.network/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.skip.build/v2/fungible/route
- group: auth
  href: https://artifacts.apis.io/skip-money/security/skip-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skip-money-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skip.money/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skip.build/go
- group: docs
  title: ''
  type: APIReference
  url: https://docs.skip.build/go/api-reference/prod/info/get-v2infochains
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.skip.build/go/general/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://docs.skip.build/go/general/quickstart-guide
- group: operate
  title: ''
  type: Support
  url: https://docs.skip.build/go/general/faq
- group: start
  title: ''
  type: SignUp
  url: https://docs.skip.build/go/general/api-keys
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.skip.build/go/release-notes/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skip-mev
- group: company
  title: ''
  type: Twitter
  url: https://x.com/SkipProtocol
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.skip.build/go/legal-and-privacy/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.skip.build/go/legal-and-privacy/privacy-policy
created: '2026-12-23'
description: Skip (Skip Protocol) builds cross-chain infrastructure for the sovereign web, centered on the Cosmos and interchain ecosystem. Its Skip:Go API provides a single endpoint for cross-chain routing, swaps and transfers across chains and bridges (including IBC, Eureka and Solana), the Skip:Go Widget embeds that any-asset-to-any-chain flow in one code snippet, and Skip:Connect is a native oracle that streams on-chain and off-chain prices and remote chain state to app chains. The bare skip.money domain now redirects to cosmos.network (Interchain/Cosmos Labs), while www.skip.money and docs.skip.build remain Skip-branded.
image: https://www.skip.money/seo.jpg
json_schemas:
- name: Asset
  property_count: 16
  slug: skip-money-asset
- name: MsgsDirectRequest
  property_count: 22
  slug: skip-money-msgs-direct-request
- name: MsgsRequest
  property_count: 15
  slug: skip-money-msgs-request
- name: RouteRequest
  property_count: 16
  slug: skip-money-route-request
- name: Route
  property_count: 19
  slug: skip-money-route
- name: StatusTxResponse
  property_count: 7
  slug: skip-money-status-tx-response
jsonld:
- class_count: 120
  name: Skip Money Context
  property_count: 199
  slug: skip-money-context
layout: provider
modified: '2026-12-23'
name: Skip
nav: Providers
network: true
overview: 'Skip publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Fungible API, Info API, Transaction API, and 1 more. Tagged areas include Company, Blockchain, Cosmos, Cross-Chain, and Interoperability.


  The Skip catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Skip''s developer surface includes changelog, sandbox, authentication, engineering blog, documentation, API reference, getting-started guide, and 36 more developer resources.'
plans:
- name: Skip Plans Pricing
  plan_count: 1
  slug: skip-money-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Skip Rate Limits
  slug: skip-money-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Skip API Rules
  rule_count: 46
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 7
  slug: skip-money-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.24
  coverage:
    artifact_dirs: 32
    catalog_earned: 73.8
    catalog_earned_first_party: 16.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 63.9
    developer_ergonomics: 71.5
    discoverability: 64.3
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Skip Authentication
  slug: skip-money-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Skip Domain Security
  slug: skip-money-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Skip Vulnerability Disclosure
  slug: skip-money-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: skip-money-cross-chain-transfer
  slug: skip-money-cross-chain-transfer
  url: https://artifacts.apis.io/skip-money/skills/skip-money-cross-chain-transfer.md
- name: skip-money-discover-assets
  slug: skip-money-discover-assets
  url: https://artifacts.apis.io/skip-money/skills/skip-money-discover-assets.md
- name: skip-money-track-transaction
  slug: skip-money-track-transaction
  url: https://artifacts.apis.io/skip-money/skills/skip-money-track-transaction.md
slug: skip-money
tags:
- Company
- Blockchain
- Cosmos
- Cross-Chain
- Interoperability
- DeFi
- Oracle
- Web3
website: https://www.skip.money/
---
