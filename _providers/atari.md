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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://atari.com/blogs/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://atari.com/blogs/newsroom.atom
- group: auth
  href: https://artifacts.apis.io/atari/security/atari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atari-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/atari/well-known/atari-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atari-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://atari.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.atari.com/hc/en-us/articles/17386512074523-Developers
- group: operate
  title: ''
  type: Support
  url: https://support.atari.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://atarivcs.medium.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atari-vcs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atari.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atari.com/pages/privacy-cookies
- group: commercial
  href: https://artifacts.apis.io/atari/terms/atari-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atari-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atari/privacy/atari-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atari-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atari/eligibility/atari-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atari-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atari/ai-preferences/atari-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atari-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atari/data-license/atari-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atari-data-license.yml
created: '2026-07-17'
description: Atari is one of the founding brands of the interactive entertainment industry, originally established in 1972, and today operates as a global video game and consumer-hardware company. It publishes classic and modern titles, manufactures the Atari VCS console and retro hardware (Atari 2600+, Atari 400 Mini), licenses its catalog and brand, and sells games, collectibles, and merchandise through its official online store at atari.com. Atari does not publish a general-purpose public REST API; its developer surface is limited to Atari VCS content-submission guidance (developers email vcs@atari.com and use the VCS submission portal) and legacy HTML5 Atari Arcade SDK libraries on GitHub. This profile was surfaced as a Mayfield portfolio company — a nod to Mayfield's foundational 1970s venture investment in Atari — and added to the API Evangelist network for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atari.png
layout: provider
modified: '2026-10-06'
name: Atari
nav: Providers
network: true
overview: 'Atari is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Games, Gaming, Consumer Hardware, and Entertainment.


  Atari''s developer surface includes engineering blog, documentation, support, and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.82
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atari/atari-2026-07-25T201526.png
security:
- kind: domain-security
  name: Atari Domain Security
  slug: atari-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atari
tags:
- Company
- Video Games
- Gaming
- Consumer Hardware
- Entertainment
- Consoles
- Retro Gaming
- Media
website: https://atari.com/
---
