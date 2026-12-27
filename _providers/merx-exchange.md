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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: MERX Agentic Access
  operation_count: 12
  slug: merx-exchange-agentic-access
  summary_line: 12 operations · 9 acting
api_count: 1
apis:
- baseURL: https://merx.exchange
  baseurl_source: declared
  description: The Payments API from MERX — 5 operation(s) for payments.
  name: MERX Payments API
  slug: merx-exchange-payments-api
- baseURL: https://merx.exchange
  baseurl_source: declared
  description: The TRON API from MERX — 7 operation(s) for tron.
  name: MERX TRON API
  slug: merx-exchange-tron-api
artifact_total: 7
asyncapis:
- description: ''
  name: Merx Exchange Webhooks
  slug: merx-exchange-webhooks
common:
- group: other
  href: https://artifacts.apis.io/merx-exchange/capabilities/merx-exchange-capability-edges.yml
  title: MERX Business Capability Map
  type: CapabilityMap
  url: capabilities/merx-exchange-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/merx-exchange/agentic-access/merx-exchange-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/merx-exchange-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/merx-exchange/rules/merx-exchange-rules.yml
  title: ''
  type: Spectral
  url: rules/merx-exchange-rules.yml
- group: design
  href: https://artifacts.apis.io/merx-exchange/vocabulary/merx-exchange-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/merx-exchange-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/merx-exchange/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/merx-exchange/asyncapi/merx-exchange-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/merx-exchange-webhooks.yml
- group: build
  href: https://artifacts.apis.io/merx-exchange/cli/merx-exchange-cli.yml
  title: ''
  type: CLI
  url: cli/merx-exchange-cli.yml
- group: design
  href: https://artifacts.apis.io/merx-exchange/conventions/merx-exchange-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/merx-exchange-conventions.yml
- group: design
  href: https://artifacts.apis.io/merx-exchange/conventions/merx-exchange-conventions.yml
  title: ''
  type: Conventions
  url: conventions/merx-exchange-conventions.yml
- group: auth
  href: https://artifacts.apis.io/merx-exchange/authentication/merx-exchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/merx-exchange-authentication.yml
- group: design
  href: https://artifacts.apis.io/merx-exchange/errors/merx-exchange-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/merx-exchange-problem-types.yml
- group: design
  href: https://artifacts.apis.io/merx-exchange/conformance/merx-exchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/merx-exchange-conformance.yml
- group: other
  href: https://artifacts.apis.io/merx-exchange/a2a/merx-exchange-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/merx-exchange-a2a.yml
- group: agent
  href: https://artifacts.apis.io/merx-exchange/well-known/merx-exchange-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/merx-exchange-well-known.yml
- group: other
  href: https://artifacts.apis.io/merx-exchange/hosts/merx-exchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/merx-exchange-hosts.yml
- group: build
  href: https://artifacts.apis.io/merx-exchange/packages/merx-exchange-packages.yml
  title: ''
  type: SDKs
  url: packages/merx-exchange-packages.yml
- group: build
  href: https://artifacts.apis.io/merx-exchange/packages/merx-exchange-packages.yml
  title: ''
  type: Packages
  url: packages/merx-exchange-packages.yml
- group: start
  title: ''
  type: Login
  url: https://merx.exchange/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hovsteder
- group: auth
  href: https://artifacts.apis.io/merx-exchange/security/merx-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merx-exchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://merx.exchange/
- group: docs
  title: ''
  type: Documentation
  url: https://merx.exchange/docs
- group: docs
  title: ''
  type: APIReference
  url: https://merx.exchange/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://merx.exchange/docs/getting-started/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://merx.exchange/docs/getting-started/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://merx.exchange/prices
- group: commercial
  title: ''
  type: TermsOfService
  url: https://merx.exchange/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://merx.exchange/privacy
- group: company
  title: ''
  type: Blog
  url: https://merx.exchange/blog
created: '2026-11-18'
description: MERX provides a platform for buying and selling TRON energy, enabling payments and automation on the TRON blockchain. Users can view market conditions, place energy orders, set optional price limits, and integrate the service via REST and MCP APIs. The service targets AI developers, businesses, and individual users seeking programmable energy transactions, analytics, and automated workflows.
image: https://merx.exchange/og/merx-register-v1-en.png
layout: provider
modified: '2026-11-18'
name: MERX
nav: Providers
network: true
overview: 'MERX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Payments API and TRON API. Tagged areas include Energy, Blockchain, Payments, Automation, and Artificial Intelligence.


  The MERX catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MERX''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 22 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: MERX API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: merx-exchange-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 13.2
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.09
  coverage:
    artifact_dirs: 25
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 54.0
    developer_ergonomics: 64.4
    discoverability: 66.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/merx-exchange/merx-exchange-2026-12-08T230831.png
security:
- kind: authentication
  name: MERX Authentication
  slug: merx-exchange-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MERX Domain Security
  slug: merx-exchange-domain-security
  summary_line: TLSv1.3 · HSTS
slug: merx-exchange
tags:
- Energy
- Blockchain
- Payments
- Automation
- Artificial Intelligence
website: https://merx.exchange/
---
