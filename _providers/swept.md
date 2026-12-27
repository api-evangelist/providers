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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/swept/security/swept-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swept-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sweptworks.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/swept
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sweptworks
- group: docs
  title: ''
  type: Documentation
  url: https://knowledge.sweptworks.com/knowledge/resources
- group: commercial
  href: https://artifacts.apis.io/swept/plans/swept-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swept-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://learn.sweptworks.com/rss.xml
created: '2026-07-04'
description: Swept (sweptworks.com) is workforce management software for commercial cleaning and janitorial businesses - scheduling, GPS-verified time tracking and payroll reporting, mobile crew messaging, quality inspections, supply requests, client portals, and one-time work order management. As of this catalog entry, Swept does NOT publish a documented, self-serve public or partner developer API. There is no developer portal, API reference, API key or OAuth signup, published OpenAPI/Swagger specification, or webhook documentation on sweptworks.com or in the Swept Support Center knowledge base. The only documented outbound data path is a one-way, manually-activated QuickBooks Online payroll sync set up per account by a Swept Customer Success Manager - not a self-serve developer integration. Swept's public GitHub organization contains only take-home coding-challenge repositories used for hiring, not a first-party API client, SDK, or spec. This entry is therefore an honest stub documenting
  the provider and its access model; no API definitions are asserted because none are publicly documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swept.png
layout: provider
modified: '2026-07-04'
name: Swept
nav: Providers
network: true
overview: 'Swept is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Janitorial, Commercial Cleaning, Workforce Management, Scheduling, and Time Tracking.


  Swept''s developer surface includes documentation, engineering blog, and 5 more developer resources.'
plans:
- name: Swept Plans Pricing
  plan_count: 3
  slug: swept-plans-pricing
random_paper: 3
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 18.8
      score: 2.2
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.55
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swept/swept-2026-09-02T161348.png
security:
- kind: domain-security
  name: Swept Domain Security
  slug: swept-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swept
tags:
- Janitorial
- Commercial Cleaning
- Workforce Management
- Scheduling
- Time Tracking
- Payroll
- Inspection
- Field Service Management
website: https://sweptworks.com
---
