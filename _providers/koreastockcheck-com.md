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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for KoreaStockCheck subscription service.
  name: KoreaStockCheck API
  slug: api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/koreastockcheck-com/plans/koreastockcheck-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koreastockcheck-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/koreastockcheck-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/koreastockcheck-com/llms/koreastockcheck-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koreastockcheck-com-llms.txt
- group: other
  href: https://artifacts.apis.io/koreastockcheck-com/hosts/koreastockcheck-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koreastockcheck-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/koreastockcheck-com/vendors/koreastockcheck-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koreastockcheck-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://koreastockcheck.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koreastockcheck.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mcp.koreastockcheck.com/pricing
- group: start
  title: ''
  type: Login
  url: https://mcp.koreastockcheck.com/login
- group: auth
  href: https://artifacts.apis.io/koreastockcheck-com/security/koreastockcheck-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koreastockcheck-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koreastockcheck.com/
created: '2026-11-14'
description: KoreaStockCheck provides independent, subscription‑based research on Korean corporate filings. It aggregates public DART and KRX data, adds English labels and filing‑pattern classifications, and alerts subscribers to significant events. The service is informational only and does not offer investment advice.
image: https://koreastockcheck.com/assets/og-v2.jpg
layout: provider
modified: '2026-11-14'
name: KoreaStockCheck
nav: Providers
network: true
overview: 'KoreaStockCheck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include filing research, Korean disclosures, Dart, and KRX.


  KoreaStockCheck''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: KoreaStockCheck Plans Pricing
  plan_count: 1
  slug: koreastockcheck-com-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koreastockcheck-com/koreastockcheck-com-2026-12-08T223349.png
security:
- kind: domain-security
  name: KoreaStockCheck Domain Security
  slug: koreastockcheck-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: koreastockcheck-com
tags:
- filing research
- Korean disclosures
- Dart
- KRX
website: https://koreastockcheck.com/
---
