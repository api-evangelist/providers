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
  - '{''url'': ''https://www.defer.run'', ''status'': 301, ''note'': ''declared website redirects to https://digger.tools/?ref=defer.run — a different registrable domain (defer.run -> digger.tools), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Defer platform exposes a TypeScript SDK for declaring deferred functions and a managed control plane that schedules, queues, retries, and observes their execution. Functions are defined with decor
  name: Defer Platform
  slug: defer-platform
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/defer/plans/defer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/defer/rate-limits/defer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/defer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/defer/finops/defer-finops.yml
  title: ''
  type: FinOps
  url: finops/defer-finops.yml
- group: auth
  href: https://artifacts.apis.io/defer/security/defer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defer-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/defer-inc
- group: company
  title: ''
  type: Website
  url: https://www.defer.run
- group: docs
  title: ''
  type: Documentation
  url: https://docs.defer.run
- group: build
  title: ''
  type: GitHub
  url: https://github.com/defer-run
created: '2026-03-27'
description: Defer was a TypeScript-first background job and workflow automation platform for Node.js applications that let developers schedule, queue, and orchestrate serverless functions with built-in retries, throttling, concurrency controls, and scheduled (CRON) execution. Defer integrated with frameworks such as Next.js, Remix, and SvelteKit through an SDK and a managed control plane. The defer.run service has since transitioned and the defer.run domain currently redirects to digger.tools; this entry preserves the historical profile and links to the surviving documentation, GitHub organization, and references.
finops:
- has_sources: false
  method: generated
  name: Defer Finops
  primary_unit: request
  service_category: API
  slug: defer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/defer.png
layout: provider
modified: '2026-04-28'
name: Defer
nav: Providers
network: true
overview: 'Defer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Background Jobs, Cron, Node.js, Queues, and Scheduling.


  Defer''s developer surface includes documentation, GitHub presence, and 6 more developer resources.'
plans:
- name: Defer Plans Pricing
  plan_count: 3
  slug: defer-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Defer Rate Limits
  slug: defer-rate-limits
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.71
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/defer/defer-2026-10-11T185051.png
security:
- kind: domain-security
  name: Defer Domain Security
  slug: defer-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: defer
tags:
- Background Jobs
- Cron
- Node.js
- Queues
- Scheduling
- Serverless
- TypeScript
- Workflow Automation
website: https://www.defer.run
---
