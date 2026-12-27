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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/opencase-com/plans/opencase-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opencase-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.opencase.com/trust
- group: agent
  href: https://artifacts.apis.io/opencase-com/llms/opencase-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opencase-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/opencase-com/well-known/opencase-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opencase-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/opencase-com/hosts/opencase-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opencase-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/opencase-com/vendors/opencase-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opencase-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/opencase-com/security/opencase-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opencase-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/opencase-com/security/opencase-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencase-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opencase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.opencase.com/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opencase.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.opencase.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opencase.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.opencase.com/blog
coverage:
  checked: '2026-11-20'
  detail: API documentation at https://api.opencase.com/docs is a JavaScript‑rendered Swagger UI with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://api.opencase.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: OpenCase provides a legal AI platform that assists lawyers with research, drafting, citation, and document review. The service integrates daily PACER dockets, offers AI-powered contract review, time tracking, and litigation support tools, targeting solo attorneys and small firms. It emphasizes source citation and aims to improve legal workflow efficiency through frontier AI technology.
image: https://www.opencase.com/Logo.png
layout: provider
modified: '2026-11-19'
name: OpenCase
nav: Providers
network: true
overview: 'OpenCase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Software-as-a-Service, Litigation Support, and Document Automation.


  OpenCase''s developer surface includes documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: OpenCase Plans Pricing
  plan_count: 4
  slug: opencase-com-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 20.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.35
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenCase Domain Security
  slug: opencase-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: OpenCase Trust Center
  slug: opencase-com-trust-center
  summary_line: SOC 2, ISO 27001
slug: opencase-com
tags:
- Legal Tech
- Artificial Intelligence
- Software-as-a-Service
- Litigation Support
- Document Automation
website: https://opencase.com/
---
