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
- description: API reference not publicly machine‑readable; no OpenAPI/AsyncAPI/GraphQL spec discovered.
  name: Landit API
  slug: landit-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/landit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/landit/hosts/landit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/landit-hosts.yml
- group: other
  href: https://artifacts.apis.io/landit/vendors/landit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/landit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/landit/security/landit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landit-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.landit.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.landit.com/terms_of_use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.landit.com/privacy_policy
- group: company
  title: ''
  type: Blog
  url: https://www.landit.com/news/
- group: operate
  title: ''
  type: Support
  url: https://app.landit.com/login
coverage:
  checked: '2026-11-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract discovered despite public docs.
  evidence:
  - status: 404
    url: https://api.landit.com/openapi.json
  - status: 404
    url: https://api.landit.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Landit provides a technology platform that democratizes career development through personalized coaching and AI‑driven pathing. Their mission is to drive performance and career success for individuals and organizations across 40+ countries, partnering with Fortune 500 companies and non‑profits. The platform offers one‑to‑one coaching, multilingual support, and data‑driven insights to improve engagement, retention, and leadership outcomes.
layout: provider
modified: '2026-11-29'
name: Landit
nav: Providers
network: true
overview: 'Landit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Career Development, Coaching, Artificial Intelligence, and Talent Management.


  Landit''s developer surface includes documentation, engineering blog, support, and 6 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/landit/landit-2026-12-08T223917.png
security:
- kind: domain-security
  name: Landit Domain Security
  slug: landit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: landit
tags:
- Company
- Career Development
- Coaching
- Artificial Intelligence
- Talent Management
---
