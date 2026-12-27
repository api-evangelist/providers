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
- group: company
  title: ''
  type: Website
  url: https://lumific.com
- group: company
  title: ''
  type: Blog
  url: https://lumific.com/blog
- group: auth
  href: https://artifacts.apis.io/lumific/security/lumific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumific-domain-security.yml
created: '2026-07-17'
description: Lumific is a client reactivation platform for med spas that reconnects dormant clients with a practice to recover revenue from high-value treatments. Its proprietary system identifies inactive clients in an existing CRM (such as Mindbody or Zenoti) and launches automated, multi-channel outreach campaigns combining personalized text messaging, professional phone calls, and instant gift-card offers to drive bookings. Campaigns launch within 24 hours, pricing is performance-based (commission only on completed treatments), and the service is TCPA and HIPAA compliant with market exclusivity limited to a few clinics per area. Lumific was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. This provider currently publishes no public API, developer portal, or machine-readable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lumific.png
layout: provider
modified: '2026-07-20'
name: Lumific
nav: Providers
network: true
overview: 'Lumific is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Med Spa, Marketing, Client Reactivation, and CRM.


  Lumific''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.14
  coverage:
    artifact_dirs: 5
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lumific/lumific-2026-07-25T225709.png
security:
- kind: domain-security
  name: Lumific Domain Security
  slug: lumific-domain-security
  summary_line: TLSv1.3
slug: lumific
tags:
- Company
- Med Spa
- Marketing
- Client Reactivation
- CRM
- Healthcare
- Messaging
website: https://lumific.com
---
