---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Live crypto market data API documented at Hive Intelligence docs.
  name: Hive Intelligence API
  slug: hive-intelligence-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/hiveintelligence-xyz/well-known/hiveintelligence-xyz-hiveintelligence-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hiveintelligence-xyz-hiveintelligence-security.txt
- group: operate
  href: https://artifacts.apis.io/hiveintelligence-xyz/rate-limits/hiveintelligence-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hiveintelligence-xyz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hiveintelligence-xyz/plans/hiveintelligence-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hiveintelligence-xyz-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/hiveintelligence-xyz/cli/hiveintelligence-xyz-cli.yml
  title: ''
  type: CLI
  url: cli/hiveintelligence-xyz-cli.yml
- group: operate
  href: https://artifacts.apis.io/hiveintelligence-xyz/changelog/hiveintelligence-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hiveintelligence-xyz-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hiveintelligence-xyz/authentication/hiveintelligence-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hiveintelligence-xyz-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hiveintelligence-xyz/llms/hiveintelligence-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hiveintelligence-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/hiveintelligence-xyz/a2a/hiveintelligence-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hiveintelligence-xyz-a2a.yml
- group: auth
  href: https://artifacts.apis.io/hiveintelligence-xyz/well-known/hiveintelligence-xyz-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hiveintelligence-xyz-www-security.txt
- group: auth
  href: https://artifacts.apis.io/hiveintelligence-xyz/well-known/hiveintelligence-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hiveintelligence-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/hiveintelligence-xyz/well-known/hiveintelligence-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hiveintelligence-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/hiveintelligence-xyz/hosts/hiveintelligence-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hiveintelligence-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/hiveintelligence-xyz/vendors/hiveintelligence-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hiveintelligence-xyz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hiveintelligence.xyz/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.hiveintelligence.xyz/status
- group: auth
  title: ''
  type: Security
  url: https://www.hiveintelligence.xyz/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hiveintelligence.xyz/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hiveintelligence.xyz/pricing
- group: start
  title: ''
  type: Login
  url: https://www.hiveintelligence.xyz/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hive-intel
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hiveintelligence.xyz/reference/faq
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hiveintelligence.xyz/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hiveintelligence.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hiveintelligence.xyz\
- group: auth
  href: https://artifacts.apis.io/hiveintelligence-xyz/security/hiveintelligence-xyz-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hiveintelligence-xyz-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hiveintelligence-xyz/security/hiveintelligence-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hiveintelligence-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hiveintelligence-xyz/security/hiveintelligence-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiveintelligence-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hiveintelligence.xyz/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hive-intel/hive-sdk
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hiveintelligence.xyz/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hiveintelligence.xyz/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hiveintelligence.xyz/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hiveintelligence.xyz/.well-known/skills/index.json
coverage:
  checked: '2026-11-11'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://docs.hiveintelligence.xyz/reference/faq
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Hive Intelligence provides live crypto market data for AI agents, offering real-time price information, source attribution, and receipt details. It supports interactive MCP clients via https://mcp.hiveintelligence.xyz/mcp, OAuth in browsers, and API keys for headless agents, REST, CLI, and server-side automation. The platform targets AI agents, developer tooling, and human users seeking accurate crypto data.
image: https://www.hiveintelligence.xyz/site-og-image.png
layout: provider
modified: '2026-11-11'
name: Hive Intelligence
nav: Providers
network: true
overview: 'Hive Intelligence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Artificial Intelligence, Data, Markets, and Live.


  Hive Intelligence''s developer surface includes CLI, changelog, authentication, pricing, API reference, getting-started guide, documentation, and 26 more developer resources.'
plans:
- name: Hive Intelligence Plans Pricing
  plan_count: 2
  slug: hiveintelligence-xyz-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: Hive Intelligence Rate Limits
  slug: hiveintelligence-xyz-rate-limits
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 40.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.87
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hiveintelligence-xyz/hiveintelligence-xyz-2026-12-08T214809.png
security:
- kind: authentication
  name: Hive Intelligence Authentication
  slug: hiveintelligence-xyz-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hive Intelligence Domain Security
  slug: hiveintelligence-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hive Intelligence Vulnerability Disclosure
  slug: hiveintelligence-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Hive Intelligence Trust Center
  slug: hiveintelligence-xyz-trust-center
  summary_line: trust center published
slug: hiveintelligence-xyz
tags:
- Cryptocurrency
- Artificial Intelligence
- Data
- Markets
- Live
website: https://hiveintelligence.xyz/
---
