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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 3.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.life360.com/press
- group: other
  title: Life360
  type: ParentCompany
  url: https://apis.io/providers/life360/
- group: auth
  href: https://artifacts.apis.io/thetileapp/security/thetileapp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thetileapp-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/life360
- group: auth
  href: https://artifacts.apis.io/thetileapp/well-known/thetileapp-well-known.yml
  title: ''
  type: SecurityTxt
  url: well-known/thetileapp-well-known.yml
- group: auth
  href: https://artifacts.apis.io/thetileapp/security/thetileapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thetileapp-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/thetileapp/well-known/thetileapp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thetileapp-well-known.yml
- group: agent
  href: https://artifacts.apis.io/thetileapp/llms/thetileapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thetileapp-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://support.thetileapp.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thetileapp.com/en-us/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thetileapp.com/en-us/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://thetileapp.com
- group: company
  title: ''
  type: Website
  url: https://www.thetileapp.com/
- group: commercial
  href: https://artifacts.apis.io/thetileapp/terms/thetileapp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thetileapp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thetileapp/privacy/thetileapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thetileapp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thetileapp/eligibility/thetileapp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thetileapp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/thetileapp/data-license/thetileapp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thetileapp-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://thetileapp.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Tile is a consumer Bluetooth-tracker company whose Tile Mate, Pro, Slim, and Sticker devices help people find everyday items such as keys, wallets, bags, and phones, backed by the crowd-sourced Tile "Find" network that anonymously relays location when another Tile user passes a lost item. Founded in 2012, Tile was acquired by Life360 in 2021 and now operates as part of the Life360 family-safety platform. Tile publishes consumer apps for iOS and Android and a support and legal surface, but does not offer an official public developer API, developer portal, or SDK; only third-party community libraries wrap its private app API. This API Evangelist profile captures the company's public web and security-program surface. Surfaced as a portfolio company of Slow Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thetileapp.png
layout: provider
modified: '2026-10-06'
name: Tile (thetileapp)
nav: Providers
network: true
overview: 'Tile (thetileapp) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bluetooth, Location, Tracking, and Consumer Electronics.


  Tile (thetileapp)''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 15.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thetileapp/thetileapp-2026-09-02T163524.png
security:
- kind: domain-security
  name: Tile (thetileapp) Domain Security
  slug: thetileapp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tile (thetileapp) Vulnerability Disclosure
  slug: thetileapp-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: thetileapp
tags:
- Company
- Bluetooth
- Location
- Tracking
- Consumer Electronics
- IoT
- Find My
- Life360
website: https://thetileapp.com
---
