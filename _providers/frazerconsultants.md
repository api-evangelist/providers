---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:No Public API
  - description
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
  href: https://artifacts.apis.io/frazerconsultants/security/frazerconsultants-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frazerconsultants-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.frazerconsultants.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/frazer-consultants
- group: build
  title: ''
  type: Integrations
  url: https://web.frazerconsultants.com/integrations/
- group: company
  title: ''
  type: PartnerProgram
  url: https://www.tributetech.com/partners
- group: other
  title: ''
  type: ParentCompany
  url: https://www.tributetech.com/frazer-consultants
created: '2026-07-03'
description: Frazer Consultants is a funeral-home technology company providing all-in-one death-care software - responsive funeral home websites, the FrazerGO funeral home management system, Tribute Pay payments, the Tribute Store (flowers, gifts, trees), and the Tribute Center (tribute videos, personalized stationery, and live or delayed webcasting). Frazer is now part of Tribute Technology, and its products connect into the Tribute Technology full-stack platform. Frazer markets an "open-source API" that lets its websites integrate with third-party data management, call forwarding, and webcasting software, and Tribute Technology connects Premier Partners to its Platform Services through proprietary APIs. However, as of this writing there is NO public developer portal, no published API reference, and no self-serve OpenAPI - API/integration access is partner-gated and arranged directly with Frazer / Tribute Technology. This entry is therefore an honest stub documenting the access model rather
  than a documented public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/frazerconsultants.png
layout: provider
modified: '2026-07-03'
name: Frazer Consultants
nav: Providers
network: true
overview: Frazer Consultants is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Funeral Homes, Death Care, Funeral Home Software, Tribute Technology, and Memorial Websites.
random_paper: 24
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.92
  coverage:
    artifact_dirs: 4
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frazerconsultants/frazerconsultants-2026-07-25T215119.png
security:
- kind: domain-security
  name: Frazer Consultants Domain Security
  slug: frazerconsultants-domain-security
  summary_line: TLSv1.3 · HSTS
slug: frazerconsultants
tags:
- Funeral Homes
- Death Care
- Funeral Home Software
- Tribute Technology
- Memorial Websites
- Obituaries
- Payments
- Webcasting
- Partner API
website: https://www.frazerconsultants.com
---
