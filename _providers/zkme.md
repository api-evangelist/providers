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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: zkMe Agentic Access
  operation_count: 14
  slug: zkme-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://agw.zk.me
  baseurl_source: declared
  description: Access-token issuance for SDK integration
  name: zkMe Auth API
  slug: zkme-auth-api
- baseURL: https://agw.zk.me
  baseurl_source: declared
  description: Know-Your-Transaction wallet-address and transaction risk screening
  name: zkMe KYT API
  slug: zkme-kyt-api
- baseURL: https://agw.zk.me
  baseurl_source: declared
  description: Business entity and UBO verification status
  name: zkMe zkKYB API
  slug: zkme-zkkyb-api
- baseURL: https://agw.zk.me
  baseurl_source: declared
  description: Customer identity verification results and proofs
  name: zkMe zkKYC API
  slug: zkme-zkkyc-api
- baseURL: https://agw.zk.me
  baseurl_source: declared
  description: Open banking / accredited-investor (proof of accreditation)
  name: zkMe zkOBS API
  slug: zkme-zkobs-api
artifact_total: 19
collections:
- collection_type: open
  name: zkMe Protocol Auth API
  slug: open-zkme-auth-api
- collection_type: open
  name: zkMe Protocol Auth KYT API
  slug: open-zkme-kyt-api
- collection_type: open
  name: zkMe Protocol Auth zkKYB API
  slug: open-zkme-zkkyb-api
- collection_type: open
  name: zkMe Protocol Auth zkKYC API
  slug: open-zkme-zkkyc-api
- collection_type: open
  name: zkMe Protocol Auth zkOBS API
  slug: open-zkme-zkobs-api
common:
- group: operate
  href: https://artifacts.apis.io/zkme/rate-limits/zkme-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zkme-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.zk.me/rss/
- group: agent
  href: https://artifacts.apis.io/zkme/mcp/zkme-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zkme-mcp.yml
- group: other
  href: https://artifacts.apis.io/zkme/overlays/zkme-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zkme-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zkme/agentic-access/zkme-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zkme-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zkme/security/zkme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zkme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zk.me
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zk.me
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zk.me/hub/start/onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zk.me/hub/start/onboarding/integration/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zk.me/hub/start/onboarding
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zkMeLabs
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.zk.me
- group: operate
  title: ''
  type: Support
  url: https://docs.zk.me
- group: build
  href: https://artifacts.apis.io/zkme/packages/zkme-packages.yml
  title: ''
  type: Packages
  url: packages/zkme-packages.yml
- group: build
  href: https://artifacts.apis.io/zkme/packages/zkme-packages.yml
  title: ''
  type: SDKs
  url: packages/zkme-packages.yml
- group: design
  href: https://artifacts.apis.io/zkme/components/zkme-components.yml
  title: ''
  type: Components
  url: components/zkme-components.yml
- group: agent
  href: https://artifacts.apis.io/zkme/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zkme/llms/zkme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zkme-llms.txt
- group: auth
  href: https://artifacts.apis.io/zkme/security/zkme-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zkme-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.zk.me/hub/explore/bounty
created: '2026-07-17'
description: zkMe is a decentralized identity network delivering privacy-preserving compliance for Web3. Using zero-knowledge proofs, self-sovereign identity (SSI) wallets, DID methods and soulbound tokens, zkMe lets applications verify their users and businesses without ever handling raw personal data. Its product suite spans zkKYC (customer identity with sanction, age, citizenship, location and uniqueness/anti-Sybil proofs), zkKYB (business entity and UBO verification), zkOBS (open-banking proof of accredited investor and proof of address), and KYT (on-chain wallet-address and transaction risk screening). Verification runs client-side through embeddable JavaScript and mobile widgets; integrators then query outcomes through the zkMe Open API on agw.zk.me using an AppID + API key pair. zkMe also publishes zkTLS verifier SDKs, DID registry/resolver tooling and smart contracts through its zkMeLabs GitHub org.
image: https://zk.me/favicon.ico
layout: provider
modified: '2026-10-06'
name: zkMe
nav: Providers
network: true
overview: 'zkMe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, KYT API, zkKYB API, and 2 more. Tagged areas include Company, Web3, Identity, KYC, and KYB.


  The zkMe catalog on APIs.io includes 1 Spectral governance ruleset.


  zkMe''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, and 16 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 1
  name: zkMe Rate Limits
  slug: zkme-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: zkMe API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 1
  slug: zkme-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.38
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 12.9
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zkme/zkme-2026-09-02T171816.png
security:
- kind: authentication
  name: zkMe Authentication
  slug: zkme-authentication
  summary_line: apiKey/bearerToken · 2 schemes
- kind: domain-security
  name: zkMe Domain Security
  slug: zkme-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: zkMe Vulnerability Disclosure
  slug: zkme-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Check a business zkKYB verification status
  slug: zkme-check-business-status
  url: https://artifacts.apis.io/zkme/skills/zkme-check-business-status.md
- name: Screen a wallet address for risk (KYT)
  slug: zkme-screen-address-risk
  url: https://artifacts.apis.io/zkme/skills/zkme-screen-address-risk.md
- name: Check a user's zkKYC status
  slug: zkme-verify-user-kyc
  url: https://artifacts.apis.io/zkme/skills/zkme-verify-user-kyc.md
slug: zkme
tags:
- Company
- Web3
- Identity
- KYC
- KYB
- Compliance
- Zero Knowledge
- Decentralized Identity
- Anti-Sybil
- Transaction Monitoring
website: https://zk.me
---
