---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
  label: Paid (free trial) · Open access
  onboarding: open
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
  href: https://artifacts.apis.io/zenmaid/security/zenmaid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenmaid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zenmaid.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zenmaid
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zenmaid
- group: build
  title: ''
  type: Integrations
  url: https://get.zenmaid.com/zapier
- group: docs
  title: ''
  type: Documentation
  url: https://answers.zenmaid.com/en/collections/39144-integrations
- group: operate
  title: ''
  type: HelpCenter
  url: https://answers.zenmaid.com
- group: commercial
  href: https://artifacts.apis.io/zenmaid/plans/zenmaid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zenmaid-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.zenmaid.com/feed/
created: '2026-07-04'
description: ZenMaid is scheduling and business-management software for maid and house cleaning services - booking, calendar/dispatch, automated SMS and email communication, GPS-verified clock-in/out on a cleaner mobile app, online payments and invoicing, payroll, and reporting. ZenMaid has no public, self-service developer portal, no published REST/GraphQL API reference, and no OpenAPI specification of its own. Its only documented programmatic surface is a Zapier integration (triggers - New Customer Created, Appointment Booked, Appointment Cancelled, Appointment Updated, Contact Created/Updated, One-Time Service Created/Updated, Recurring Service Created/Updated/Cancelled, Invoice Created, Invoice Paid; actions - Create Appointment, Create Booking, Create Cleaner, Create Customer) built and maintained by ZenMaid against a private, undocumented backend API. No API keys, base URL, endpoint reference, payload schema, or SDK are published for third-party developers; the public GitHub organization
  (github.com/zenmaid) has no public repositories. This entry is documented as a stub because there is no public API to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenmaid.png
layout: provider
modified: '2026-07-04'
name: ZenMaid
nav: Providers
network: true
overview: 'ZenMaid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Maid Service, Cleaning Business Software, Field Service Management, Scheduling, and Zapier.


  ZenMaid''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: ZenMaid Plans Pricing
  plan_count: 3
  slug: zenmaid-plans-pricing
random_paper: 24
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.21
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.2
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
screenshot: https://apis.io/screenshots/zenmaid/zenmaid-2026-09-02T171613.png
security:
- kind: domain-security
  name: ZenMaid Domain Security
  slug: zenmaid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zenmaid
tags:
- Maid Service
- Cleaning Business Software
- Field Service Management
- Scheduling
- Zapier
website: https://www.zenmaid.com
---
