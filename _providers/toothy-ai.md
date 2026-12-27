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
  href: https://artifacts.apis.io/toothy-ai/plans/toothy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toothy-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/toothy-ai/hosts/toothy-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/toothy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/toothy-ai/vendors/toothy-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/toothy-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/toothy-ai/security/toothy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toothy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.toothy.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://toothy.ai/#pricing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/toothy-ai/
coverage:
  checked: '2026-12-24'
  detail: Toothy AI sells dental insurance verification and billing as a managed service behind demo bookings and a customer login at clinic.toothy.ai; its client-rendered site publishes no API docs, llms.txt, spec or SDK, and every non-root path returns the homepage shell.
  evidence:
  - status: 200
    url: https://toothy.ai/
  - status: 404
    url: https://toothy.ai/llms.txt
  - status: 200
    url: https://toothy.ai/docs
  - status: 404
    url: https://clinic.toothy.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Toothy AI provides AI‑powered dental insurance verification, billing, and revenue‑cycle management services to dental practices. The platform automates eligibility checks, claim submission, payment posting, and AR follow‑up, and offers dashboards and daily reports for tracking collections and denials.
image: https://lovable.dev/opengraph-image-p98pqg.png
layout: provider
modified: '2026-12-24'
name: Toothy AI
nav: Providers
network: true
overview: 'Toothy AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dental Insurance Verification, Dental Billing, Revenue Cycle Management, and Dental Practice Automation.


  Toothy AI''s developer surface includes pricing and 6 more developer resources.'
plans:
- name: Toothy AI Plans Pricing
  plan_count: 2
  slug: toothy-ai-plans-pricing
random_paper: 6
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 7.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toothy AI Domain Security
  slug: toothy-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: toothy-ai
tags:
- Dental Insurance Verification
- Dental Billing
- Revenue Cycle Management
- Dental Practice Automation
website: https://www.toothy.ai/
---
