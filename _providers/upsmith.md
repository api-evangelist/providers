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
  href: https://artifacts.apis.io/upsmith/security/upsmith-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upsmith-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/upsmith/llms/upsmith-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/upsmith-llms.txt
- group: company
  title: Website
  type: Website
  url: https://www.upsmith.com/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.upsmith.com/privacy
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.upsmith.com/terms
- group: operate
  title: Support
  type: Support
  url: mailto:support@upsmith.com
- group: other
  title: ServiceTitan Marketplace Listing
  type: Marketplace
  url: https://marketplace.servicetitan.com/partner/upsmith
- group: commercial
  href: https://artifacts.apis.io/upsmith/terms/upsmith-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upsmith-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upsmith/privacy/upsmith-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upsmith-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upsmith/eligibility/upsmith-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/upsmith-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/upsmith/ai-preferences/upsmith-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/upsmith-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/upsmith/data-license/upsmith-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/upsmith-data-license.yml
created: '2026-07-17'
description: UpSmith is a Dallas, Texas-based company backed by a16z that builds AI agents for home services and skilled trades businesses (HVAC, plumbing, electrical). Its platform texts customers to confirm appointments, follows up on cold estimates, responds to inbound leads around the clock, and reactivates dormant customers, syncing customer records, job details, and booking data with ServiceTitan through ServiceTitan's official APIs. UpSmith consumes partner APIs (a native ServiceTitan marketplace integration) but does not publish a public developer API of its own.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upsmith.png
layout: provider
modified: '2026-07-21'
name: UpSmith
nav: Providers
network: true
overview: 'UpSmith is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Skilled Trades, AI Agents, and SMS.


  UpSmith''s developer surface includes support and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 20.4
      score: 9.2
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upsmith/upsmith-2026-09-02T165110.png
security:
- kind: domain-security
  name: UpSmith Domain Security
  slug: upsmith-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upsmith
tags:
- Company
- Home Services
- Skilled Trades
- AI Agents
- SMS
- HVAC
- Plumbing
- Field Service Management
website: https://www.upsmith.com/
---
