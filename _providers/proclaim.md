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
  href: https://artifacts.apis.io/proclaim/security/proclaim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proclaim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proclaimhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://proclaimhealth.com/blogs/the-fresh-take
- group: operate
  title: ''
  type: Support
  url: https://help.proclaimhealth.com/knowledge
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.proclaimhealth.com/knowledge
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proclaimhealth.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proclaimhealth.com/policies/privacy-policy
- group: company
  title: ''
  type: About
  url: https://proclaimhealth.com/pages/about
created: '2026-07-17'
description: Proclaim, built by Fresh Health, Inc., makes a custom-jet oral health system that replaces traditional flossing with a 3D-scanned, custom-fitted mouthpiece that pulses water through up to 60 jets to clean between teeth and below the gumline in about seven seconds. The consumer device is clinically shown to reduce gum bleeding and plaque, and is backed by Khosla Ventures. Proclaim is a direct-to-consumer oral-care hardware and wellness brand; it publishes a marketing and e-commerce site, a dental-professional portal, a help/knowledge center, and a blog, but exposes no public API, developer portal, SDKs, or machine-readable specification. This profile was surfaced as a Khosla Ventures portfolio lead and enriched with the identity and web properties the company actually publishes plus a probed domain-security profile; there is no API surface to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/proclaim.png
layout: provider
modified: '2026-07-20'
name: Proclaim
nav: Providers
network: true
overview: 'Proclaim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Oral Health, Dental, Consumer Devices, and Health Tech.


  Proclaim''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.22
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proclaim/proclaim-2026-09-02T152104.png
security:
- kind: domain-security
  name: Proclaim Domain Security
  slug: proclaim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proclaim
tags:
- Company
- Oral Health
- Dental
- Consumer Devices
- Health Tech
- Wellness
- Direct to Consumer
website: https://proclaimhealth.com/
---
