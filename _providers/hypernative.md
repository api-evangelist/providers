---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Hypernative REST API exposes the platform's monitoring, detection, screening and automated-response surface — including Screener address reputation (/assets/reputation/addresses), asset and watchl
  name: Hypernative API
  slug: hypernative-api
artifact_total: 6
asyncapis:
- description: ''
  name: Hypernative Webhooks
  slug: hypernative-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/hypernative/rate-limits/hypernative-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hypernative-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/hypernative/security/hypernative-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypernative-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hypernative.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hypernative.xyz/
- group: company
  title: ''
  type: Blog
  url: https://www.hypernative.io/insights/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hypernative.io/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.hypernative.xyz/login
- group: operate
  title: ''
  type: Support
  url: https://www.hypernative.io/book-a-demo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hypernative-Labs
- group: agent
  href: https://artifacts.apis.io/hypernative/llms/hypernative-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypernative-llms.txt
- group: operate
  href: https://artifacts.apis.io/hypernative/lifecycle/hypernative-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/hypernative-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hypernative/lifecycle/hypernative-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hypernative-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hypernative/asyncapi/hypernative-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hypernative-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hypernative/conformance/hypernative-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hypernative-conformance.yml
- group: build
  href: https://artifacts.apis.io/hypernative/packages/hypernative-packages.yml
  title: ''
  type: Packages
  url: packages/hypernative-packages.yml
- group: commercial
  href: https://artifacts.apis.io/hypernative/plans/hypernative-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypernative-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hypernative/privacy/hypernative-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hypernative-privacy-policy.yml
created: '2026-08-22'
description: Hypernative is an institutional-grade Web3 and onchain security platform that detects and prevents blockchain threats before they cause damage. It combines real-time monitoring, machine-learning detection, simulation and graph-based analysis across 70+ chains with automated onchain response, covering over 300 risk types including smart contract exploits, bridge incidents, frontend compromises, private key theft, market manipulation and governance attacks. The platform is delivered as five products — the Hypernative Platform (onchain monitoring and automated response), Guardian / Transaction Guard (pre-signature transaction simulation and policy enforcement), Screener (cross-chain address reputation and risk scoring), Wallet Protect (end-user wallet threat prevention), and Fraud Prevention — and integrates into customer operations through UI, REST API, SDK and webhook paths served from api.hypernative.xyz. Hypernative reports securing $100B+ in onchain assets for 250+ customers
  including chains, protocols, exchanges, custodians, asset managers, stablecoin issuers and financial institutions.
image: https://www.hypernative.io/favicon.ico
layout: provider
modified: '2026-08-22'
name: Hypernative
nav: Providers
network: true
overview: 'Hypernative is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Blockchain, Web3, and Threat Detection.


  The Hypernative catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Hypernative''s developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
plans:
- name: Hypernative Plans Pricing
  plan_count: 0
  slug: hypernative-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Hypernative Rate Limits
  slug: hypernative-rate-limits
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 31.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.38
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 31.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hypernative/hypernative-2026-09-02T145811.png
security:
- kind: authentication
  name: Hypernative Authentication
  slug: hypernative-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hypernative Domain Security
  slug: hypernative-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hypernative
tags:
- Company
- Security
- Blockchain
- Web3
- Threat Detection
- Risk Management
- Compliance
- Fraud Prevention
- Monitoring
- Cryptocurrency
website: https://www.hypernative.io/
---
