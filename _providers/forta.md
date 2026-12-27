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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Forta GraphQL API exposes the network's alerts and blockchain project threat-intelligence data. A single GraphQL endpoint accepts POST queries authenticated with a Bearer API key; the primary root
  name: Forta GraphQL API
  slug: forta-graphql-api
artifact_total: 4
asyncapis:
- description: ''
  name: Forta Webhooks
  slug: forta-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/forta/security/forta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forta.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.forta.network/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.forta.network/en/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.forta.network/en/latest/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.forta.network/en/latest/forta-quickstart/
- group: company
  title: ''
  type: Blog
  url: https://www.forta.org/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forta-network
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/KACdTEutQq
- group: start
  title: ''
  type: SignUp
  url: https://app.forta.network/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forta.org/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forta.org/privacy-policy
- group: auth
  href: https://artifacts.apis.io/forta/authentication/forta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forta-authentication.yml
- group: build
  href: https://artifacts.apis.io/forta/packages/forta-packages.yml
  title: ''
  type: Packages
  url: packages/forta-packages.yml
- group: build
  href: https://artifacts.apis.io/forta/packages/forta-packages.yml
  title: ''
  type: SDKs
  url: packages/forta-packages.yml
- group: build
  href: https://artifacts.apis.io/forta/cli/forta-cli.yml
  title: ''
  type: CLI
  url: cli/forta-cli.yml
- group: other
  href: https://artifacts.apis.io/forta/grpc/forta-agent.proto
  title: ''
  type: Protobuf
  url: grpc/forta-agent.proto
- group: design
  href: https://artifacts.apis.io/forta/conventions/forta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/forta-conventions.yml
- group: design
  href: https://artifacts.apis.io/forta/data-model/forta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forta-data-model.yml
- group: design
  href: https://artifacts.apis.io/forta/conformance/forta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forta-conformance.yml
- group: start
  href: https://artifacts.apis.io/forta/sandbox/forta-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/forta-sandbox.yml
- group: design
  href: https://artifacts.apis.io/forta/asyncapi/forta-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/forta-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/forta/llms/forta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forta-llms.txt
- group: commercial
  href: https://artifacts.apis.io/forta/terms/forta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forta/privacy/forta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/forta/eligibility/forta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forta-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/forta/ai-preferences/forta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/forta-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/forta-network/forta-risk-skills
created: '2026-07-17'
description: Forta is a decentralized, real-time detection network for monitoring the security and operational health of Web3 systems. Spun out of OpenZeppelin and backed by a16z crypto, Forta runs thousands of community-built detection bots across independent scan nodes that inspect every transaction and block on chains such as Ethereum, Polygon, BNB Chain, Avalanche, Arbitrum and Optimism, emitting alerts that DeFi protocols and security teams subscribe to via email, Slack, Telegram, Discord and webhooks. Developers query alerts and threat intelligence through a GraphQL API, build and deploy detection bots with the Forta Bot SDK and CLI (JavaScript/TypeScript and Python), and the Forta Firewall product uses the Forta Chain (a Layer 3 network) to block smart-contract exploits before they execute.
image: https://avatars.githubusercontent.com/u/87823599?v=4
layout: provider
modified: '2026-07-19'
name: Forta
nav: Providers
network: true
overview: 'Forta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Blockchain, Web3, and Monitoring.


  The Forta catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Forta''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 21 more developer resources.'
random_paper: 20
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 44.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.0
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 85.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 45.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forta/forta-2026-07-25T214954.png
security:
- kind: authentication
  name: Forta Authentication
  slug: forta-authentication
  summary_line: http-bearer-apikey · 1 scheme
- kind: domain-security
  name: Forta Domain Security
  slug: forta-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: forta
tags:
- Company
- Security
- Blockchain
- Web3
- Monitoring
- Threat Detection
- DeFi
- GraphQL
- Alerts
- Smart Contracts
website: https://forta.org
---
