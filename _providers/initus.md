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
  href: https://artifacts.apis.io/initus/plans/initus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/initus-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/initus/llms/initus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/initus-llms.txt
- group: other
  href: https://artifacts.apis.io/initus/hosts/initus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/initus-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://initus.io/blog
- group: auth
  href: https://artifacts.apis.io/initus/security/initus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/initus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://initus.io/
coverage:
  checked: '2026-10-21'
  detail: The homepage returns HTML and JavaScript without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://initus.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-20'
description: Initus provides AI-powered integration and workflow automation solutions, enabling seamless system connections, data migration, and intelligent process orchestration for businesses. Their cloud-based platform combines consulting, a proprietary toolkit, and AI-driven automation to design, implement, and manage complex integrations, helping enterprises accelerate digital transformation and improve operational efficiency.
image: https://initus.io/wp-content/uploads/2026/04/Initus.io-Homepage-featured-image.jpg
layout: provider
modified: '2026-10-20'
name: Initus
nav: Providers
network: true
overview: 'Initus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, Workflow Automation, Artificial Intelligence, Consulting, and ERP.


  Initus'' developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Initus Plans Pricing
  plan_count: 14
  slug: initus-plans-pricing
random_paper: 28
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/initus/initus-2026-11-03T133813.png
security:
- kind: domain-security
  name: Initus Domain Security
  slug: initus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: initus
tags:
- Integration
- Workflow Automation
- Artificial Intelligence
- Consulting
- ERP
- CRM
- E-Commerce
website: https://initus.io/
---
