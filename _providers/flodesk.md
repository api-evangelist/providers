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
- description: Flodesk API provides programmatic access to subscribers, campaigns, segments, and webhooks.
  name: Flodesk API
  slug: flodesk-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/flodesk/plans/flodesk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flodesk-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/flodesk/llms/flodesk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flodesk-llms.txt
- group: other
  href: https://artifacts.apis.io/flodesk/hosts/flodesk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flodesk-hosts.yml
- group: other
  href: https://artifacts.apis.io/flodesk/vendors/flodesk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flodesk-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.flodesk.com/en/categories/1322625-getting-started
- group: auth
  href: https://artifacts.apis.io/flodesk/security/flodesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flodesk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flodesk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.flodesk.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://flodesk.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flodesk.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flodesk.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://flodesk.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.flodesk.com/
- group: build
  title: ''
  type: Integrations
  url: https://flodesk.com/integrations
- group: agent
  title: ''
  type: MCP
  url: https://flodesk.com/mcp
created: '2026-11-16'
description: Flodesk provides an email marketing platform focused on design‑first templates, automation workflows, and unlimited subscriber plans. It offers a visual builder that lets users create branded newsletters, landing pages, and link‑in‑bio pages without coding. The service includes features such as forms, e‑commerce checkout, and AI‑generated content assistance, targeting creators, small businesses, and marketers looking for a minimalist yet powerful email solution.
image: https://flodesk.com/flodesk.png
layout: provider
modified: '2026-11-16'
name: Flodesk
nav: Providers
network: true
overview: 'Flodesk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Marketing, Automation, Forms, Sales Funnels, and Integration.


  Flodesk''s developer surface includes getting-started guide, documentation, pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: Flodesk Plans Pricing
  plan_count: 2
  slug: flodesk-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 21.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/flodesk/flodesk-2026-12-08T205956.png
security:
- kind: domain-security
  name: Flodesk Domain Security
  slug: flodesk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flodesk
tags:
- Email Marketing
- Automation
- Forms
- Sales Funnels
- Integration
- Design Tools
website: https://flodesk.com/
---
