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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/wsender-io/plans/wsender-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wsender-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/wsender-io/hosts/wsender-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wsender-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wsender-io/security/wsender-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wsender-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wsender.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.wsender.io/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://wsender.io/tariffs
- group: company
  title: ''
  type: Blog
  url: https://wsender.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wsender.io/agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wsender.io/policy
coverage:
  checked: '2026-11-29'
  detail: Documentation at https://api.wsender.io/docs provides only a Swagger UI HTML page without a downloadable OpenAPI spec.
  evidence:
  - status: 200
    url: https://api.wsender.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: WSender provides a cloud‑based business mailing service that enables companies to send promotional, service and informational messages through popular messengers such as WhatsApp and Telegram. Users can create mailings in just two clicks without needing to store phone numbers or install additional software. The platform includes AI‑assisted message composition, analytics on delivery and read rates, and supports free and paid plans for varying volumes. Founded in 2020, WSender serves over 200 000 users and has delivered more than 900 million messages worldwide.
image: https://wsender.io/images/opengraph-main.jpg
layout: provider
modified: '2026-11-29'
name: WSender
nav: Providers
network: true
overview: 'WSender is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, Business, Marketing, and Artificial Intelligence.


  WSender''s developer surface includes documentation, pricing, engineering blog, and 6 more developer resources.'
plans:
- name: WSender Plans Pricing
  plan_count: 3
  slug: wsender-io-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 19.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 9.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: domain-security
  name: WSender Domain Security
  slug: wsender-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: wsender-io
tags:
- Company
- Messaging
- Business
- Marketing
- Artificial Intelligence
website: https://wsender.io/
---
