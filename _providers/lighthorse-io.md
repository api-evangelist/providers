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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Light Horse Agentic Access
  operation_count: 2
  slug: lighthorse-io-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://interface.lighthorse.io/open-api/account-center/v1
  baseurl_source: declared
  description: Deposit, withdraw operations
  name: Light Horse Cash API
  slug: lighthorse-io-cash-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/lighthorse-io/agentic-access/lighthorse-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lighthorse-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lighthorse-io/rules/lighthorse-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lighthorse-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lighthorse-io/vocabulary/lighthorse-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lighthorse-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lighthorse-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/lighthorse-io/changelog/lighthorse-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lighthorse-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/lighthorse-io/authentication/lighthorse-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lighthorse-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/lighthorse-io/errors/lighthorse-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lighthorse-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lighthorse-io/conformance/lighthorse-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lighthorse-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lighthorse-io/llms/lighthorse-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lighthorse-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/lighthorse-io/well-known/lighthorse-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lighthorse-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lighthorse-io/hosts/lighthorse-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lighthorse-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/lighthorse-io/vendors/lighthorse-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lighthorse-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://client.lighthorse.io/login/signin?continue=https%3A%2F%2Fwww.lighthorse.io%2Fr%3Fc%3Dhttps%253A%252F%252Fopen.lighthorse.io
- group: auth
  href: https://artifacts.apis.io/lighthorse-io/security/lighthorse-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lighthorse-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lighthorse.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lighthorse.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lighthorse.io/instructions/getting-started/agentic-broker
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lighthorse.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lighthorse.io/terms/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lighthorse.io/terms/privacy-policy
created: '2026-11-15'
description: Light Horse is an AI‑driven brokerage platform that enables both autonomous agents and human investors to trade U.S. stocks, ETFs, and options. It offers commission‑free trading, fractional shares, margin, short‑selling, and securities lending, all accessible via a web dashboard, mobile apps, and a documented API for integration with AI agents. The service is backed by FINRA‑registered broker Light Horse Securities Inc and provides compliance disclosures, privacy policy, and terms of service on its website.
image: https://www.lighthorse.io/opengraph-image?a64f5c9fa0836502
layout: provider
modified: '2026-11-15'
name: Light Horse
nav: Providers
network: true
overview: 'Light Horse publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Cash API. Tagged areas include Company, Artificial Intelligence, Brokerage, Finance, and Trading.


  The Light Horse catalog on APIs.io includes 1 Spectral governance ruleset.


  Light Horse''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, and 15 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Light Horse API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: lighthorse-io-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 20.6
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.11
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 23.8
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lighthorse-io/lighthorse-io-2026-12-08T224700.png
security:
- kind: authentication
  name: Light Horse Authentication
  slug: lighthorse-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Light Horse Domain Security
  slug: lighthorse-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: cash
  slug: lighthorse-io-cash
  url: https://artifacts.apis.io/lighthorse-io/skills/lighthorse-io-cash.md
slug: lighthorse-io
tags:
- Company
- Artificial Intelligence
- Brokerage
- Finance
- Trading
website: https://lighthorse.io/
---
