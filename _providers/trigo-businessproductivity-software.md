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
api_count: 1
apis:
- description: Trigo Vision Ltd. provides AI-powered computer vision solutions for retail, focusing on loss prevention, autonomous checkout, and retail intelligence.
  name: Trigo Retail API
  slug: trigo-retail-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/trigo-businessproductivity-software/llms/trigo-businessproductivity-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trigo-businessproductivity-software-llms.txt
- group: other
  href: https://artifacts.apis.io/trigo-businessproductivity-software/hosts/trigo-businessproductivity-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trigo-businessproductivity-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/trigo-businessproductivity-software/vendors/trigo-businessproductivity-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trigo-businessproductivity-software-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.trigoretail.com/category/news/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trigoretail.com/
- group: auth
  href: https://artifacts.apis.io/trigo-businessproductivity-software/security/trigo-businessproductivity-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trigo-businessproductivity-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trigoretail.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trigoretail.com/privacy-notice/
coverage:
  checked: '2026-12-18'
  detail: Documentation pages require login and render via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 302
    url: https://docs.trigoretail.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Trigo Vision Ltd. provides AI-powered computer vision solutions for retail, focusing on loss prevention, autonomous checkout, and retail intelligence. Founded in 2018, the company leverages non‑biometric data to ensure privacy while delivering actionable insights across more than 15 countries. Their platform processes millions of shopping activities daily, helping retailers reduce shrinkage and improve customer experience.
image: https://www.trigoretail.com/wp-content/uploads/2025/04/Group.png
layout: provider
modified: '2026-12-17'
name: Trigo Vision Ltd.
nav: Providers
network: true
overview: 'Trigo Vision Ltd. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Retail, Vision, and Loss Prevention.


  Trigo Vision Ltd.''s developer surface includes documentation and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 10.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trigo Vision Ltd. Domain Security
  slug: trigo-businessproductivity-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trigo-businessproductivity-software
tags:
- Company
- Artificial Intelligence
- Retail
- Vision
- Loss Prevention
website: https://trigoretail.com
---
