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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/wals-pro/llms/wals-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wals-pro-llms.txt
- group: auth
  href: https://artifacts.apis.io/wals-pro/well-known/wals-pro-shopcart-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wals-pro-shopcart-security.txt
- group: auth
  href: https://artifacts.apis.io/wals-pro/well-known/wals-pro-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wals-pro-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/wals-pro/well-known/wals-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wals-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/wals-pro/hosts/wals-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wals-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/wals-pro/vendors/wals-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wals-pro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wals.pro/policies/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wals.pro/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://wals.pro/blogs/news
- group: auth
  href: https://artifacts.apis.io/wals-pro/security/wals-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wals-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wals.pro/
coverage:
  checked: '2026-11-28'
  detail: The provider's website renders content via JavaScript, preventing machine‑readable discovery of API specifications.
  evidence:
  - status: 200
    url: https://wals.pro/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: 'wals-pro is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://wals.pro/cdn/shop/files/MicrosoftTeams-image_18_1200x636.jpg?v=1681825070
layout: provider
modified: '2026-11-28'
name: wals.pro
nav: Providers
network: true
overview: wals.pro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include ERP Integration, weclapp Partner, and Plugins.
random_paper: 21
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 9.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: wals.pro Domain Security
  slug: wals-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wals-pro
tags:
- ERP Integration
- weclapp Partner
- Plugins
website: https://wals.pro/
---
