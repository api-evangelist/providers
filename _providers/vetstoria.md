---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/vetstoria/security/vetstoria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetstoria-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vetstoria
- group: company
  title: ''
  type: Website
  url: https://www.vetstoria.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.vetstoria.com/integrations/
- group: company
  title: ''
  type: Partners
  url: https://www.vetstoria.com/partners/
- group: commercial
  title: ''
  type: Plans
  url: https://www.vetstoria.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.vetstoria.com/blog/
created: '2026-07-03'
description: Vetstoria provides real-time online appointment booking, veterinary websites, and online payments for veterinary practices, integrating in real time with 40+ practice management systems (PIMS) - including ezyVet, IDEXX Neo, IDEXX Cornerstone, IDEXX Animana, Covetrus Ascend, AVImark, RxWorks, visionVPM, Provet Cloud, OpenVPMS, and others - to sync availability, prevent double-bookings, and match clients and pets back into the PIMS. Founded in 2015 and used by more than 5,000 practices worldwide (operating as PetDesk Direct Booking in the United States), Vetstoria does NOT publish a public, self-service developer API. Its integration surface is partner-gated - software vendors connect through a contact-based Integrations Partner program, and each PIMS integration is typically driven from the PIMS side (for example, ezyVet exposes Vetstoria as an "API Partner" and IDEXX Neo auto-generates an API key when the Vetstoria connection is enabled). No public API reference, developer portal,
  OpenAPI definition, or documented WebSocket exists as of this cataloging.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vetstoria.png
layout: provider
modified: '2026-07-03'
name: Vetstoria
nav: Providers
network: true
overview: 'Vetstoria is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Veterinary, Online Booking, Appointment Scheduling, Practice Management, and PIMS Integration.


  Vetstoria''s developer surface includes documentation, engineering blog, and 5 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.45
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vetstoria/vetstoria-2026-09-02T165832.png
security:
- kind: domain-security
  name: Vetstoria Domain Security
  slug: vetstoria-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vetstoria
tags:
- Veterinary
- Online Booking
- Appointment Scheduling
- Practice Management
- PIMS Integration
- Healthcare
- Payments
- Partner API
- Scheduling
website: https://www.vetstoria.com
---
