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
- description: API documentation portal for MagicPod test automation platform.
  name: MagicPod API
  slug: magicpod-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/magicpod/vendors/magicpod-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magicpod-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/magicpod/plans/magicpod-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magicpod-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/magicpod/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/magicpod/hosts/magicpod-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magicpod-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magicpod.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://magicpod.com/support/
- group: auth
  title: ''
  type: Security
  url: https://magicpod.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magicpod.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://magicpod.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://magicpod.com/news/
- group: start
  title: ''
  type: Login
  url: https://magicpod.com/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.magicpod.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.magicpod.com/
- group: auth
  href: https://artifacts.apis.io/magicpod/security/magicpod-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magicpod-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magicpod.com/
coverage:
  checked: '2026-12-16'
  detail: Developer portal at https://portal.magicpod.com/ serves a JavaScript‑rendered SPA with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://portal.magicpod.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: MagicPod provides an AI‑powered test automation platform for web and mobile applications. It offers a no‑code interface that integrates with generative AI tools such as Claude to accelerate release cycles. The service supports both browser‑based and mobile app testing, enabling teams to create, run, and maintain automated tests without programming expertise.
image: https://magicpod.com/themes/magic-pod/images/OGP-ja.png
layout: provider
modified: '2026-12-15'
name: MagicPod
nav: Providers
network: true
overview: 'MagicPod is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Test Automation, No-Code, and Software-as-a-Service.


  MagicPod''s developer surface includes support, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: MagicPod Plans Pricing
  plan_count: 3
  slug: magicpod-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 23.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MagicPod Domain Security
  slug: magicpod-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: magicpod
tags:
- Company
- Artificial Intelligence
- Test Automation
- No-Code
- Software-as-a-Service
website: https://magicpod.com/
---
