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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 15.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Jcode platform, documented at https://jcode.sh/docs
  name: Jcode API
  slug: jcode-api-2
- baseURL: https://jcode.sh
  baseurl_source: declared
  description: Jcode API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Jcode API
  slug: jcode-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/jcode/plans/jcode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jcode-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jcode/rules/jcode-rules.yml
  title: ''
  type: Spectral
  url: rules/jcode-rules.yml
- group: design
  href: https://artifacts.apis.io/jcode/vocabulary/jcode-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jcode-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jcode/conformance/jcode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jcode-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jcode/llms/jcode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jcode-llms.txt
- group: other
  href: https://artifacts.apis.io/jcode/hosts/jcode-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jcode-hosts.yml
- group: other
  href: https://artifacts.apis.io/jcode/vendors/jcode-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jcode-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jcode.sh/terms
- group: operate
  title: ''
  type: Support
  url: https://jcode.sh/support
- group: build
  title: ''
  type: SDKs
  url: https://jcode.sh/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jcode.sh/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://jcode.sh/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1jehuang
- group: docs
  title: ''
  type: Documentation
  url: https://jcode.sh/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://jcode.sh/releases
- group: auth
  href: https://artifacts.apis.io/jcode/security/jcode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jcode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jcode.sh/
created: '2026-12-17'
description: jcode is an open-source AI coding agent for the terminal, written in Rust. It enables fast startup, low memory usage, background tasks and agent swarms, installable with a single command. The project is maintained by Solo Systems and aims to boost developer productivity through AI‑assisted coding directly in the command line.
image: https://jcode.sh/og.png
layout: provider
modified: '2026-12-17'
name: Jcode
nav: Providers
network: true
overview: 'Jcode is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Artificial Intelligence, Terminal, and Rust.


  The Jcode catalog on APIs.io includes 1 Spectral governance ruleset.


  Jcode''s developer surface includes support, pricing, documentation, changelog, and 13 more developer resources.'
plans:
- name: Jcode Plans Pricing
  plan_count: 1
  slug: jcode-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Jcode API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: jcode-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 15.1
      score: 13.8
      weight: 0.15
    base: 27.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.1
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 27.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jcode Domain Security
  slug: jcode-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jcode
tags:
- Company
- Open Source
- Artificial Intelligence
- Terminal
- Rust
website: https://jcode.sh/
---
