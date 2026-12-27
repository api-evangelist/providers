---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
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
- group: auth
  href: https://artifacts.apis.io/mangomint/security/mangomint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mangomint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mangomint.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mangomint
- group: build
  title: ''
  type: Integrations
  url: https://www.mangomint.com/integrations/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mangomint.com/learn/help-articles/integrations/
- group: design
  title: ''
  type: WebhooksHelp
  url: https://www.mangomint.com/learn/webhooks-integration/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.mangomint.com/learn/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mangomint
- group: commercial
  href: https://artifacts.apis.io/mangomint/plans/mangomint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mangomint-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.mangomint.com/blog
created: '2026-07-03'
description: Mangomint is salon and spa business management software covering scheduling, point of sale, payroll, marketing, memberships, and forms. Mangomint has no public, self-service developer portal, no published REST/GraphQL API reference, and no OpenAPI specification. Its only documented programmatic surface is outbound webhooks (appointment booked/updated/canceled, sale completed, form submitted) that Mangomint staff configure by hand over chat support once a customer supplies a receiving endpoint URL; payload schemas and authentication are not published. A small set of one-off, vendor-built integrations (Shopify, Mailchimp, Docovia, Doxy.me, WaiverForever, Gift Up!) are toggled on from the Mangomint dashboard, and there is no listed Zapier app. This entry is documented as a stub because there is no public API to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mangomint.png
layout: provider
modified: '2026-07-03'
name: Mangomint
nav: Providers
network: true
overview: 'Mangomint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Salon Software, Spa Software, Scheduling, Point-of-Sale, and Business Management.


  Mangomint''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Mangomint Plans Pricing
  plan_count: 4
  slug: mangomint-plans-pricing
random_paper: 10
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.77
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mangomint/mangomint-2026-07-25T230043.png
security:
- kind: domain-security
  name: Mangomint Domain Security
  slug: mangomint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mangomint
tags:
- Salon Software
- Spa Software
- Scheduling
- Point-of-Sale
- Business Management
- Webhook
website: https://www.mangomint.com
---
