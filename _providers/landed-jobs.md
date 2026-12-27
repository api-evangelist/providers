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
api_count: 1
apis:
- description: API for Landed job application platform, documented at the Guides page.
  name: Landed Jobs API
  slug: landed-jobs-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/landed-jobs/plans/landed-jobs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/landed-jobs-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/landed-jobs/llms/landed-jobs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/landed-jobs-llms.txt
- group: other
  href: https://artifacts.apis.io/landed-jobs/hosts/landed-jobs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/landed-jobs-hosts.yml
- group: other
  href: https://artifacts.apis.io/landed-jobs/vendors/landed-jobs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/landed-jobs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.landed.jobs/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.landed.jobs/help
- group: auth
  title: ''
  type: Security
  url: https://www.landed.jobs/jobs/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.landed.jobs/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.landed.jobs/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.landed.jobs/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.landed.jobs/help/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://www.landed.jobs/resources/guides
- group: auth
  href: https://artifacts.apis.io/landed-jobs/security/landed-jobs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landed-jobs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://landed.jobs/
coverage:
  checked: '2026-11-14'
  detail: Documentation pages are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.landed.jobs/resources/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Landed is an AI‑powered job‑application platform that automatically finds suitable roles, tailors resumes and cover letters, and submits applications on behalf of users. It monitors thousands of startup career pages, supports remote and specialized roles across robotics, AI, climate tech and more, and offers integrations with popular AI assistants like Claude and Cursor. The service aims to accelerate job searches, increase interview rates, and streamline the application workflow for tech professionals.
image: https://www.landed.jobs/opengraph-image?e13c0a17cb0d6200
layout: provider
modified: '2026-11-14'
name: Landed
nav: Providers
network: true
overview: 'Landed is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Job Search, Automation, Remote Work, and Startups.


  Landed''s developer surface includes support, pricing, getting-started guide, documentation, and 10 more developer resources.'
plans:
- name: Landed Plans Pricing
  plan_count: 3
  slug: landed-jobs-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 23.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Landed Domain Security
  slug: landed-jobs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: landed-jobs
tags:
- Artificial Intelligence
- Job Search
- Automation
- Remote Work
- Startups
website: https://landed.jobs/
---
