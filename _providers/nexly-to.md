---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: false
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
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Nexly Analytics platform, providing endpoints for analytics data.
  name: Nexly Analytics API
  slug: nexly-analytics-api
- baseURL: https://api.nexly.to
  baseurl_source: declared
  description: 'Nexly Analytics API as documented publicly: 31 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nexly Analytics API
  slug: nexly-to-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/nexly-to/plans/nexly-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexly-to-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nexly-to/rules/nexly-to-rules.yml
  title: ''
  type: Spectral
  url: rules/nexly-to-rules.yml
- group: design
  href: https://artifacts.apis.io/nexly-to/vocabulary/nexly-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nexly-to-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nexly-to/conformance/nexly-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexly-to-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nexly-to/llms/nexly-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexly-to-llms.txt
- group: agent
  href: https://artifacts.apis.io/nexly-to/well-known/nexly-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexly-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexly-to/hosts/nexly-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexly-to-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexly-to/vendors/nexly-to-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexly-to-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://nexly.to/legal/security
- group: build
  title: ''
  type: SDKs
  url: https://nexly.to/sdks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nexly-App
- group: operate
  title: ''
  type: ChangeLog
  url: https://nexly.to/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.nexly.to</code
- group: auth
  href: https://artifacts.apis.io/nexly-to/security/nexly-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexly-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexly.to/
- group: commercial
  title: ''
  type: Pricing
  url: https://nexly.to/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexly.to/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexly.to/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://nexly.to/help
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.nexly.to/mcp
  - status: 200
    url: https://nexly.to/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: Nexly Analytics provides AI‑powered product and traffic analytics, delivering real‑time insights, anomaly detection, and AI‑driven answers to business questions. The platform combines traffic, product signals, and AI insights into a single workspace, offering features like event tracking, journey mapping, conversion analysis, and customizable dashboards without credit‑card barriers. Users can explore SDKs for various stacks, integrate data via script tags, and benefit from unlimited features across all plans, all while maintaining privacy‑first analytics for humans and AI.
image: https://nexly.to/ogimage.jpg?v=2
layout: provider
modified: '2026-11-19'
name: Nexly Analytics
nav: Providers
network: true
overview: 'Nexly Analytics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Artificial Intelligence, Traffic, Product, and Insights.


  The Nexly Analytics catalog on APIs.io includes 1 Spectral governance ruleset.


  Nexly Analytics'' developer surface includes changelog, pricing, support, and 16 more developer resources.'
plans:
- name: Nexly Analytics Plans Pricing
  plan_count: 44
  slug: nexly-to-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Nexly Analytics API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: nexly-to-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 29.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.77
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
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
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nexly Analytics Domain Security
  slug: nexly-to-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nexly-to
tags:
- Analytics
- Artificial Intelligence
- Traffic
- Product
- Insights
website: https://nexly.to/
---
