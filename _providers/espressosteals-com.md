---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free, read‑only espresso‑gear price intelligence API providing current prices, price history, and BUY calls.
  name: Espresso Steals API
  slug: espresso-steals-api
- description: 'Espresso Steals API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Espresso Steals API
  slug: espressosteals-com-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/espressosteals-com/rules/espressosteals-com-rules.yml
  title: ''
  type: Spectral
  url: rules/espressosteals-com-rules.yml
- group: design
  href: https://artifacts.apis.io/espressosteals-com/vocabulary/espressosteals-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/espressosteals-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/espressosteals-com/conformance/espressosteals-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/espressosteals-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/espressosteals-com/llms/espressosteals-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/espressosteals-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/espressosteals-com/well-known/espressosteals-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/espressosteals-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/espressosteals-com/hosts/espressosteals-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/espressosteals-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/espressosteals-com/vendors/espressosteals-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/espressosteals-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/espressosteals-com/security/espressosteals-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/espressosteals-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://espressosteals.com/
- group: docs
  title: ''
  type: Documentation
  url: https://espressosteals.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://espressosteals.com/essentials
- group: operate
  title: ''
  type: Support
  url: https://espressosteals.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://espressosteals.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://espressosteals.com/privacy
coverage:
  checked: '2026-11-07'
  detail: API documentation is public but provides no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://espressosteals.com/api/v1
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Espresso Steals curates verified daily deals on espresso machines, grinders, and accessories, tracking real price history to highlight genuine low prices. The site is ad‑light, earning affiliate commissions only when users purchase through provided links, and emphasizes transparency with detailed price histories and a clear buy recommendation policy. It serves espresso enthusiasts seeking trustworthy deals and detailed product insights.
image: https://espressosteals.com/logo-mark.svg
layout: provider
modified: '2026-11-07'
name: Espresso Steals
nav: Providers
network: true
overview: 'Espresso Steals is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, Deals, E-Commerce, and Espresso.


  The Espresso Steals catalog on APIs.io includes 1 Spectral governance ruleset.


  Espresso Steals'' developer surface includes documentation, getting-started guide, support, and 11 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Espresso Steals API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: espressosteals-com-rules
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 20.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Espresso Steals Domain Security
  slug: espressosteals-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: espressosteals-com
tags:
- Company
- Coffee
- Deals
- E-Commerce
- Espresso
website: https://espressosteals.com/
---
