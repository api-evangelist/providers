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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/trackonomy/security/trackonomy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trackonomy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trackonomy.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trackonomy.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trackonomy.ai/terms-of-use/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Trackonomy
- group: company
  title: ''
  type: Careers
  url: https://trackonomy.ai/careers/
- group: operate
  title: ''
  type: Contact
  url: https://trackonomy.ai/contact-us/
- group: company
  title: ''
  type: Newsroom
  url: https://trackonomy.ai/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://trackonomy.ai/customer-success-training/
- group: design
  title: ''
  type: Webhooks
  url: https://trackonomy.ai/customer-success-training/
- group: agent
  href: https://artifacts.apis.io/trackonomy/llms/trackonomy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trackonomy-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trackonomy/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCIPF532gccb_Uh5kM8k4deA
- group: docs
  title: ''
  type: Documentation
  url: https://trackonomy.ai/platform/
- group: commercial
  href: https://artifacts.apis.io/trackonomy/terms/trackonomy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trackonomy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trackonomy/privacy/trackonomy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trackonomy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trackonomy/eligibility/trackonomy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trackonomy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trackonomy/ai-preferences/trackonomy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trackonomy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trackonomy/data-license/trackonomy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trackonomy-data-license.yml
created: '2026-07-17'
description: Trackonomy is a supply chain visibility company that digitizes real-world operations with barely-there smart label sensors. Its SmartTape and THL Tape products provide item-level tracking, monitoring location, temperature, humidity, and light in real time, while its platform connects, automates, controls, and remediates operations processes at global scale for logistics, industrial, utilities, healthcare, government, and airline customers. Trackonomy is backed by 8VC. It advertises a customizable RESTful API and webhook-based real-time data exchange for platform customers, but publishes no public developer portal, API documentation, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trackonomy.png
layout: provider
modified: '2026-07-21'
name: Trackonomy
nav: Providers
network: true
overview: 'Trackonomy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Supply Chain, Logistics, and Asset Tracking.


  Trackonomy''s developer surface includes support, YouTube channel, documentation, and 16 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.28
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
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trackonomy/trackonomy-2026-09-02T164034.png
security:
- kind: domain-security
  name: Trackonomy Domain Security
  slug: trackonomy-domain-security
  summary_line: TLSv1.3
slug: trackonomy
tags:
- Company
- IoT
- Supply Chain
- Logistics
- Asset Tracking
- Smart Labels
- Sensors
- Real-Time-Tracking
- Predictive Maintenance
website: https://trackonomy.ai
---
