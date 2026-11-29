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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/omate/security/omate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omate.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.omate.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.omate.com/contact/
created: '2026-07-17'
description: Omate designs and manufactures Wearable-as-a-Service (WaaS) safety solutions built around cellular-connected smartwatches for people who need protection — seniors, children, and lone workers. Its devices (such as the O6L Pro line, marketed under the Omahome brand) combine GPS location tracking, SOS calling, fall detection, and two-way voice into a managed hardware-plus-service offering sold direct to consumers and through partners. Omate is a hardware and connected-device company; as of this profile it exposes no public developer program, API, or SDK. This entry was surfaced as a 500 Global portfolio lead and enriched with an identity and domain-security pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/omate.png
layout: provider
modified: '2026-07-20'
name: Omate
nav: Providers
network: true
overview: 'Omate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wearables, Smartwatch, IoT, and Connected Devices.


  Omate''s developer surface includes support and 3 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 12.1
      score: 1.6
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.59
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.4
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Omate Domain Security
  slug: omate-domain-security
  summary_line: no transport/DNS hardening detected
slug: omate
tags:
- Company
- Wearables
- Smartwatch
- IoT
- Connected Devices
- Safety
- Health
- Elderly Care
- GPS Tracking
- Hardware
website: https://omate.com
---
