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
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.formo.so
  baseurl_source: declared
  description: Manage project alerts and notifications
  name: Formo Alerts API
  slug: formo-so-alerts-api
- baseURL: https://api.formo.so
  baseurl_source: declared
  description: Manage dashboard boards
  name: Formo Boards API
  slug: formo-so-boards-api
- baseURL: https://api.formo.so
  baseurl_source: declared
  description: Manage charts within boards
  name: Formo Charts API
  slug: formo-so-charts-api
- baseURL: https://api.formo.so
  baseurl_source: declared
  description: Manage blockchain contract monitoring
  name: Formo Contracts API
  slug: formo-so-contracts-api
- baseURL: https://api.formo.so
  baseurl_source: declared
  description: Event ingestion API (events.formo.so)
  name: Formo Events API
  slug: formo-so-events-api
- baseURL: https://api.formo.so
  baseurl_source: declared
  description: Wallet profiles and import
  name: Formo Profiles API
  slug: formo-so-profiles-api
- baseURL: https://api.formo.so
  baseurl_source: declared
  description: Execute SQL queries and call pre-built analytics endpoints (KPIs, top pages, lifecycle, retention, revenue). Requires the query:read scope.
  name: Formo Query API
  slug: formo-so-query-api
- baseURL: https://api.formo.so
  baseurl_source: declared
  description: Manage user segments
  name: Formo Segments API
  slug: formo-so-segments-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/formo-so/capabilities/formo-so-capability-edges.yml
  title: Formo Business Capability Map
  type: CapabilityMap
  url: capabilities/formo-so-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formo.so/tos
- group: commercial
  href: https://artifacts.apis.io/formo-so/plans/formo-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formo-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formo-so/data-model/formo-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formo-so-data-model.yml
- group: build
  href: https://artifacts.apis.io/formo-so/cli/formo-so-cli.yml
  title: ''
  type: CLI
  url: cli/formo-so-cli.yml
- group: operate
  href: https://artifacts.apis.io/formo-so/changelog/formo-so-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/formo-so-changelog.yml
- group: auth
  href: https://artifacts.apis.io/formo-so/authentication/formo-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formo-so-authentication.yml
- group: design
  href: https://artifacts.apis.io/formo-so/errors/formo-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/formo-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/formo-so/conformance/formo-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formo-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formo-so/llms/formo-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formo-so-llms.txt
- group: other
  href: https://artifacts.apis.io/formo-so/a2a/formo-so-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/formo-so-a2a.yml
- group: auth
  href: https://artifacts.apis.io/formo-so/well-known/formo-so-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/formo-so-status-security.txt
- group: auth
  href: https://artifacts.apis.io/formo-so/well-known/formo-so-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/formo-so-security.txt
- group: agent
  href: https://artifacts.apis.io/formo-so/well-known/formo-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formo-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/formo-so/hosts/formo-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formo-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/formo-so/vendors/formo-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formo-so-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://formo.so/support
- group: auth
  title: ''
  type: Security
  url: https://formo.so/security
- group: build
  title: ''
  type: SDKs
  url: https://github.com/getformo/sdk
- group: start
  title: ''
  type: Login
  url: https://app.formo.so/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getformo
- group: operate
  title: ''
  type: ChangeLog
  url: https://formo.so/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.formo.so\
- group: auth
  href: https://artifacts.apis.io/formo-so/security/formo-so-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/formo-so-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/formo-so/security/formo-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formo-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formo.so/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.formo.so/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.formo.so/
- group: commercial
  title: ''
  type: Pricing
  url: https://formo.so/pricing
- group: company
  title: ''
  type: Blog
  url: https://formo.so/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formo.so/privacy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getformo/cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getformo/formo-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.formo.so/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.formo.so/.well-known/skills/index.json
created: '2026-11-08'
description: Formo provides analytics and attribution for crypto applications, unifying on‑chain and off‑chain data into a system of record. It helps growth teams track campaign performance, wallet activity, and revenue across 40+ blockchains, offering tools like ROAS calculators and UTM builders to simplify crypto marketing and product decisions.
image: https://framerusercontent.com/assets/ZstfiZLJwPjqgjsbVXb0Lgcfpd4.png
layout: provider
modified: '2026-11-08'
name: Formo
nav: Providers
network: true
overview: 'Formo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Alerts API, Boards API, Charts API, and 5 more. Tagged areas include Analytics, Attribution, Cryptocurrency, DeFi, and Wallet Intelligence.


  Formo''s developer surface includes CLI, changelog, authentication, support, documentation, API reference, pricing, and 28 more developer resources.'
plans:
- name: Formo Plans Pricing
  plan_count: 3
  slug: formo-so-plans-pricing
random_paper: 18
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 54.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.85
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 62.8
    developer_ergonomics: 62.1
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/formo-so/formo-so-2026-12-08T210508.png
security:
- kind: authentication
  name: Formo Authentication
  slug: formo-so-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Formo Domain Security
  slug: formo-so-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Formo Vulnerability Disclosure
  slug: formo-so-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: formo-so
tags:
- Analytics
- Attribution
- Cryptocurrency
- DeFi
- Wallet Intelligence
- Token‑Gated Forms
- AI Agents
website: https://formo.so/
---
