---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: OpenZeppelin Agentic Access
  operation_count: 43
  slug: openzeppelin-agentic-access
  summary_line: 43 operations · 22 acting
api_count: 1
apis:
- description: OpenZeppelin Monitor is an open-source blockchain monitoring service that watches for specific on-chain activities and triggers notifications based on configurable conditions. It supports real-time mo
  name: OpenZeppelin Monitor API
  slug: openzeppelin-monitor-api
- description: The OpenZeppelin Contracts library provides a comprehensive collection of modular, reusable, and secure Solidity smart contracts for building decentralized applications. The API reference covers ERC t
  name: OpenZeppelin Contracts API Reference
  slug: openzeppelin-contracts-api-reference
- baseURL: https://defender-api.openzeppelin.com/v2
  baseurl_source: declared
  description: Health is responsible for showing the health of the relayers.
  name: OpenZeppelin Health API
  slug: openzeppelin-health-api
- baseURL: https://defender-api.openzeppelin.com/v2
  baseurl_source: declared
  description: Metrics are responsible for showing the metrics related to the relayers.
  name: OpenZeppelin Metrics API
  slug: openzeppelin-metrics-api
- baseURL: https://defender-api.openzeppelin.com/v2
  baseurl_source: declared
  description: Networks represent blockchain network configurations including RPC endpoints and network-specific settings.
  name: OpenZeppelin Networks API
  slug: openzeppelin-networks-api
- baseURL: https://defender-api.openzeppelin.com/v2
  baseurl_source: declared
  description: Notifications are responsible for showing the notifications related to the relayers.
  name: OpenZeppelin Notifications API
  slug: openzeppelin-notifications-api
- baseURL: https://defender-api.openzeppelin.com/v2
  baseurl_source: declared
  description: Plugins are TypeScript functions that can be used to extend the OpenZeppelin Relayer API functionality.
  name: OpenZeppelin Plugins API
  slug: openzeppelin-plugins-api
- baseURL: https://defender-api.openzeppelin.com/v2
  baseurl_source: declared
  description: Relayers are the core components of the OpenZeppelin Relayer API. They are responsible for executing transactions on behalf of users and providing a secure and reliable way to interact with the blockc
  name: OpenZeppelin Relayers API
  slug: openzeppelin-relayers-api
- baseURL: https://defender-api.openzeppelin.com/v2
  baseurl_source: declared
  description: Signers are responsible for signing the transactions related to the relayers.
  name: OpenZeppelin Signers API
  slug: openzeppelin-signers-api
artifact_total: 31
collections:
- collection_type: open
  name: OpenZeppelin Relayer Health API
  slug: open-openzeppelin-health-api
- collection_type: open
  name: OpenZeppelin Relayer Health Metrics API
  slug: open-openzeppelin-metrics-api
- collection_type: open
  name: OpenZeppelin Relayer Health Networks API
  slug: open-openzeppelin-networks-api
- collection_type: open
  name: OpenZeppelin Relayer Health Notifications API
  slug: open-openzeppelin-notifications-api
- collection_type: open
  name: OpenZeppelin Relayer Health Plugins API
  slug: open-openzeppelin-plugins-api
- collection_type: open
  name: OpenZeppelin Relayer Health Relayers API
  slug: open-openzeppelin-relayers-api
- collection_type: open
  name: OpenZeppelin Relayer Health Signers API
  slug: open-openzeppelin-signers-api
common:
- group: other
  href: https://artifacts.apis.io/openzeppelin/capabilities/openzeppelin-capability-edges.yml
  title: OpenZeppelin Business Capability Map
  type: CapabilityMap
  url: capabilities/openzeppelin-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/openzeppelin/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/openzeppelin/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openzeppelin/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/OpenZeppelin/openzeppelin-monitor/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/OpenZeppelin/openzeppelin-monitor/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/OpenZeppelin/openzeppelin-monitor/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/OpenZeppelin/openzeppelin-monitor/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/OpenZeppelin/openzeppelin-monitor/blob/main/CONTRIBUTING.md
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/OpenZeppelin/openzeppelin-monitor/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/openzeppelin/agentic-access/openzeppelin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openzeppelin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openzeppelin/security/openzeppelin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openzeppelin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openzeppelin/security/openzeppelin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openzeppelin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openzeppelin/authentication/openzeppelin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openzeppelin-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.openzeppelin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openzeppelin.com/
- group: operate
  title: ''
  type: Forums
  url: https://forum.openzeppelin.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/OpenZeppelin
- group: company
  title: ''
  type: Blog
  url: https://www.openzeppelin.com/blog
- group: company
  title: ''
  type: News
  url: https://www.openzeppelin.com/news
- group: operate
  title: ''
  type: OpenSourceStack
  url: https://www.openzeppelin.com/open-source-stack
- group: auth
  title: ''
  type: Security
  url: https://www.openzeppelin.com/security-audits
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/OpenZeppelin
- group: operate
  title: ''
  type: Discord
  url: https://discord.openzeppelin.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openzeppelin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openzeppelin.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openzeppelin.com/privacy
- group: operate
  title: ''
  type: Status
  url: https://status.openzeppelin.com/
- group: start
  title: ''
  type: Signup
  url: https://defender.openzeppelin.com/
- group: commercial
  href: https://artifacts.apis.io/openzeppelin/terms/openzeppelin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openzeppelin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openzeppelin/privacy/openzeppelin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openzeppelin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openzeppelin/compliance/openzeppelin-compliance.yml
  title: ''
  type: Attestations
  url: compliance/openzeppelin-compliance.yml
- group: other
  href: https://artifacts.apis.io/openzeppelin/eligibility/openzeppelin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openzeppelin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openzeppelin/ai-preferences/openzeppelin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openzeppelin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openzeppelin/data-license/openzeppelin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openzeppelin-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openzeppelin/openzeppelin-skills
created: '2026-06-13'
description: OpenZeppelin is a Web3 security platform providing tools for secure smart contract development, deployment, monitoring, and automation. The platform includes OpenZeppelin Contracts (battle-tested Solidity libraries), Defender (a developer security platform for auditing, deploying, and operating blockchain applications), the open-source OpenZeppelin Relayer for transaction relay infrastructure across EVM, Solana, and Stellar networks, and OpenZeppelin Monitor for real-time on-chain activity detection and alerting. Defender is sunsetting on July 1, 2026, with users migrating to the open-source Relayer and Monitor projects.
examples:
- key_count: 4
  name: Create Relayer
  slug: create-relayer
- key_count: 4
  name: Health Check
  slug: health-check
- key_count: 4
  name: Send Transaction
  slug: send-transaction
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://www.openzeppelin.com/hubfs/openzeppelin-logo.png
json_schemas:
- name: NotificationResponse
  property_count: 6
  slug: notification
- name: RelayerResponse
  property_count: 12
  slug: relayer
- name: TransactionResponse
  property_count: 18
  slug: transaction
jsonld:
- class_count: 47
  name: Openzeppelin Context
  property_count: 2
  slug: openzeppelin
layout: provider
modified: '2026-06-13'
name: OpenZeppelin
nav: Providers
network: true
overview: 'OpenZeppelin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Health API, Metrics API, Networks API, and 6 more. Tagged areas include Web3, Smart Contracts, Blockchain, Security, and Ethereum.


  The OpenZeppelin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenZeppelin''s developer surface includes authentication, documentation, GitHub presence, engineering blog, product news, status page, signup flow, and 29 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 25
rate_limits:
- limit_count: 5
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenZeppelin — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: openzeppelin-jsonschema-spectral-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: base
      contribution: 4.91
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.46
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 9.8
    contract_quality: 60.1
    developer_ergonomics: 57.4
    discoverability: 66.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openzeppelin/openzeppelin-2026-06-20T191058.png
security:
- kind: authentication
  name: OpenZeppelin Authentication
  slug: openzeppelin-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenZeppelin Domain Security
  slug: openzeppelin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: OpenZeppelin Trust Center
  slug: openzeppelin-trust-center
  summary_line: SOC 2, ISO 27001
slug: openzeppelin
tags:
- Web3
- Smart Contracts
- Blockchain
- Security
- Ethereum
- DeFi
- Solidity
- Relayer
- Monitoring
- Auditing
website: https://www.openzeppelin.com/
---
