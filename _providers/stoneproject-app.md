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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/stoneproject-app/plans/stoneproject-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stoneproject-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/stoneproject-app/llms/stoneproject-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stoneproject-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/stoneproject-app/well-known/stoneproject-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stoneproject-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/stoneproject-app/hosts/stoneproject-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stoneproject-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/stoneproject-app/vendors/stoneproject-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stoneproject-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stoneproject.app/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stoneproject.app/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stoneproject.app/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.stoneproject.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.stoneproject.app/01-getting-started/
- group: auth
  href: https://artifacts.apis.io/stoneproject-app/security/stoneproject-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stoneproject-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stoneproject.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.stoneproject.app/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stoneproject.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.stoneproject.app/blog
- group: operate
  title: ''
  type: Support
  url: https://www.stoneproject.app/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.stoneproject.app/register
coverage:
  checked: '2026-11-26'
  detail: Provider documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://docs.stoneproject.app/login
  - status: 404
    url: https://api.stoneproject.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Stone Project provides a comprehensive CRM and automation platform tailored for stone fabricators. It enables users to measure, design, and quote countertop projects in real time, generate 3D visualizations, manage scheduling, invoicing, and client communications, and integrate with accounting tools like QuickBooks. The solution offers a free trial, multi‑device support, and features such as remnant inventory management and a supply store marketplace.
image: https://www.stoneproject.app/assets/images/og-image.png
layout: provider
modified: '2026-11-26'
name: Stone Project
nav: Providers
network: true
overview: 'Stone Project is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Stone, CRM, Automation, Countertops, and Fabrication.


  Stone Project''s developer surface includes getting-started guide, documentation, pricing, engineering blog, support, signup flow, and 11 more developer resources.'
plans:
- name: Stone Project Plans Pricing
  plan_count: 14
  slug: stoneproject-app-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 25.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stone Project Domain Security
  slug: stoneproject-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stoneproject-app
tags:
- Stone
- CRM
- Automation
- Countertops
- Fabrication
website: https://stoneproject.app/
---
