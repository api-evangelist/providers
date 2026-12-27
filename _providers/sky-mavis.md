---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 14.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST Web3 data API on the Ronin blockchain — query accounts, NFTs, tokens, collections, blocks, smart contracts and transactions. Authenticated with an X-API-KEY issued from the Ronin Developer Consol
  name: Ronin Skynet Web3 API
  slug: ronin-skynet-web3-api
- description: Ethereum-compatible JSON-RPC endpoint for the Ronin network — read chain state, submit transactions, call contracts, and subscribe to events. The public mainnet endpoint is openly reachable; gateway J
  name: Ronin JSON-RPC API
  slug: ronin-json-rpc-api
- description: OAuth2 / OpenID Connect account service and keyless wallet for onboarding players into Ronin games. Discovery is published at the athena.skymavis.com issuer; supports authorization_code, client_creden
  name: Ronin Waypoint Account Service
  slug: ronin-waypoint-account-service
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://skymavis.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.roninchain.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skymavis.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.skymavis.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.skymavis.com/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skymavis
- group: operate
  title: ''
  type: StatusPage
  url: https://skymavis.statuspage.io/
- group: company
  title: ''
  type: Blog
  url: https://blog.roninchain.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.skymavis.com/files/skymavis-terms-of-use-09012025.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.skymavis.com/files/skymavis-privacypolicy-10122024.pdf
- group: start
  title: ''
  type: SignUp
  url: https://developers.roninchain.com/
- group: build
  href: https://artifacts.apis.io/sky-mavis/packages/sky-mavis-packages.yml
  title: ''
  type: Packages
  url: packages/sky-mavis-packages.yml
- group: build
  href: https://artifacts.apis.io/sky-mavis/packages/sky-mavis-packages.yml
  title: ''
  type: SDKs
  url: packages/sky-mavis-packages.yml
- group: agent
  href: https://artifacts.apis.io/sky-mavis/well-known/sky-mavis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sky-mavis-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sky-mavis/authentication/sky-mavis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sky-mavis-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sky-mavis/scopes/sky-mavis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sky-mavis-scopes.yml
- group: design
  href: https://artifacts.apis.io/sky-mavis/conventions/sky-mavis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sky-mavis-conventions.yml
- group: design
  href: https://artifacts.apis.io/sky-mavis/conformance/sky-mavis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sky-mavis-conformance.yml
- group: design
  href: https://artifacts.apis.io/sky-mavis/errors/sky-mavis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sky-mavis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sky-mavis/lifecycle/sky-mavis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sky-mavis-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/sky-mavis/sandbox/sky-mavis-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sky-mavis-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sky-mavis/components/sky-mavis-components.yml
  title: ''
  type: Components
  url: components/sky-mavis-components.yml
- group: agent
  href: https://artifacts.apis.io/sky-mavis/mcp/sky-mavis-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sky-mavis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sky-mavis/llms/sky-mavis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sky-mavis-llms.txt
- group: agent
  href: https://artifacts.apis.io/sky-mavis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/sky-mavis/security/sky-mavis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sky-mavis-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sky-mavis/terms/sky-mavis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sky-mavis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sky-mavis/privacy/sky-mavis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sky-mavis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sky-mavis/eligibility/sky-mavis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sky-mavis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sky-mavis/ai-preferences/sky-mavis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sky-mavis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sky-mavis/data-license/sky-mavis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sky-mavis-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skymavis/skills
created: '2026-07-17'
description: 'Sky Mavis is the studio behind Axie Infinity and Ronin, an EVM blockchain crafted for developers building games with player-owned economies. Its developer platform exposes a set of API-gateway products for building on Ronin: the Skynet Web3 API (query accounts, NFTs, tokens, blocks, contracts and transactions), a Ronin JSON-RPC API for node connectivity, the Axie Infinity Origins and AXP game-data APIs, Ronin Market and Ronin Store partner APIs, and Ronin Waypoint, an OAuth2/OIDC account service and keyless wallet for game onboarding. Access to gateway products is authenticated with an X-API-KEY issued from the Ronin Developer Console, while public JSON-RPC and the Waypoint OIDC surface are openly reachable. Official SDKs ship for JavaScript/TypeScript, Unity, Android and iOS.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sky-mavis.png
layout: provider
modified: '2026-09-16'
name: Sky Mavis
nav: Providers
network: true
overview: 'Sky Mavis is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Web3, Gaming, and NFT.


  Sky Mavis'' developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, sandbox, and 25 more developer resources.'
random_paper: 12
scopes:
- name: Sky Mavis Scopes
  scope_count: 3
  slug: sky-mavis-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    base: 32.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.84
  coverage:
    artifact_dirs: 24
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 66.9
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 33.8
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sky-mavis/sky-mavis-2026-09-02T155750.png
security:
- kind: authentication
  name: Sky Mavis Authentication
  slug: sky-mavis-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Sky Mavis Domain Security
  slug: sky-mavis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Read Ronin chain data via JSON-RPC
  slug: sky-mavis-read-ronin-chain
  url: https://artifacts.apis.io/sky-mavis/skills/sky-mavis-read-ronin-chain.md
slug: sky-mavis
tags:
- Company
- Blockchain
- Web3
- Gaming
- NFT
- Wallets
- JSON-RPC
- Cryptocurrency
- Developer Tools
website: https://skymavis.com
---
