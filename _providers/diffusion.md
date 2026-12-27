---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://www.diffusionsoftware.com
- group: other
  title: ''
  type: Product
  url: https://www.diffusionsoftware.com/products.php
- group: other
  title: ''
  type: Downloads
  url: https://www.diffusionsoftware.com/downloads.php
- group: operate
  title: ''
  type: Support
  url: https://www.diffusionsoftware.com/support.php
- group: commercial
  title: ''
  type: Pricing
  url: https://www.diffusionsoftware.com/purchase.php
- group: operate
  title: ''
  type: Contact
  url: https://www.diffusionsoftware.com/contactus.php
- group: auth
  href: https://artifacts.apis.io/diffusion/security/diffusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diffusion-domain-security.yml
created: '2026-07-17'
description: 'Diffusion Software is a small independent software vendor that develops audio-encoding and RDS (Radio Data System) tooling for FM radio broadcasters. Its flagship product, Airomate, is a software-based RDS/RBDS encoder that generates a high-quality RDS signal using a 192 kHz-capable soundcard, letting stations broadcast professional-looking RDS information (station name, RadioText, program service data) at low cost without dedicated hardware. The company also ships complementary broadcast utilities: StereoCoder (an FM stereo/MPX encoder), Little SineGen (a sine-wave generator that runs at any sample rate the soundcard supports), and Chronos (a free scheduler that sequences Programme Service name and RadioText messages for Airomate). The products are Windows desktop applications distributed as low-cost licensed downloads. Diffusion Software is a seed-stage Canaan Partners portfolio company and does not publish a public API, SDK, or developer portal; this profile is maintained
  as a network identity record.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/diffusion.png
layout: provider
modified: '2026-07-18'
name: Diffusion
nav: Providers
network: true
overview: 'Diffusion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Radio Data System, RDS Encoder, RBDS, and FM Radio.


  Diffusion''s developer surface includes support, pricing, and 5 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.69
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.7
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
screenshot: https://apis.io/screenshots/diffusion/diffusion-2026-07-25T211952.png
security:
- kind: domain-security
  name: Diffusion Domain Security
  slug: diffusion-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: diffusion
tags:
- Company
- Radio Data System
- RDS Encoder
- RBDS
- FM Radio
- Radio Broadcast
- Broadcast Software
- Audio Encoding
- Radio Text
- Windows Software
website: https://www.diffusionsoftware.com
---
