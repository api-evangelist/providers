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
api_count: 1
apis:
- description: MantleKit MCP API documented at the developer portal.
  name: MantleKit API
  slug: mantlekit-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mantlekit-dev/plans/mantlekit-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mantlekit-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mantlekit-dev/llms/mantlekit-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mantlekit-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/mantlekit-dev/hosts/mantlekit-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mantlekit-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mantlekit-dev/vendors/mantlekit-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mantlekit-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://mantlekit.dev/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://mantlekit.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://mantlekit.dev/kb/getting-started
- group: auth
  href: https://artifacts.apis.io/mantlekit-dev/security/mantlekit-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mantlekit-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mantlekit.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://mantlekit.dev/mcp/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mantlekit.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mantlekit.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mantlekit.dev/privacy
- group: company
  title: ''
  type: Blog
  url: https://mantlekit.dev/blog
- group: operate
  title: ''
  type: Support
  url: https://mantlekit.dev/support
coverage:
  checked: '2026-11-18'
  detail: Developer portal provides MCP docs but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract is published.
  evidence:
  - status: 404
    url: https://api.mantlekit.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: MantleKit is a production‑ready Next.js SaaS boilerplate that provides a full stack including authentication, payments, ecommerce, CMS, admin tools, support tickets, analytics, and a variety of polished themes. It enables developers, freelancers, and agencies to launch serious products quickly without rebuilding common infrastructure, offering built‑in modules for launch readiness, content management, and operational tooling.
image: https://mantlekit.dev/images/2.png
layout: provider
modified: '2026-11-17'
name: MantleKit
nav: Providers
network: true
overview: 'MantleKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Boilerplate, Next.js, Open Source, and Developer Tools.


  MantleKit''s developer surface includes changelog, getting-started guide, API reference, pricing, engineering blog, support, and 9 more developer resources.'
plans:
- name: MantleKit Plans Pricing
  plan_count: 4
  slug: mantlekit-dev-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 25.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.92
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mantlekit-dev/mantlekit-dev-2026-12-08T230149.png
security:
- kind: domain-security
  name: MantleKit Domain Security
  slug: mantlekit-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mantlekit-dev
tags:
- Software-as-a-Service
- Boilerplate
- Next.js
- Open Source
- Developer Tools
- Company
website: https://mantlekit.dev/
---
