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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/rxinfo-ai/plans/rxinfo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rxinfo-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rxinfo-ai/llms/rxinfo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rxinfo-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/rxinfo-ai/hosts/rxinfo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rxinfo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rxinfo-ai/vendors/rxinfo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rxinfo-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rxinfo.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rxinfo.ai/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://rxinfo.ai/pricing/
- group: auth
  href: https://artifacts.apis.io/rxinfo-ai/security/rxinfo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rxinfo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rxinfo.ai/
coverage:
  checked: '2026-11-23'
  detail: No public API documentation or machine‑readable contract was found on the provider’s site or API host.
  evidence:
  - status: 0
    url: https://api.rxinfo.ai/
  - status: 200
    url: https://rxinfo.ai/
  reason: no-developer-program
  state: none
created: '2026-11-23'
description: RxInfo.ai is a free pharmaceutical intelligence platform that aggregates and presents drug pricing, pipeline, and clinical data sourced from public government databases such as CMS, FDA, and NIH. It offers tools for drug lookup, generic timeline, pricing analysis, and pipeline tracking, aiming to make drug cost information transparent and accessible without paywalls or affiliations. The service is part of the BuiltForAI ecosystem and connects to a network of related health data sites.
layout: provider
modified: '2026-11-23'
name: RxInfo.ai
nav: Providers
network: true
overview: 'RxInfo.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Pharmaceuticals, Data, and Open Data.


  RxInfo.ai''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: RxInfo.ai Plans Pricing
  plan_count: 0
  slug: rxinfo-ai-plans-pricing
random_paper: 29
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 9.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RxInfo.ai Domain Security
  slug: rxinfo-ai-domain-security
  summary_line: TLSv1.3
slug: rxinfo-ai
tags:
- Healthcare
- Pharmaceuticals
- Data
- Open Data
website: https://rxinfo.ai/
---
