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
  href: https://artifacts.apis.io/draftkings/security/draftkings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/draftkings-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Draftkings
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/draftkings-inc-
- group: company
  title: ''
  type: Website
  url: https://www.draftkings.com/
- group: other
  title: ''
  type: ResponsibleGaming
  url: https://responsiblegaming.draftkings.com/
- group: operate
  title: ''
  type: Help
  url: https://help.draftkings.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.draftkings.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.draftkings.com/help/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.draftkings.com/help/privacy
- group: other
  href: https://artifacts.apis.io/draftkings/privacy/draftkings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/draftkings-privacy-policy.yml
created: '2026-05-04'
description: DraftKings is a digital sports entertainment and gaming company that operates a leading daily fantasy sports platform, an online sportsbook, and an iGaming casino across regulated jurisdictions in North America. The company also runs DraftKings Marketplace for digital collectibles and offers business-to-business gaming technology. No publicly documented developer API or developer portal is currently exposed at draftkings.com; integrations are typically handled through licensed partner agreements rather than self-serve developer access.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/draftkings.png
layout: provider
modified: '2026-05-04'
name: DraftKings
nav: Providers
network: true
overview: DraftKings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Daily Fantasy Sports, Gaming, iGaming, Online Casino, and Sports Betting.
random_paper: 29
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.09
  coverage:
    artifact_dirs: 6
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 4.8
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/draftkings/draftkings-2026-10-11T185531.png
security:
- kind: domain-security
  name: DraftKings Domain Security
  slug: draftkings-domain-security
  summary_line: TLSv1.3 · DMARC
slug: draftkings
tags:
- Daily Fantasy Sports
- Gaming
- iGaming
- Online Casino
- Sports Betting
- Sportsbook
- Sports
website: https://www.draftkings.com/
---
