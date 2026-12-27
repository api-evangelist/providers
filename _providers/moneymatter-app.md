---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MoneyMatter provides a personal finance API documented at https://docs.moneymatter.app
  name: MoneyMatter API
  slug: moneymatter-api
- description: 'MoneyMatter API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: MoneyMatter API
  slug: moneymatter-app-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/moneymatter-app/plans/moneymatter-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moneymatter-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/moneymatter-app/rules/moneymatter-app-rules.yml
  title: ''
  type: Spectral
  url: rules/moneymatter-app-rules.yml
- group: design
  href: https://artifacts.apis.io/moneymatter-app/vocabulary/moneymatter-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moneymatter-app-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/moneymatter-app/security/moneymatter-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/moneymatter-app-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/moneymatter-app/conformance/moneymatter-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moneymatter-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moneymatter-app/llms/moneymatter-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moneymatter-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/moneymatter-app/well-known/moneymatter-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moneymatter-app-security.txt
- group: auth
  href: https://artifacts.apis.io/moneymatter-app/well-known/moneymatter-app-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moneymatter-app-api-security.txt
- group: agent
  href: https://artifacts.apis.io/moneymatter-app/well-known/moneymatter-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moneymatter-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/moneymatter-app/hosts/moneymatter-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moneymatter-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moneymatter.app/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://moneymatter.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moneymatter.app/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.moneymatter.app/settings/plans-and-billing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/letehaha/moneymatter/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.moneymatter.app/getting-started/quick-start/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moneymatter.app/
- group: auth
  href: https://artifacts.apis.io/moneymatter-app/security/moneymatter-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moneymatter-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/moneymatter-app/security/moneymatter-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moneymatter-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moneymatter.app/
coverage:
  checked: '2026-11-19'
  detail: Provider's documentation hosts only llms.txt files and no OpenAPI or other machine-readable contracts were found.
  evidence:
  - status: 200
    url: https://docs.moneymatter.app/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: MoneyMatter is an open-source personal finance and budgeting application that helps users track spending, manage multi‑currency accounts, set savings goals, and analyze net worth. It offers features such as bank sync, transaction import, AI‑assisted categorization, family sharing, and self‑hosting, emphasizing data privacy and exportability.
image: https://moneymatter.app/img/og-image.jpg
layout: provider
modified: '2026-11-19'
name: MoneyMatter
nav: Providers
network: true
overview: 'MoneyMatter is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Personal Finance, Open Source, Budgeting, and Money Management.


  The MoneyMatter catalog on APIs.io includes 1 Spectral governance ruleset.


  MoneyMatter''s developer surface includes support, pricing, changelog, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: MoneyMatter Plans Pricing
  plan_count: 4
  slug: moneymatter-app-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: MoneyMatter API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: moneymatter-app-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 31.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.62
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 33.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MoneyMatter Domain Security
  slug: moneymatter-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MoneyMatter Vulnerability Disclosure
  slug: moneymatter-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: moneymatter-app
tags:
- Finance
- Personal Finance
- Open Source
- Budgeting
- Money Management
website: https://moneymatter.app/
---
