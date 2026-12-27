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
  href: https://artifacts.apis.io/forevr/security/forevr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forevr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.forevrgames.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://forevrgames.zendesk.com/hc
- group: operate
  title: ''
  type: Support
  url: https://www.forevrgames.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forevrgames.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forevrgames.com/tos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Forevr-Games
- group: commercial
  href: https://artifacts.apis.io/forevr/terms/forevr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forevr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forevr/privacy/forevr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forevr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/forevr/eligibility/forevr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forevr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/forevr/ai-preferences/forevr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/forevr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/forevr/data-license/forevr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/forevr-data-license.yml
created: '2026-07-17'
description: ForeVR Games is a consumer virtual-reality game studio that brings classic social bar and backyard games into VR. Its catalog includes ForeVR Bowl, ForeVR Darts, ForeVR Pool, and ForeVR Cornhole, built for multiplayer play across Meta Quest, Steam VR, and PlayStation VR2. The company was surfaced as a portfolio company of bessemer-venture-partners and added to the API Evangelist network. ForeVR is a consumer game publisher with no public developer API, SDK, or documentation program; this profile captures its public identity and domain-security posture rather than an API surface.
image: http://static1.squarespace.com/static/5f90a0746f3b5c3e2dbe6ce7/t/6182c4dbbdb3b572a73dfc85/1635384756197/Screen+Shot+2021-10-25+at+10.48.53+AM.png?format=1500w
layout: provider
modified: '2026-07-19'
name: ForeVR
nav: Providers
network: true
overview: 'ForeVR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Virtual Reality, Gaming, and Entertainment.


  ForeVR''s developer surface includes support and 11 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forevr/forevr-2026-07-25T214936.png
security:
- kind: domain-security
  name: ForeVR Domain Security
  slug: forevr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forevr
tags:
- Company
- Consumer
- Virtual Reality
- Gaming
- Entertainment
- Meta Quest
- Multiplayer
website: https://www.forevrgames.com/
---
