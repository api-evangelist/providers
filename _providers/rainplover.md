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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: true
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Rainplover Agentic Access
  operation_count: 11
  slug: rainplover-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: The Account API from Rainplover, for account.
  name: Rainplover Account API
  slug: rainplover-account-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: The Accounts API from Rainplover, for accounts.
  name: Rainplover Accounts API
  slug: rainplover-accounts-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: The Alerts API from Rainplover, for alerts.
  name: Rainplover Alerts API
  slug: rainplover-alerts-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: The Earthquakes API from Rainplover, for earthquakes.
  name: Rainplover Earthquakes API
  slug: rainplover-earthquakes-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: The Forecast API from Rainplover, for forecast.
  name: Rainplover Forecast API
  slug: rainplover-forecast-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: The Places API from Rainplover, for places.
  name: Rainplover Places API
  slug: rainplover-places-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: The Pricing API from Rainplover, for pricing.
  name: Rainplover Pricing API
  slug: rainplover-pricing-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: The Subscriptions API from Rainplover, for subscriptions.
  name: Rainplover Subscriptions API
  slug: rainplover-subscriptions-api
- baseURL: https://rainplover.com
  baseurl_source: declared
  description: The Usage API from Rainplover, for usage.
  name: Rainplover Usage API
  slug: rainplover-usage-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/rainplover/capabilities/rainplover-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/rainplover-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rainplover/agentic-access/rainplover-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rainplover-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rainplover/plans/rainplover-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rainplover-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rainplover/rules/rainplover-rules.yml
  title: ''
  type: Spectral
  url: rules/rainplover-rules.yml
- group: agent
  href: https://artifacts.apis.io/rainplover/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/rainplover/authentication/rainplover-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rainplover-authentication.yml
- group: design
  href: https://artifacts.apis.io/rainplover/errors/rainplover-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rainplover-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rainplover/conformance/rainplover-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rainplover-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rainplover/llms/rainplover-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rainplover-llms.txt
- group: other
  href: https://artifacts.apis.io/rainplover/a2a/rainplover-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rainplover-a2a.yml
- group: auth
  href: https://artifacts.apis.io/rainplover/well-known/rainplover-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rainplover-security.txt
- group: agent
  href: https://artifacts.apis.io/rainplover/well-known/rainplover-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rainplover-well-known.yml
- group: other
  href: https://artifacts.apis.io/rainplover/hosts/rainplover-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rainplover-hosts.yml
- group: other
  href: https://artifacts.apis.io/rainplover/vendors/rainplover-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rainplover-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://rainplover.com/.well-known/security.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://rainplover.com/.well-known/api-onboarding
- group: auth
  href: https://artifacts.apis.io/rainplover/security/rainplover-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rainplover-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rainplover/security/rainplover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rainplover-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rainplover.com
- group: docs
  title: ''
  type: Documentation
  url: https://rainplover.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://rainplover.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rainplover.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rainplover.com/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://rainplover.com/openapi.json
- group: agent
  title: ''
  type: LLMs
  url: https://rainplover.com/llms.txt
created: '2026-11-28'
description: Rainplover provides a simple JSON weather, alerts, and earthquake API for AI agents. It aggregates public data from sources like MET Norway, US National Weather Service, and USGS, offering forecast, alerts, and recent earthquake information. Users can query by place name or coordinates, and subscribe to real‑time updates via webhooks. The service includes a free tier with 500 calls per day and paid usage beyond that, requiring an API key obtained from a one‑time account creation. It is operated by API Evangelist LLC and aims to give agents reliable, attribution‑rich environmental data.
image: https://rainplover.com/og.png
layout: provider
modified: '2026-11-28'
name: Rainplover
nav: Providers
network: true
overview: 'Rainplover publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Accounts API, Alerts API, and 6 more. Tagged areas include Weather API, Alerts, Earthquakes, AI Agents, and Developers.


  The Rainplover catalog on APIs.io includes 1 Spectral governance ruleset.


  Rainplover''s developer surface includes authentication, getting-started guide, documentation, pricing, API reference, and 20 more developer resources.'
plans:
- name: Rainplover Plans Pricing
  plan_count: 5
  slug: rainplover-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Rainplover API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: rainplover-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.38
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.9
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 58.0
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rainplover Authentication
  slug: rainplover-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rainplover Domain Security
  slug: rainplover-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rainplover Vulnerability Disclosure
  slug: rainplover-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: rainplover-subscribe-alerts
  slug: rainplover-subscribe-alerts
slug: rainplover
tags:
- Weather API
- Alerts
- Earthquakes
- AI Agents
- Developers
- Subscription
- Data
website: https://rainplover.com
---
