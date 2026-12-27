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
  url: https://www.audiodraft.com
- group: company
  title: ''
  type: Blog
  url: https://www.audiodraft.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.audiodraft.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.audiodraft.com/register/
- group: start
  title: ''
  type: Login
  url: https://www.audiodraft.com/signin/
- group: operate
  title: ''
  type: Support
  url: https://www.audiodraft.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.audiodraft.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.audiodraft.com/legal/privacy/
- group: auth
  href: https://artifacts.apis.io/audiodraft/security/audiodraft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audiodraft-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/audiodraft/terms/audiodraft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/audiodraft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/audiodraft/privacy/audiodraft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/audiodraft-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/audiodraft/eligibility/audiodraft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/audiodraft-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/audiodraft/ai-preferences/audiodraft-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/audiodraft-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/audiodraft/data-license/audiodraft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/audiodraft-data-license.yml
created: '2026-07-17'
description: Audiodraft is a Helsinki-founded global audio branding and custom music production company that helps brands design, create, and manage their sonic identity across advertising, video, games, and campaigns. Its service is organized around three offerings — ANALYZE (data-driven audio strategy and brand-attribute analysis), CREATE (custom music, sound design, and voice-over production), and MANAGE (brand-fit validation and sound testing) — drawing on a crowdsourced community of thousands of composers and sound designers across 100+ countries. Audiodraft has worked with brands and agencies including Nokia, Red Bull Media House, Finnair, Fortum, and TBWA. It is a creative audio-branding services provider and does not currently publish a public API or developer program; this profile was surfaced as a 500 Global portfolio company and enriched with its public identity and domain-security posture.
image: https://www.audiodraft.com/images/nl/landing/logo_770x400.jpg
layout: provider
modified: '2026-07-18'
name: Audiodraft
nav: Providers
network: true
overview: 'Audiodraft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Audio Branding, Sound Design, Music Production, and Voiceover.


  Audiodraft''s developer surface includes engineering blog, pricing, signup flow, support, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/audiodraft/audiodraft-2026-07-25T201652.png
security:
- kind: domain-security
  name: Audiodraft Domain Security
  slug: audiodraft-domain-security
  summary_line: TLSv1.2 · DMARC
slug: audiodraft
tags:
- Company
- Audio Branding
- Sound Design
- Music Production
- Voiceover
- Crowdsourcing
- Creative Services
- Audio
website: https://www.audiodraft.com
---
