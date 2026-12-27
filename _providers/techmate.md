---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/techmate/security/techmate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/techmate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://techmate.com
- group: company
  title: ''
  type: Blog
  url: https://techmate.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://techmate.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://techmate.com/contact-us/
- group: other
  href: https://artifacts.apis.io/techmate/privacy/techmate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/techmate-privacy-policy.yml
created: '2026-07-17'
description: Techmate is an on-demand IT field-services network that provides on-site, boots-on-the-ground ("Smart Hands") technical support across 450+ cities. It matches businesses and overstretched IT teams with certified local technicians for desktop and hardware support, network setup, audio/visual work, IT project management, and staff augmentation, with dashboards to track requests, spend, and work history across distributed offices. Techmate is a services marketplace rather than a developer/API platform; it publishes a public website and blog but no developer portal, API, or documentation surface. Added to the API Evangelist network as a 500 Global portfolio lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/techmate.png
layout: provider
modified: '2026-07-21'
name: Techmate
nav: Providers
network: true
overview: 'Techmate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IT Services, Field Service Management, IT Support, and Managed Service.


  Techmate''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/techmate/techmate-2026-09-02T162702.png
security:
- kind: domain-security
  name: Techmate Domain Security
  slug: techmate-domain-security
  summary_line: TLSv1.3 · DMARC
slug: techmate
tags:
- Company
- IT Services
- Field Service Management
- IT Support
- Managed Service
- On-Demand
- Staff Augmentation
website: https://techmate.com
---
