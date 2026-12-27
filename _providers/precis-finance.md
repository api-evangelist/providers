---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Précis finance platform, as documented in the MCP tool reference.
  name: Précis Finance API
  slug: pr-cis-finance
- description: 'Précis API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Précis API
  slug: precis-finance-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/precis-finance/vendors/precis-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/precis-finance-vendors.yml
- group: design
  href: https://artifacts.apis.io/precis-finance/rules/precis-finance-rules.yml
  title: ''
  type: Spectral
  url: rules/precis-finance-rules.yml
- group: design
  href: https://artifacts.apis.io/precis-finance/vocabulary/precis-finance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/precis-finance-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/precis-finance/authentication/precis-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/precis-finance-authentication.yml
- group: design
  href: https://artifacts.apis.io/precis-finance/conformance/precis-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/precis-finance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/precis-finance/llms/precis-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/precis-finance-llms.txt
- group: other
  href: https://artifacts.apis.io/precis-finance/hosts/precis-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/precis-finance-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://precis.finance/platform/trust
- group: auth
  title: ''
  type: Security
  url: https://github.com/precis-finance/precis-finance-mcp/security/advisories/new
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://precis.finance/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://precis.finance/news
- group: docs
  title: ''
  type: APIReference
  url: https://docs.precis.finance/reference/mcp-tools/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.precis.finance/getting-started/concepts/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.precis.finance/
- group: auth
  href: https://artifacts.apis.io/precis-finance/security/precis-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/precis-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://precis.finance/
coverage:
  checked: '2026-11-21'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is published.
  evidence:
  - status: 200
    url: https://docs.precis.finance/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Précis provides a finance intelligence platform for FP&A teams, offering AI‑driven insights, reporting, variance analysis and scenario modeling across finance systems. It connects ERP, planning, data warehouses and spreadsheets, delivering timely, traceable information to support decision‑making and governance. The platform is source‑available, integrates with existing finance tools, and is built for design‑partner collaborations to streamline finance workflows.
image: https://precis.finance/og/precis-social-preview.png
layout: provider
modified: '2026-11-21'
name: Précis
nav: Providers
network: true
overview: 'Précis is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, FP&A, Artificial Intelligence, Analytics, and Platform.


  The Précis catalog on APIs.io includes 1 Spectral governance ruleset.


  Précis'' developer surface includes authentication, API reference, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Précis API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: precis-finance-rules
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 24.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.45
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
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
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Précis Authentication
  slug: precis-finance-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Précis Domain Security
  slug: precis-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: precis-finance
tags:
- Finance
- FP&A
- Artificial Intelligence
- Analytics
- Platform
website: https://precis.finance/
---
