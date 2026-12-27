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
- group: agent
  href: https://artifacts.apis.io/ripjar/llms/ripjar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ripjar-llms.txt
- group: other
  href: https://artifacts.apis.io/ripjar/hosts/ripjar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ripjar-hosts.yml
- group: other
  href: https://artifacts.apis.io/ripjar/vendors/ripjar-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ripjar-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ripjar.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://ripjar.com/news/ripjar-appoints-matt-mills-as-ceo
- group: company
  title: ''
  type: Blog
  url: https://ripjar.com/blog/what-is-the-fatf/
- group: auth
  href: https://artifacts.apis.io/ripjar/security/ripjar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ripjar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ripjar.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://support.ripjar.com/mcp
  - status: 200
    url: https://ripjar.com
  - status: 403
    url: https://equityzen.com/company/ripjar
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Ripjar provides a financial crime and risk screening platform that aggregates sanctions, politically exposed persons, watchlists and adverse media into a dynamic, entity‑centric view for financial institutions and corporates. Its products, including Ripjar Screening, Screening Assistant and Ripjar Labyrinth, use AI to triage alerts and investigate threats, aiming to reduce false positives and improve screening efficiency.
image: https://ripjar.com/wp-content/uploads/2026/07/ripjar-share.webp
layout: provider
modified: '2026-12-20'
name: Ripjar
nav: Providers
network: true
overview: 'Ripjar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Crime, AML Screening, Risk Intelligence, AI Screening, and Compliance Technology.


  Ripjar''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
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
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ripjar Domain Security
  slug: ripjar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ripjar
tags:
- Financial Crime
- AML Screening
- Risk Intelligence
- AI Screening
- Compliance Technology
- Entity‑Centric Risk
website: https://ripjar.com
---
