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
  href: https://artifacts.apis.io/bandlab/security/bandlab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bandlab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bandlab.com
- group: company
  title: ''
  type: Blog
  url: https://blog.bandlab.com/
- group: operate
  title: ''
  type: Support
  url: https://help.bandlab.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bandlab
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blog.bandlab.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blog.bandlab.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/bandlab/terms/bandlab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bandlab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bandlab/eligibility/bandlab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bandlab-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bandlab/ai-preferences/bandlab-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bandlab-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bandlab/data-license/bandlab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bandlab-data-license.yml
created: '2026-07-17'
description: BandLab is a cloud-based music creation and social platform where musicians and fans make, collaborate on, publish, and discover music. It pairs a free browser- and mobile-based digital audio workstation (Mix Editor) with a social network for creators, plus sample packs, mastering, distribution, and community features. Part of BandLab Technologies (which also owns Cakewalk/SONAR and other music brands), it is backed by Prosus Ventures. No public developer API, OpenAPI specification, or official client SDK was found during enrichment; the GitHub organization publishes only internal engineering tooling (eslint/stylelint configs, audio libraries). This profile is a company identity record awaiting a documented API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bandlab.png
layout: provider
modified: '2026-07-18'
name: BandLab
nav: Providers
network: true
overview: 'BandLab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Music, Music Production, and Audio.


  BandLab''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.8
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bandlab/bandlab-2026-07-25T202341.png
security:
- kind: domain-security
  name: BandLab Domain Security
  slug: bandlab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bandlab
tags:
- Company
- Consumer
- Music
- Music Production
- Audio
- Social
- Creator Tools
- DAW
- Collaboration
website: https://bandlab.com
---
