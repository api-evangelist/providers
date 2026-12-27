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
  url: https://www.blinkidentity.com/
- group: company
  title: ''
  type: Blog
  url: https://www.blinkidentity.com/forum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blinkidentity.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/blink-identity/security/blink-identity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blink-identity-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/blink-identity/well-known/blink-identity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blink-identity-well-known.yml
- group: other
  href: https://artifacts.apis.io/blink-identity/privacy/blink-identity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blink-identity-privacy-policy.yml
created: '2026-07-17'
description: Blink Identity is an Austin, Texas company building a privacy-first facial-recognition identity platform for live entertainment venues, stadiums, and public spaces. Its "identify-in-motion" machine-vision system lets patrons enroll with a smartphone photo, then walk through touchless entry, pay-with-your-face concessions, and automatic loyalty recognition without stopping to scan a ticket. Facial images are converted into encrypted templates rather than stored as photos, and the company is a Techstars Music alumnus that has partnered with Live Nation / Ticketmaster on facial-recognition ticketing. This profile was surfaced as a Techstars portfolio lead and enriched from the company's public website; Blink Identity does not currently publish a developer-facing API, SDK, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blink-identity.png
layout: provider
modified: '2026-07-18'
name: Blink Identity
nav: Providers
network: true
overview: 'Blink Identity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity, Biometrics, Facial Recognition, and Authentication.


  Blink Identity''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 19.5
      score: 6.2
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.85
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blink-identity/blink-identity-2026-07-25T203324.png
security:
- kind: domain-security
  name: Blink Identity Domain Security
  slug: blink-identity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blink-identity
tags:
- Company
- Identity
- Biometrics
- Facial Recognition
- Authentication
- Live Events
- Ticketing
- Payments
- Privacy
website: https://www.blinkidentity.com/
---
