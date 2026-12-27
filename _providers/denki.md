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
  href: https://artifacts.apis.io/denki/plans/denki-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/denki-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/denki/security/denki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/denki-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://denki.ai
- group: company
  title: ''
  type: Blog
  url: https://denki.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://denki.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://denki.ai/contact
created: '2026-07-17'
description: Denki is a full-stack AI financial audit firm that automates internal audit work — planning, control testing, evidence collection, walkthrough interviews, and documentation — so teams can comply with financial regulations such as SOX 404 and BSA/AML. Its Tracer agent links general ledger, sub-ledgers, ERP, and payments data into a single audit trail, detecting anomalies early and producing ready-to-share audit packs. Denki works alongside existing systems such as AuditBoard, Workiva, and ERPs, and is built for audit teams at pre-IPO and publicly listed companies. Founded in 2025 by brothers Felipe and David Jin Li, Denki is a Y Combinator (F25) company that raised $4.1M led by Base10 Partners and Shine Capital.
image: https://denki.ai/favicon.ico
layout: provider
modified: '2026-07-18'
name: Denki
nav: Providers
network: true
overview: 'Denki is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Audit, Compliance, Artificial Intelligence, and Audit Automation.


  Denki''s developer surface includes engineering blog, pricing, support, and 3 more developer resources.'
plans:
- name: Denki Plans Pricing
  plan_count: 3
  slug: denki-plans-pricing
random_paper: 3
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 13.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.07
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/denki/denki-2026-07-25T211718.png
security:
- kind: domain-security
  name: Denki Domain Security
  slug: denki-domain-security
  summary_line: TLSv1.3 · DMARC
slug: denki
tags:
- Company
- Financial Audit
- Compliance
- Artificial Intelligence
- Audit Automation
- GRC
- Fintech
- SOX
website: https://denki.ai
---
