---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/salesform/hosts/salesform-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/salesform-hosts.yml
- group: auth
  href: https://artifacts.apis.io/salesform/security/salesform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesform-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salesform.com
created: '2026-12-23'
description: Salesform is a New York-based B2B sales software company (Y Combinator Summer 2020, founded 2020) whose product qualifies, routes, and converts inbound leads, such as demo requests, while syncing two ways with a company's existing sales stack. It uses native lead enrichment to improve routing rules and automated replies so sales teams can meet target customers faster. Its website, salesform.com, is a Webflow-hosted site that failed the TLS handshake when checked on 2026-12-23; no public API, developer portal or documentation was found.
image: https://bookface-images.s3.amazonaws.com/small_logos/bf9c6f8f709c1786b678a07616d48a5c0487ecab.png
layout: provider
modified: '2026-12-23'
name: Salesform
nav: Providers
network: true
overview: Salesform is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Sales, Lead Routing, and Lead Qualification.
random_paper: 12
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Salesform Domain Security
  slug: salesform-domain-security
  summary_line: DMARC
slug: salesform
tags:
- Company
- B2B
- Sales
- Lead Routing
- Lead Qualification
- Inbound Leads
- CRM
website: https://salesform.com
---
