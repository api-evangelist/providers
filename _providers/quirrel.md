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
- description: Quirrel provides a JavaScript and TypeScript SDK for enqueuing, scheduling, retrying, and managing background jobs in serverless and containerized applications. The Queue API exposes methods such as e
  name: Quirrel
  slug: quirrel
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/quirrel/plans/quirrel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quirrel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quirrel/rate-limits/quirrel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quirrel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quirrel/finops/quirrel-finops.yml
  title: ''
  type: FinOps
  url: finops/quirrel-finops.yml
- group: other
  title: Netlify
  type: ParentCompany
  url: https://apis.io/providers/netlify/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/quirrel-dev/quirrel/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/quirrel-dev/quirrel/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/quirrel-dev/quirrel/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/quirrel-dev/quirrel/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/quirrel-dev/quirrel/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/quirrel-dev/quirrel/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/quirrel/security/quirrel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quirrel-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quirrel
- group: company
  title: ''
  type: Website
  url: https://quirrel.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quirrel.dev
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/quirrel-dev/quirrel
- group: other
  title: ''
  type: Acquisition
  url: https://www.netlify.com/blog/quirrel-is-joining-netlify/
created: '2026-03-27'
description: Quirrel is an open source job queueing and workflow scheduling service designed for serverless and containerized JavaScript and TypeScript applications. It enables developers to enqueue, schedule, retry, and orchestrate background jobs in environments such as Next.js, Blitz.js, Redwood, Remix, SvelteKit, Nuxt.js, Express, Vercel, and Netlify Functions. Quirrel was acquired by Netlify in 2022 and remains available as an open source project.
finops:
- has_sources: false
  method: generated
  name: Quirrel Finops
  primary_unit: request
  service_category: API
  slug: quirrel-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quirrel.png
layout: provider
modified: '2026-04-28'
name: Quirrel
nav: Providers
network: true
overview: 'Quirrel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, Job Queues, Workflow Automation, Background Jobs, and Serverless.


  Quirrel''s developer surface includes documentation and 15 more developer resources.'
plans:
- name: Quirrel Plans Pricing
  plan_count: 3
  slug: quirrel-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Quirrel Rate Limits
  slug: quirrel-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: base
      contribution: 8.51
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 14.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.31
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 22.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quirrel/quirrel-2026-06-20T192437.png
security:
- kind: domain-security
  name: Quirrel Domain Security
  slug: quirrel-domain-security
  summary_line: TLSv1.3 · HSTS
slug: quirrel
tags:
- Developer Tools
- Job Queues
- Workflow Automation
- Background Jobs
- Serverless
- Scheduling
website: https://quirrel.dev
---
