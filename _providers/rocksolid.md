---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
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
  score: 30.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app-integration.rocksolid.network/api
  baseurl_source: declared
  description: Strategy allocation snapshots and periods
  name: RockSolid Allocations API
  slug: rocksolid-allocations-api
- baseURL: https://app-integration.rocksolid.network/api
  baseurl_source: declared
  description: APR and TVL calculations
  name: RockSolid Performance API
  slug: rocksolid-performance-api
- baseURL: https://app-integration.rocksolid.network/api
  baseurl_source: declared
  description: Vault catalogue, metadata and performance
  name: RockSolid Vaults API
  slug: rocksolid-vaults-api
artifact_total: 10
collections:
- collection_type: open
  name: RockSolid Vaults Allocations API
  slug: open-rocksolid-allocations-api
- collection_type: open
  name: RockSolid Vaults Allocations Performance API
  slug: open-rocksolid-performance-api
- collection_type: open
  name: RockSolid Allocations Vaults API
  slug: open-rocksolid-vaults-api
common:
- group: other
  href: https://artifacts.apis.io/rocksolid/capabilities/rocksolid-capability-edges.yml
  title: RockSolid Business Capability Map
  type: CapabilityMap
  url: capabilities/rocksolid-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.rocksolid.network/rss/
- group: company
  title: ''
  type: Website
  url: https://rocksolid.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rocksolid.network
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rocksolid.network
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rocksolid.network/integration/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rocksolid.network/integration/onboarding-guide
- group: company
  title: ''
  type: Blog
  url: https://blog.rocksolid.network
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rocksolid-network
- group: operate
  title: ''
  type: Support
  url: https://rocksolid.network/contact#contact-form
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rocksolid.network/terms#tos
- group: start
  title: ''
  type: SignUp
  url: https://app.rocksolid.network
- group: auth
  href: https://artifacts.apis.io/rocksolid/authentication/rocksolid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rocksolid-authentication.yml
- group: design
  href: https://artifacts.apis.io/rocksolid/errors/rocksolid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rocksolid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rocksolid/lifecycle/rocksolid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rocksolid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rocksolid/conventions/rocksolid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rocksolid-conventions.yml
- group: design
  href: https://artifacts.apis.io/rocksolid/conformance/rocksolid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rocksolid-conformance.yml
- group: design
  href: https://artifacts.apis.io/rocksolid/data-model/rocksolid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rocksolid-data-model.yml
- group: agent
  href: https://artifacts.apis.io/rocksolid/mcp/rocksolid-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rocksolid-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rocksolid/llms/rocksolid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rocksolid-llms.txt
- group: other
  href: https://artifacts.apis.io/rocksolid/overlays/rocksolid-vaults-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rocksolid-vaults-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/rocksolid/security/rocksolid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocksolid-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rocksolid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/rocksolid/terms/rocksolid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rocksolid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rocksolid/eligibility/rocksolid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rocksolid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rocksolid/ai-preferences/rocksolid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rocksolid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rocksolid/data-license/rocksolid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rocksolid-data-license.yml
created: '2026-07-17'
description: RockSolid (rocksolid.network) is a DeFi platform offering actively managed, institutional-grade liquid vaults. It lets institutions, protocols and projects launch tailored, white-label vault products that give their communities streamlined access to higher yields and DeFi strategies typically reserved for large investors, sourcing yield from protocols such as Uniswap, Aave, Morpho and Yearn. Vaults are built on the ERC-7540 Asynchronous Tokenized Vault standard (Lagoon Finance implementation) and are audited. RockSolid publishes a public, read-only REST Vaults API that exposes vault metadata, curators, rewards, latest performance (NAV, APR/APY, TVL), strategy allocation snapshots by period, and calculated APR/TVL — plus smart-contract integration docs for on-chain deposit/redeem. Added to the API Evangelist network as a portfolio company of Kindred Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rocksolid.png
layout: provider
modified: '2026-10-06'
name: RockSolid
nav: Providers
network: true
overview: 'RockSolid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Allocations API, Performance API, and Vaults API. Tagged areas include Company, DeFi, Decentralized Finance, Liquid Vaults, and Yield.


  The RockSolid catalog on APIs.io includes 1 Spectral governance ruleset.


  RockSolid''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 20 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: RockSolid API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: rocksolid-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 40.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.88
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 56.9
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 40.9
  provenance:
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
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rocksolid/rocksolid-2026-09-02T154045.png
security:
- kind: authentication
  name: RockSolid Authentication
  slug: rocksolid-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: RockSolid Domain Security
  slug: rocksolid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Discover RockSolid vaults and their yield
  slug: rocksolid-discover-vaults-and-yield
  url: https://artifacts.apis.io/rocksolid/skills/rocksolid-discover-vaults-and-yield.md
slug: rocksolid
tags:
- Company
- DeFi
- Decentralized Finance
- Liquid Vaults
- Yield
- Staking
- Web3
- Blockchain
website: https://rocksolid.network/
---
