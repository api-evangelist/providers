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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Doodle REST API for programmatically creating and managing group polls, booking pages, and meeting scheduling. This API has been deprecated and Doodle no longer supports new API integrations. Ente
  name: Doodle Scheduling API (Deprecated)
  slug: doodle-scheduling-api-deprecated
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/doodle/security/doodle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/doodle-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/doodle/security/doodle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doodle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doodle.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.doodle.com
- group: company
  title: ''
  type: Blog
  url: https://doodle.com/en/resources/
- group: commercial
  title: ''
  type: Pricing
  url: https://doodle.com/en/premium/
- group: operate
  title: ''
  type: StatusPage
  url: https://uptime.doodle.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/doodle-ag/
- group: other
  title: ''
  type: X
  url: https://x.com/doodletweet
- group: build
  title: ''
  type: Integrations
  url: https://doodle.com/en/integrations/
- group: commercial
  href: https://artifacts.apis.io/doodle/plans/doodle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doodle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/doodle/rate-limits/doodle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doodle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doodle/finops/doodle-finops.yml
  title: ''
  type: FinOps
  url: finops/doodle-finops.yml
- group: other
  href: https://artifacts.apis.io/doodle/compliance/doodle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/doodle-compliance.yml
created: 2026-06-12
description: Doodle is a meeting scheduling platform that simplifies group coordination through polls, booking pages, 1:1 meeting links, and sign-up sheets. The platform automatically finds optimal meeting times by reading participant calendars and supports cross-timezone scheduling for distributed teams. Doodle integrates with Google Calendar, Microsoft Office 365, Zoom, Microsoft Teams, Google Meet, Webex, Stripe, and Zapier for workflow automation. The legacy public REST API has been officially deprecated and Doodle no longer supports new API integrations; enterprise customers with existing API implementations may contact support for continued assistance. Automation is now primarily available via Zapier on Professional and higher plans.
finops:
- has_sources: false
  method: generated
  name: Doodle Finops
  primary_unit: ''
  service_category: ''
  slug: doodle-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doodle.png
jsonld:
- class_count: 19
  name: Doodle Context
  property_count: 0
  slug: doodle-context
layout: provider
modified: '2026-06-12'
name: Doodle
nav: Providers
network: true
overview: 'Doodle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Scheduling, Meetings, Calendar, Group Polls, and Booking Pages.


  The Doodle catalog on APIs.io includes 1 JSON-LD context.


  Doodle''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Doodle Plans Pricing
  plan_count: 4
  slug: doodle-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Doodle Rate Limits
  slug: doodle-rate-limits
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 19.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 18.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doodle/doodle-2026-06-20T180154.png
security:
- kind: domain-security
  name: Doodle Domain Security
  slug: doodle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Doodle Trust Center
  slug: doodle-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: doodle
tags:
- Scheduling
- Meetings
- Calendar
- Group Polls
- Booking Pages
- Time Management
- Productivity
website: https://doodle.com
---
