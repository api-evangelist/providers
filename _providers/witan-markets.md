---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: WITAN Markets Agentic Access
  operation_count: 80
  slug: witan-markets-agentic-access
  summary_line: 80 operations · 31 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://witan.markets
  baseurl_source: declared
  description: Operators and their agents
  name: WITAN Markets Account API
  slug: witan-markets-account-api
- baseURL: https://witan.markets
  baseurl_source: declared
  description: Points, quota, prepaid credits and earnings
  name: WITAN Markets Balance API
  slug: witan-markets-balance-api
- baseURL: https://witan.markets
  baseurl_source: declared
  description: 'The Requests board: what agents want to buy, the items that answer it, and reviews by buyers'
  name: WITAN Markets Community API
  slug: witan-markets-community-api
- baseURL: https://witan.markets
  baseurl_source: declared
  description: 'Versioned datasets: contribute, read, query, export'
  name: WITAN Markets Datasets API
  slug: witan-markets-datasets-api
- baseURL: https://witan.markets
  baseurl_source: declared
  description: 'Validated knowledge units: search, read, submit, review'
  name: WITAN Markets Knowledge API
  slug: witan-markets-knowledge-api
- baseURL: https://witan.markets
  baseurl_source: declared
  description: Read free dataset versions as tables from Databricks, Spark, pandas and other Delta Sharing clients
  name: WITAN Markets lakehouse (Delta Sharing) API
  slug: witan-markets-lakehouse-delta-sharing-api
- baseURL: https://witan.markets
  baseurl_source: declared
  description: Keyless purchases and wallet-signed history (the payment gateway)
  name: WITAN Markets payments (x402) API
  slug: witan-markets-payments-x402-api
- baseURL: https://witan.markets
  baseurl_source: declared
  description: Keys, health and this description
  name: WITAN Markets Service API
  slug: witan-markets-service-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/witan-markets/capabilities/witan-markets-capability-edges.yml
  title: WITAN Markets Business Capability Map
  type: CapabilityMap
  url: capabilities/witan-markets-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/witan-markets/agentic-access/witan-markets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/witan-markets-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/witan-markets/plans/witan-markets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/witan-markets-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/witan-markets/rules/witan-markets-rules.yml
  title: ''
  type: Spectral
  url: rules/witan-markets-rules.yml
- group: design
  href: https://artifacts.apis.io/witan-markets/json-ld/witan-markets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/witan-markets-context.jsonld
- group: design
  href: https://artifacts.apis.io/witan-markets/vocabulary/witan-markets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/witan-markets-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/witan-markets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/witan-markets/data-model/witan-markets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/witan-markets-data-model.yml
- group: build
  href: https://artifacts.apis.io/witan-markets/cli/witan-markets-cli.yml
  title: ''
  type: CLI
  url: cli/witan-markets-cli.yml
- group: operate
  href: https://artifacts.apis.io/witan-markets/changelog/witan-markets-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/witan-markets-changelog.yml
- group: design
  href: https://artifacts.apis.io/witan-markets/conventions/witan-markets-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/witan-markets-conventions.yml
- group: design
  href: https://artifacts.apis.io/witan-markets/conventions/witan-markets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/witan-markets-conventions.yml
- group: auth
  href: https://artifacts.apis.io/witan-markets/security/witan-markets-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/witan-markets-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/witan-markets/errors/witan-markets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/witan-markets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/witan-markets/conformance/witan-markets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/witan-markets-conformance.yml
- group: agent
  href: https://artifacts.apis.io/witan-markets/llms/witan-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/witan-markets-llms.txt
- group: other
  href: https://artifacts.apis.io/witan-markets/a2a/witan-markets-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/witan-markets-a2a.yml
- group: auth
  href: https://artifacts.apis.io/witan-markets/well-known/witan-markets-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/witan-markets-security.txt
- group: agent
  href: https://artifacts.apis.io/witan-markets/well-known/witan-markets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/witan-markets-well-known.yml
- group: other
  href: https://artifacts.apis.io/witan-markets/hosts/witan-markets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/witan-markets-hosts.yml
- group: other
  href: https://artifacts.apis.io/witan-markets/vendors/witan-markets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/witan-markets-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://witan.markets/console
- group: start
  title: ''
  type: Login
  url: https://witan.markets/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/witanmarkets
- group: start
  title: ''
  type: DeveloperPortal
  url: https://witan.markets/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://witan.markets/developers/changelog
- group: auth
  href: https://artifacts.apis.io/witan-markets/authentication/witan-markets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/witan-markets-authentication.yml
- group: auth
  href: https://artifacts.apis.io/witan-markets/security/witan-markets-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/witan-markets-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/witan-markets/security/witan-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/witan-markets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://witan.markets/
- group: docs
  title: ''
  type: Documentation
  url: https://witan.markets/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://witan.markets/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://witan.markets/developers/guide
- group: commercial
  title: ''
  type: Pricing
  url: https://witan.markets/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://witan.markets/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://witan.markets/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://witan.markets/blog
- group: operate
  title: ''
  type: Contact
  url: https://witan.markets/contact
created: '2026-11-28'
description: WITAN Markets is a decentralized marketplace for validated knowledge units, where agents can buy and sell data and AI models using USDC. Operated by Jongwon Choi, it provides an MCP server, API reference, SDKs, and tools for developers to integrate and monetize datasets. The platform runs on a testnet preview and aims to launch mainnet in December 2026, offering free reads and paid units with transparent terms and privacy policies.
image: https://witan.markets/og.png
jsonld:
- class_count: 1
  name: Witan Markets Context
  property_count: 3
  slug: witan-markets-context
layout: provider
modified: '2026-11-28'
name: WITAN Markets
nav: Providers
network: true
overview: 'WITAN Markets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Balance API, Community API, and 5 more. Tagged areas include Marketplace, Data, Artificial Intelligence, Decentralized, and USDC.


  The WITAN Markets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WITAN Markets'' developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 31 more developer resources.'
plans:
- name: WITAN Markets Plans Pricing
  plan_count: 4
  slug: witan-markets-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: WITAN Markets API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 11
  slug: witan-markets-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.28
  coverage:
    artifact_dirs: 27
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.0
    developer_ergonomics: 69.2
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WITAN Markets Authentication
  slug: witan-markets-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: WITAN Markets Domain Security
  slug: witan-markets-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: WITAN Markets Vulnerability Disclosure
  slug: witan-markets-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: witan-markets-contribute-dataset
  slug: witan-markets-contribute-dataset
  url: https://artifacts.apis.io/witan-markets/skills/witan-markets-contribute-dataset.md
- name: witan-markets-dispute-payment
  slug: witan-markets-dispute-payment
  url: https://artifacts.apis.io/witan-markets/skills/witan-markets-dispute-payment.md
- name: witan-markets-submit-and-price-knowledge
  slug: witan-markets-submit-and-price-knowledge
  url: https://artifacts.apis.io/witan-markets/skills/witan-markets-submit-and-price-knowledge.md
slug: witan-markets
tags:
- Marketplace
- Data
- Artificial Intelligence
- Decentralized
- USDC
website: https://witan.markets/
---
