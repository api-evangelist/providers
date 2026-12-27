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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Enjin Agentic Access
  operation_count: 1
  slug: enjin-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: REST API for Enjin blockchain services, including accounts, tokens, and marketplace operations.
  name: Enjin Blockchain REST API
  slug: enjin-blockchain-rest-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: REST API for Enjin and Canary Relaychain and Matrixchain. Forked from Parity Technologies' Polkadot REST API.
  name: Enjin Openapi API
  slug: enjin-openapi-api
artifact_total: 14
common:
- group: auth
  href: https://artifacts.apis.io/enjin/authentication/enjin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enjin-authentication.yml
- group: design
  href: https://artifacts.apis.io/enjin/data-model/enjin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enjin-data-model.yml
- group: auth
  href: https://artifacts.apis.io/enjin/well-known/enjin-enj-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enjin-enj-security.txt
- group: agent
  href: https://artifacts.apis.io/enjin/agentic-access/enjin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/enjin-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/enjin/rules/enjin-rules.yml
  title: ''
  type: Spectral
  url: rules/enjin-rules.yml
- group: design
  href: https://artifacts.apis.io/enjin/json-ld/enjin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/enjin-context.jsonld
- group: design
  href: https://artifacts.apis.io/enjin/vocabulary/enjin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enjin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/enjin/conventions/enjin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/enjin-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://enj.in/security
- group: design
  href: https://artifacts.apis.io/enjin/errors/enjin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/enjin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/enjin/conformance/enjin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enjin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/enjin/well-known/enjin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enjin-security.txt
- group: auth
  href: https://artifacts.apis.io/enjin/well-known/enjin-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enjin-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/enjin/well-known/enjin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enjin-well-known.yml
- group: other
  href: https://artifacts.apis.io/enjin/hosts/enjin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/enjin-hosts.yml
- group: other
  href: https://artifacts.apis.io/enjin/vendors/enjin-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/enjin-vendors.yml
- group: build
  href: https://artifacts.apis.io/enjin/packages/enjin-packages.yml
  title: ''
  type: SDKs
  url: packages/enjin-packages.yml
- group: build
  href: https://artifacts.apis.io/enjin/packages/enjin-packages.yml
  title: ''
  type: Packages
  url: packages/enjin-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enjin.io/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.enjin.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enjin.io/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://enjin.io/blog-category/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://enjin.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://enjin.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.enjin.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.enjin.io/category/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.enjin.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enjin
- group: auth
  href: https://artifacts.apis.io/enjin/security/enjin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enjin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/enjin/security/enjin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enjin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enjin.io/
coverage:
  checked: '2026-12-21'
  detail: Documentation site renders via JavaScript, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://docs.enjin.io/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Enjin provides a unified blockchain platform that enables developers to create, manage, and integrate NFTs, tokens, and in‑game assets across multiple ecosystems. Their API suite offers wallet services, marketplace functionality, and tools for tokenomics, allowing seamless interaction with on‑chain data, smart contracts, and community features. Enjin’s solutions target gaming, metaverse, and decentralized applications, emphasizing scalability, security, and developer‑friendly documentation. The platform supports cross‑chain interoperability, robust analytics, and customizable user experiences, making it suitable for game developers, creators, and enterprises seeking to leverage blockchain technology for digital ownership and community engagement.
image: https://uploads-ssl.webflow.com/60f57c496975b84c29335fb7/614b6f6afbb59b64b3a4a207_Untitled%20design%20(1).png
json_schemas:
- name: AccountConvertResponse
  property_count: 6
  slug: enjin-account-convert-response
- name: BalanceInfoResponse
  property_count: 13
  slug: enjin-balance-info-response
- name: ParseResponse
  property_count: 8
  slug: enjin-parse-response
- name: RcBalanceInfoResponse
  property_count: 10
  slug: enjin-rc-balance-info-response
- name: RcStakingInfoResponse
  property_count: 6
  slug: enjin-rc-staking-info-response
- name: StakingInfoResponse
  property_count: 9
  slug: enjin-staking-info-response
jsonld:
- class_count: 38
  name: Enjin Context
  property_count: 94
  slug: enjin-context
layout: provider
modified: '2026-12-01'
name: Enjin
nav: Providers
network: true
overview: 'Enjin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Openapi API, and 1 more. Tagged areas include Company, Blockchain, Gaming, and NFT.


  The Enjin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Enjin''s developer surface includes authentication, support, changelog, engineering blog, API reference, getting-started guide, documentation, and 24 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Enjin API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 10
  slug: enjin-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.6
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.3
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 53.5
    discoverability: 60.7
    operational_transparency: 28.6
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Enjin Authentication
  slug: enjin-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Enjin Domain Security
  slug: enjin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Enjin Vulnerability Disclosure
  slug: enjin-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: enjin
tags:
- Company
- Blockchain
- Gaming
- NFT
website: https://enjin.io/
---
