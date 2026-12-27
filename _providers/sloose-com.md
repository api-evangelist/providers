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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 31.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Sloose providing AI‑assisted import functionality.
  name: Sloose API
  slug: sloose-api
- description: 'Sloose API as documented publicly: 89 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Sloose API
  slug: sloose-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/sloose-com/plans/sloose-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sloose-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sloose-com/rules/sloose-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sloose-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sloose-com/vocabulary/sloose-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sloose-com-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sloose.com/security/
- group: auth
  title: ''
  type: Security
  url: https://sloose.com/security/#report
- group: design
  href: https://artifacts.apis.io/sloose-com/conformance/sloose-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sloose-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sloose-com/llms/sloose-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sloose-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/sloose-com/well-known/sloose-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sloose-com-security.txt
- group: agent
  href: https://artifacts.apis.io/sloose-com/well-known/sloose-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sloose-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sloose-com/hosts/sloose-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sloose-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sloose-com/vendors/sloose-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sloose-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sloose.com/start/getting-started/
- group: auth
  href: https://artifacts.apis.io/sloose-com/security/sloose-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sloose-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sloose-com/security/sloose-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sloose-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sloose-com/security/sloose-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sloose-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sloose.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sloose.com
- group: commercial
  title: ''
  type: Pricing
  url: https://sloose.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://sloose.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sloose.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sloose.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://sloose.com/security/
coverage:
  checked: '2026-11-25'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://docs.sloose.com/reference/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Sloose provides AI‑assisted import of messy spreadsheets into Zoho CRM, handling messy data such as title rows, totals, and varied picklist values. Built by Dinode Pty Ltd in Sydney, it offers a free 14‑day trial with 200 AI credits, no credit card required. The service reads spreadsheets, proposes column mappings, validates data, and performs dry‑run imports before writing to CRM, supporting multiple modules like accounts, contacts, and deals. It emphasizes data privacy, security, and compliance, with detailed docs and support channels.
image: https://sloose.com/og.png
layout: provider
modified: '2026-11-24'
name: Sloose
nav: Providers
network: true
overview: 'Sloose is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Spreadsheets, CRM, and Zoho.


  The Sloose catalog on APIs.io includes 1 Spectral governance ruleset.


  Sloose''s developer surface includes getting-started guide, documentation, pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: Sloose Plans Pricing
  plan_count: 4
  slug: sloose-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Sloose API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: sloose-com-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 32.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 9.5
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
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
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sloose Domain Security
  slug: sloose-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sloose Vulnerability Disclosure
  slug: sloose-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Sloose Trust Center
  slug: sloose-com-trust-center
  summary_line: SOC 2
slug: sloose-com
tags:
- Company
- Artificial Intelligence
- Spreadsheets
- CRM
- Zoho
website: https://sloose.com/
---
