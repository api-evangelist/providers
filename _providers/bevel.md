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
api_count: 1
apis:
- description: Bevel provides a consumer digital-health platform but does not expose a public developer API.
  name: Bevel API
  slug: bevel-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/bevel/llms/bevel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bevel-llms.txt
- group: other
  href: https://artifacts.apis.io/bevel/hosts/bevel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bevel-hosts.yml
- group: other
  href: https://artifacts.apis.io/bevel/vendors/bevel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bevel-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.bevel.health
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bevel.health/faq
- group: operate
  title: ''
  type: Support
  url: https://help.bevel.health
- group: company
  title: ''
  type: Blog
  url: https://www.bevel.health/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.bevel.health
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.bevel.health/release-notes
- group: start
  title: ''
  type: Login
  url: https://app.bevel.health/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bevel.health/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bevel.health/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bevel/security/bevel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bevel-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bevel/terms/bevel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bevel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bevel/privacy/bevel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bevel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bevel/eligibility/bevel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bevel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bevel/ai-preferences/bevel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bevel-ai-preferences.yml
coverage:
  detail: Bevel does not expose a public developer API; only consumer app interfaces are documented.
  evidence:
  - status: 200
    url: https://docs.bevel.health/faq
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Bevel is a consumer digital-health application, built by Finerpoint, Inc., that acts as an AI-powered "connected health coach." It consolidates and interprets health data from wearables (Apple Watch, Oura, Garmin, Amazfit) and lab providers (Labcorp, Quest, LifeLabs) into a single view, scoring daily strain, sleep, recovery, stress/energy, nutrition, cycle, biological age and strength training. Its "Bevel Intelligence" layer delivers conversational, research-backed guidance, personalized workout plans and daily check-ins. Bevel is a mobile-first consumer product with no publicly documented developer API; this profile captures its public web, support, roadmap and legal surface. Backed by General Catalyst.
image: https://cdn.prod.website-files.com/64dcc8c57b43bbf105fd381f/69ebf72cc357aabbeb6efd91_app-icon-avif.avif
layout: provider
modified: '2026-07-18'
name: Bevel
nav: Providers
network: true
overview: 'Bevel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health, Wellness, and Wearables.


  Bevel''s developer surface includes documentation, support, engineering blog, changelog, and 13 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 19.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.8
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 18.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bevel/bevel-2026-07-25T202822.png
security:
- kind: domain-security
  name: Bevel Domain Security
  slug: bevel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bevel
tags:
- Company
- Healthcare
- Health
- Wellness
- Wearables
- Health Data
- Fitness
- Artificial Intelligence
- Consumer Health
website: https://www.bevel.health
---
