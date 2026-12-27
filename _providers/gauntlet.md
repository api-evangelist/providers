---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Gauntlet Agentic Access
  operation_count: 20
  slug: gauntlet-agentic-access
  summary_line: 20 operations
api_count: 2
apis:
- baseURL: https://api.gauntlet.xyz
  baseurl_source: declared
  description: The Prices API from Gauntlet — 2 operation(s) for prices.
  name: Gauntlet Prices API
  slug: gauntlet-prices-api
- baseURL: https://api.gauntlet.xyz
  baseurl_source: declared
  description: The System API from Gauntlet — 2 operation(s) for system.
  name: Gauntlet System API
  slug: gauntlet-system-api
- baseURL: https://api.gauntlet.xyz
  baseurl_source: declared
  description: The TVL API from Gauntlet — 1 operation(s) for tvl.
  name: Gauntlet TVL API
  slug: gauntlet-tvl-api
- baseURL: https://api.gauntlet.xyz
  baseurl_source: declared
  description: The Users API from Gauntlet — 4 operation(s) for users.
  name: Gauntlet Users API
  slug: gauntlet-users-api
- baseURL: https://api.gauntlet.xyz
  baseurl_source: declared
  description: The Vaults API from Gauntlet — 5 operation(s) for vaults.
  name: Gauntlet Vaults API
  slug: gauntlet-vaults-api
- baseURL: https://api.gauntlet.xyz
  baseurl_source: declared
  description: The Strategies API from Gauntlet — 1 operation(s) for strategies.
  name: Gauntlet Strategies API
  slug: gauntlet-strategies-api
artifact_total: 27
collections:
- collection_type: open
  name: Gauntlet Prices API
  slug: open-gauntlet-prices-api
- collection_type: open
  name: Gauntlet Prices System API
  slug: open-gauntlet-system-api
- collection_type: open
  name: Gauntlet Prices TVL API
  slug: open-gauntlet-tvl-api
- collection_type: open
  name: Gauntlet Prices Users API
  slug: open-gauntlet-users-api
- collection_type: open
  name: Gauntlet Prices Vaults API
  slug: open-gauntlet-vaults-api
common:
- group: design
  href: https://artifacts.apis.io/gauntlet/rules/gauntlet-rules.yml
  title: ''
  type: Spectral
  url: rules/gauntlet-rules.yml
- group: design
  href: https://artifacts.apis.io/gauntlet/json-ld/gauntlet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gauntlet-context.jsonld
- group: design
  href: https://artifacts.apis.io/gauntlet/vocabulary/gauntlet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gauntlet-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/gauntlet/a2a/gauntlet-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gauntlet-a2a.yml
- group: other
  href: https://artifacts.apis.io/gauntlet/hosts/gauntlet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gauntlet-hosts.yml
- group: build
  href: https://artifacts.apis.io/gauntlet/integrations/gauntlet-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gauntlet-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gauntlet/vendors/gauntlet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gauntlet-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gauntlet.xyz/resources/pricing-slashing-risks
- group: other
  href: https://artifacts.apis.io/gauntlet/capabilities/gauntlet-capability-edges.yml
  title: Gauntlet Business Capability Map
  type: X-CapabilityMap
  url: capabilities/gauntlet-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/gauntlet/overlays/gauntlet-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gauntlet-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.gauntlet.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gauntlet.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gauntlet.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gauntlet.xyz/api-reference/vaults/list-gauntlet-curated-vaults
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gauntlet.xyz/onboarding/quickstart
- group: start
  title: ''
  type: Quickstart
  url: https://docs.gauntlet.xyz/onboarding/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://docs.gauntlet.xyz/onboarding/sign-up
- group: operate
  title: ''
  type: Support
  url: https://docs.gauntlet.xyz/onboarding/support
- group: company
  title: ''
  type: Blog
  url: https://www.gauntlet.xyz/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Gauntlet-xyz
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gauntlet.xyz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gauntlet.xyz/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gauntlet.xyz/privacy-policy
- group: build
  href: https://artifacts.apis.io/gauntlet/packages/gauntlet-packages.yml
  title: ''
  type: Packages
  url: packages/gauntlet-packages.yml
- group: build
  href: https://artifacts.apis.io/gauntlet/packages/gauntlet-packages.yml
  title: ''
  type: SDKs
  url: packages/gauntlet-packages.yml
- group: auth
  href: https://artifacts.apis.io/gauntlet/authentication/gauntlet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gauntlet-authentication.yml
- group: operate
  href: https://artifacts.apis.io/gauntlet/rate-limits/gauntlet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gauntlet-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gauntlet/conventions/gauntlet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gauntlet-conventions.yml
- group: design
  href: https://artifacts.apis.io/gauntlet/errors/gauntlet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gauntlet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gauntlet/lifecycle/gauntlet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gauntlet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gauntlet/conformance/gauntlet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gauntlet-conformance.yml
- group: design
  href: https://artifacts.apis.io/gauntlet/data-model/gauntlet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gauntlet-data-model.yml
- group: agent
  href: https://artifacts.apis.io/gauntlet/llms/gauntlet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gauntlet-llms.txt
- group: agent
  href: https://artifacts.apis.io/gauntlet/mcp/gauntlet-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gauntlet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gauntlet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gauntlet/agentic-access/gauntlet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gauntlet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gauntlet/security/gauntlet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gauntlet-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.gauntlet.xyz/guides/concepts/security
- group: auth
  href: https://artifacts.apis.io/gauntlet/security/gauntlet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gauntlet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gauntlet/terms/gauntlet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gauntlet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gauntlet/privacy/gauntlet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gauntlet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gauntlet/eligibility/gauntlet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gauntlet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gauntlet/ai-preferences/gauntlet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gauntlet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gauntlet/data-license/gauntlet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gauntlet-data-license.yml
created: '2026-07-17'
description: 'Gauntlet (Gauntlet Networks, Inc.) is a crypto risk-management and yield-curation firm that runs agent-based economic simulations to optimize risk, incentives, and capital efficiency for DeFi protocols, and curates 80+ institutional-grade yield vaults across Aera, Morpho, Kamino, Drift, and Symbiotic. For developers it ships the Gauntlet Developer Kit: a public read-only REST API at api.gauntlet.xyz (v1) exposing vault metrics, user positions with PnL, wallet activity, TVL, and token prices, plus an official TypeScript SDK (@gauntlet-xyz/sdk) for on-chain deposits, withdrawals, and ERC-8021 attribution. Authentication is a partner-provisioned Bearer API key. Backed by Paradigm, Polychain, and Ribbit Capital.'
image: https://cdn.prod.website-files.com/648bdc0d4b8ce322f27da0af/68013f075b92cb9c2d2c6aef_gauntlet-thumbnail.png
json_schemas:
- name: ChainSyncStatus
  property_count: 5
  slug: gauntlet-chain-sync-status
- name: HealthResponse
  property_count: 3
  slug: gauntlet-health-response
- name: LatestPriceResponse
  property_count: 6
  slug: gauntlet-latest-price-response
- name: UserPositionsTimeseriesResponse
  property_count: 2
  slug: gauntlet-user-positions-timeseries-response
- name: VaultGroupTimeseriesResponse
  property_count: 2
  slug: gauntlet-vault-group-timeseries-response
- name: VaultTimeseriesResponse
  property_count: 2
  slug: gauntlet-vault-timeseries-response
jsonld:
- class_count: 52
  name: Gauntlet Context
  property_count: 93
  slug: gauntlet-context
layout: provider
modified: '2026-07-19'
name: Gauntlet
nav: Providers
network: true
overview: 'Gauntlet publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Prices API, System API, TVL API, and 3 more. Tagged areas include Company, Crypto Data, DeFi, Risk Management, and Yield.


  The Gauntlet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gauntlet''s developer surface includes pricing, documentation, API reference, getting-started guide, quickstart, signup flow, support, and 37 more developer resources.'
random_paper: 28
rate_limits:
- limit_count: 2
  name: Gauntlet Rate Limits
  slug: gauntlet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Gauntlet API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 5
  slug: gauntlet-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 58.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.65
  coverage:
    artifact_dirs: 41
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.4
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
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
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gauntlet/gauntlet-2026-07-25T215504.png
security:
- kind: authentication
  name: Gauntlet Authentication
  slug: gauntlet-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gauntlet Domain Security
  slug: gauntlet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gauntlet Vulnerability Disclosure
  slug: gauntlet-vulnerability-disclosure
  summary_line: disclosure policy published
skill_count: 3
skills:
- name: discover-and-compare-gauntlet-vaults
  slug: gauntlet-discover-vaults
  url: https://artifacts.apis.io/gauntlet/skills/gauntlet-discover-vaults.md
- name: gauntlet-sdk-context
  slug: gauntlet-sdk-context
  url: https://artifacts.apis.io/gauntlet/skills/gauntlet-sdk-context.md
- name: track-a-wallet-s-gauntlet-positions-and-returns
  slug: gauntlet-track-user-position
  url: https://artifacts.apis.io/gauntlet/skills/gauntlet-track-user-position.md
slug: gauntlet
tags:
- Company
- Crypto Data
- DeFi
- Risk Management
- Yield
- Vault
- Blockchain
- Web3
- Financial Modeling
website: https://www.gauntlet.xyz
---
