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
- description: Repurpose provides a social‑media automation platform with APIs for content publishing and analytics.
  name: Repurpose API
  slug: repurpose-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/repurpose/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/repurpose/hosts/repurpose-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/repurpose-hosts.yml
- group: other
  href: https://artifacts.apis.io/repurpose/vendors/repurpose-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/repurpose-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.repurpose.io/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dev.repurpose.io/privacy
- group: start
  title: ''
  type: Login
  url: https://my.repurpose.io/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.repurpose.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.repurpose.io/
- group: auth
  href: https://artifacts.apis.io/repurpose/security/repurpose-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repurpose-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://repurpose.io
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.repurpose.io/openapi.json
  - status: 404
    url: https://dev.repurpose.io/openapi.json
  - status: 404
    url: https://dev.repurpose.io/swagger.json
  - status: 404
    url: https://dev.repurpose.io/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Repurpose is a social‑media automation platform that lets creators, businesses and agencies automatically republish their content across dozens of channels such as YouTube, TikTok, Instagram, Facebook, LinkedIn, X, Snapchat and more. The service offers a link‑in‑bio tool, analytics dashboards, and a free tier with ten posts per platform, helping users increase reach, save time and track performance without manual re‑uploading.
image: https://repurpose.io/wp-content/uploads/2021/08/Main-Repurpose-Logo-no-space-around.png
layout: provider
modified: '2026-12-20'
name: Repurpose
nav: Providers
network: true
overview: 'Repurpose is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Automation, Software-as-a-Service, and Marketing.


  Repurpose''s developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 15.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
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
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Repurpose Domain Security
  slug: repurpose-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: repurpose
tags:
- Company
- Social Media
- Automation
- Software-as-a-Service
- Marketing
- Content
website: https://repurpose.io
---
