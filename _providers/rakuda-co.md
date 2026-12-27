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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/rakuda-co/llms/rakuda-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rakuda-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/rakuda-co/well-known/rakuda-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rakuda-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/rakuda-co/hosts/rakuda-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rakuda-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/rakuda-co/vendors/rakuda-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rakuda-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rakuda.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rakuda.co/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://rakuda.co/news
- group: auth
  href: https://artifacts.apis.io/rakuda-co/security/rakuda-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rakuda-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rakuda.co/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://atlas.rakuda.co/mcp
  - status: 200
    url: https://rakuda.co/
  reason: partner-login
  state: gated
created: '2026-11-22'
description: Rakuda is an AI‑native platform operated by 株式会社COMON CENTER, aimed at easing daily business tasks in recruitment and HR. It offers the Rakuda Atlas product to support human‑resource workflows, focusing on quiet UI, reliable data, and paced integration for enterprises.
image: https://rakuda.co/og/default.png
layout: provider
modified: '2026-11-22'
name: Rakuda Co.
nav: Providers
network: true
overview: Rakuda Co. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, Applicant Tracking, AI Platform, and B2B SaaS.
random_paper: 7
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 8.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rakuda Co. Domain Security
  slug: rakuda-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rakuda-co
tags:
- CRM
- Applicant Tracking
- AI Platform
- B2B SaaS
website: https://rakuda.co/
---
