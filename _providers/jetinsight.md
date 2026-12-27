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
  href: https://artifacts.apis.io/jetinsight/hosts/jetinsight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jetinsight-hosts.yml
- group: other
  href: https://artifacts.apis.io/jetinsight/vendors/jetinsight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jetinsight-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jetinsight.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jetinsight.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.jetinsight.com
- group: auth
  href: https://artifacts.apis.io/jetinsight/security/jetinsight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetinsight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jetinsight.com/
coverage:
  checked: '2026-12-17'
  detail: Developer portal redirects to a sign‑in page requiring authentication, blocking access to API documentation.
  evidence:
  - status: 302
    url: https://portal.jetinsight.com
  reason: auth-required
  state: gated
created: '2026-12-17'
description: 'JetInsight is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by first-round-capital) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-17'
name: JetInsight
nav: Providers
network: true
overview: JetInsight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 1
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 7.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 26.8
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: JetInsight Domain Security
  slug: jetinsight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jetinsight
tags:
- Company
website: https://www.jetinsight.com/
---
