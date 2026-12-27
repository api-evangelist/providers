---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: PaceVault — Basketball Data API Agentic Access
  operation_count: 21
  slug: pacevault-dev-agentic-access
  summary_line: 21 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: PaceVault provides basketball data including line history, live pace, closing line values and betting splits across NBA, WNBA, NCAA and EuroLeague.
  name: PaceVault Basketball Data API
  slug: pacevault-basketball-data-api
- baseURL: https://api.pacevault.dev
  baseurl_source: declared
  description: Trial keys, usage, health
  name: PaceVault — Basketball Data API Account API
  slug: pacevault-dev-account-api
- baseURL: https://api.pacevault.dev
  baseurl_source: declared
  description: Team/player box scores (Pro)
  name: PaceVault — Basketball Data API Box scores API
  slug: pacevault-dev-box-scores-api
- baseURL: https://api.pacevault.dev
  baseurl_source: declared
  description: Finished games archive
  name: PaceVault — Basketball Data API Games API
  slug: pacevault-dev-games-api
- baseURL: https://api.pacevault.dev
  baseurl_source: declared
  description: Decision-point line history
  name: PaceVault — Basketball Data API Lines API
  slug: pacevault-dev-lines-api
- baseURL: https://api.pacevault.dev
  baseurl_source: declared
  description: 'Pro signal feed: webhook + pull'
  name: PaceVault — Basketball Data API Signals API
  slug: pacevault-dev-signals-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/pacevault-dev/agentic-access/pacevault-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pacevault-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pacevault-dev/plans/pacevault-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pacevault-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pacevault-dev/rules/pacevault-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pacevault-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pacevault-dev/json-ld/pacevault-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pacevault-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/pacevault-dev/vocabulary/pacevault-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pacevault-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pacevault-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pacevault-dev/data-model/pacevault-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pacevault-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/pacevault-dev/errors/pacevault-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pacevault-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pacevault-dev/conformance/pacevault-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pacevault-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pacevault-dev/llms/pacevault-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pacevault-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/pacevault-dev/hosts/pacevault-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pacevault-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/pacevault-dev/vendors/pacevault-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pacevault-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pacevault.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pacevault.dev/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://pacevault.dev/docs
- group: auth
  href: https://artifacts.apis.io/pacevault-dev/authentication/pacevault-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pacevault-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pacevault-dev/security/pacevault-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pacevault-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pacevault.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://pacevault.dev/openapi
- group: commercial
  title: ''
  type: Pricing
  url: https://pacevault.dev/pricing
- group: other
  title: ''
  type: Playground
  url: https://pacevault.dev/playground
- group: other
  title: ''
  type: Signals
  url: https://pacevault.dev/signals
- group: docs
  title: ''
  type: Guides
  url: https://pacevault.dev/guides/
- group: operate
  title: ''
  type: FAQ
  url: https://pacevault.dev/faq
- group: operate
  title: ''
  type: Support
  url: https://t.me/pacevault_support_bot
created: '2026-12-20'
description: PaceVault provides a comprehensive basketball data API delivering quarter‑by‑quarter line history, live pace, closing line values and public betting splits across NBA, WNBA, NCAA and EuroLeague. It offers historical game results, pre‑game lines, halftime scores, and decision‑point line data for over 40 competitions, supporting back‑testing and analytics. Free trial credits are available, with paid plans for higher usage and full archive access.
image: https://pacevault.dev/og-image.png
jsonld:
- class_count: 13
  name: Pacevault Dev Context
  property_count: 105
  slug: pacevault-dev-context
layout: provider
modified: '2026-12-20'
name: PaceVault — Basketball Data API
nav: Providers
network: true
overview: 'PaceVault — Basketball Data API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Box scores API, Games API, and 3 more. Tagged areas include Company, Basketball, Data, and Sports.


  The PaceVault — Basketball Data API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PaceVault — Basketball Data API''s developer surface includes API reference, authentication, documentation, pricing, FAQ, support, and 19 more developer resources.'
plans:
- name: PaceVault — Basketball Data API Plans Pricing
  plan_count: 4
  slug: pacevault-dev-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: PaceVault — Basketball Data API API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 3
  slug: pacevault-dev-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 41.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PaceVault — Basketball Data API Authentication
  slug: pacevault-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PaceVault — Basketball Data API Domain Security
  slug: pacevault-dev-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: pacevault-dev-claim-free-trial
  slug: pacevault-dev-claim-free-trial
  url: https://artifacts.apis.io/pacevault-dev/skills/pacevault-dev-claim-free-trial.md
- name: pacevault-dev-subscribe-test-signal-webhook
  slug: pacevault-dev-subscribe-test-signal-webhook
  url: https://artifacts.apis.io/pacevault-dev/skills/pacevault-dev-subscribe-test-signal-webhook.md
slug: pacevault-dev
tags:
- Company
- Basketball
- Data
- Sports
website: https://pacevault.dev/
---
