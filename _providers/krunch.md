---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
  href: https://artifacts.apis.io/krunch/plans/krunch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/krunch-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.krunchdata.io/
- group: operate
  title: ''
  type: Contact
  url: https://calendly.com/jordan-chung/krunch-demo
- group: auth
  href: https://artifacts.apis.io/krunch/security/krunch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krunch-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/krunch/llms/krunch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/krunch-llms.txt
coverage:
  checked: '2026-08-13'
  detail: Krunch ships software only as client engagements - its entire public surface is one Next.js marketing page whose only link is a Calendly booking URL, and every docs, developer, pricing and contract path on it returns 404 with no api., docs. or developer.krunchdata.io host in DNS to try instead.
  evidence:
  - status: 200
    url: https://www.krunchdata.io/
  - status: 404
    url: https://www.krunchdata.io/developers
  - status: 404
    url: https://www.krunchdata.io/openapi.json
  - status: 404
    url: https://www.krunchdata.io/.well-known/agent-card.json
  - status: 404
    url: https://www.krunchdata.io/llms.txt
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Krunch is an on-demand product studio that delivers product management, engineering, and marketing as a service, using AI and code to compress the build cycle for its clients. The team was accepted into the 500 Startup Accelerator program in Silicon Valley and markets prior engagements with Alibaba, Google, Camunda, New Relic, Polkadot, and Bowtie. Krunch operates as a services agency rather than an API provider - as of this enrichment pass it publishes a single-page marketing site with a Calendly booking link and no public developer portal, documentation, API reference, SDKs, or machine-readable API artifacts of any kind.
image: https://www.krunchdata.io/favicon.ico
layout: provider
modified: '2026-08-13'
name: Krunch
nav: Providers
network: true
overview: Krunch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Services, Product Management, and Engineering.
plans:
- name: Krunch Plans Pricing
  plan_count: 0
  slug: krunch-plans-pricing
random_paper: 11
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.43
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance: null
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
screenshot: https://apis.io/screenshots/krunch/krunch-2026-08-07T171340.png
security:
- kind: domain-security
  name: Krunch Domain Security
  slug: krunch-domain-security
  summary_line: TLSv1.3 · HSTS
slug: krunch
tags:
- Company
- Consulting
- Services
- Product Management
- Engineering
- Marketing
- Artificial Intelligence
- Agency
website: https://www.krunchdata.io/
---
