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
    operation_distinctiveness: false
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.cleanpayload.com
  baseurl_source: declared
  description: CleanPayload API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: CleanPayload API
  slug: cleanpayload-com-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/cleanpayload-com/plans/cleanpayload-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleanpayload-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cleanpayload-com/rules/cleanpayload-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cleanpayload-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cleanpayload-com/vocabulary/cleanpayload-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cleanpayload-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/cleanpayload-com/changelog/cleanpayload-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cleanpayload-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/cleanpayload-com/conformance/cleanpayload-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleanpayload-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/cleanpayload-com/hosts/cleanpayload-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cleanpayload-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleanpayload-com/vendors/cleanpayload-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cleanpayload-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleanpayload.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleanpayload.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://cleanpayload.com/changelog
- group: auth
  href: https://artifacts.apis.io/cleanpayload-com/security/cleanpayload-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleanpayload-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleanpayload.com
- group: docs
  title: ''
  type: Documentation
  url: https://cleanpayload.com/direct-api
coverage:
  checked: '2026-12-21'
  detail: Direct API page exists but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://cleanpayload.com/direct-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: CleanPayload provides a suite of fifteen developer-focused REST APIs delivering email deliverability checks, webpage-to-markdown conversion, technology stack identification, SEC EDGAR filings access, and intellectual property intelligence. Their platform offers free tiers and paid plans starting at $5, with additional services available via Apify Actors. The APIs return predictable, structured JSON designed for integration with AI agents and applications.
image: https://cleanpayload.com/icons/cleanpayload-logo-500.png
layout: provider
modified: '2026-12-21'
name: CleanPayload
nav: Providers
network: true
overview: 'CleanPayload is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, JSON, and Developers.


  The CleanPayload catalog on APIs.io includes 1 Spectral governance ruleset.


  CleanPayload''s developer surface includes changelog, documentation, and 11 more developer resources.'
plans:
- name: CleanPayload Plans Pricing
  plan_count: 4
  slug: cleanpayload-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: CleanPayload API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: cleanpayload-com-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 23.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.01
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CleanPayload Domain Security
  slug: cleanpayload-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cleanpayload-com
tags:
- Company
- Data
- JSON
- Developers
website: https://cleanpayload.com
---
