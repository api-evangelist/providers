---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Torq REST API allows programmatic management of workspace resources including workflows, users, secrets, triggers, and webhooks. API keys are workspace-scoped and support both US and EU regional e
  name: Torq REST API
  slug: torq-rest-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/torq/security/torq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://torq.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.torq.io/docs/what-is-torq
- group: docs
  title: ''
  type: APIReference
  url: https://developers.torq.io/apidocs/overview
- group: other
  title: ''
  type: KnowledgeBase
  url: https://kb.torq.io/en/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/torqio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/torqio/
- group: other
  title: ''
  type: X
  url: https://x.com/torq_io
- group: company
  title: ''
  type: Blog
  url: https://torq.io/blog/
- group: build
  title: ''
  type: Integrations
  url: https://torq.io/integrations/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.torq.io/
- group: commercial
  href: https://artifacts.apis.io/torq/plans/torq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/torq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/torq/rate-limits/torq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/torq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/torq/finops/torq-finops.yml
  title: ''
  type: FinOps
  url: finops/torq-finops.yml
created: 2026-06-13
description: Torq is an enterprise-grade AI-driven hyper-automation security platform that enables security operations teams to triage, investigate, and respond to threats at machine speed. The REST API provides programmatic management of workspace resources including workflows, users, secrets, triggers, webhooks, and automated incident response playbooks. Torq supports no-code, low-code, and full-code security automation with 300+ integrations and regional endpoints in the US and EU.
finops:
- has_sources: false
  method: generated
  name: Torq Finops
  primary_unit: ''
  service_category: ''
  slug: torq-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/torq.png
jsonld:
- class_count: 36
  name: Torq Context
  property_count: 0
  slug: torq-context
layout: provider
modified: '2026-06-13'
name: Torq
nav: Providers
network: true
overview: 'Torq is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Security Automation, SOAR, Hyper-Automation, Security Orchestration, and Incident Response.


  The Torq catalog on APIs.io includes 1 JSON-LD context.


  Torq''s developer surface includes documentation, API reference, engineering blog, and 11 more developer resources.'
plans:
- name: Torq Plans Pricing
  plan_count: 3
  slug: torq-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Torq Rate Limits
  slug: torq-rate-limits
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 25.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 24.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/torq/torq-2026-06-20T195501.png
security:
- kind: domain-security
  name: Torq Domain Security
  slug: torq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: torq
tags:
- Security Automation
- SOAR
- Hyper-Automation
- Security Orchestration
- Incident Response
- No-Code
- AI SOC
- Workflows
- Playbooks
- Security Operations
website: https://torq.io/
---
