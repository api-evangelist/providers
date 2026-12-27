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
  href: https://artifacts.apis.io/flyzipline/security/flyzipline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyzipline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zipline.com/
- group: company
  title: ''
  type: Blog
  url: https://www.zipline.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.zipline.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZiplineTeam
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zipline.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zipline.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/flyzipline/terms/flyzipline-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flyzipline-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flyzipline/privacy/flyzipline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flyzipline-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flyzipline/eligibility/flyzipline-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flyzipline-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flyzipline/ai-preferences/flyzipline-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flyzipline-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flyzipline/data-license/flyzipline-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flyzipline-data-license.yml
created: '2026-07-17'
description: Flyzipline (Zipline International Inc., flyzipline.com / zipline.com) designs, manufactures, and operates autonomous delivery drones for food, groceries, and medicine. Its instant logistics platform flies vital shipments — blood products, vaccines, pharmaceuticals, prepared meals, and retail goods — on direct aerial routes at up to 70 mph, with temperature-controlled pods and real-time tracking. Zipline operates distribution centers across the United States, Rwanda, Ghana, Nigeria, Kenya, Côte d'Ivoire, and Japan, partnering with health systems, retailers (Walmart, Chipotle), and restaurant technology providers (Olo) that submit delivery requests through Zipline's ordering system or software integrations. As of early 2026 the fleet has completed more than two million commercial deliveries across 120+ million autonomous miles. This profile was surfaced as a Techstars-adjacent portfolio lead and enriched by the API Evangelist pipeline; Zipline publishes no public developer API,
  SDK, or OpenAPI at this time — partner integrations are bespoke.
image: https://www.zipline.com/og-default-v2.jpg
layout: provider
modified: '2026-07-19'
name: Flyzipline
nav: Providers
network: true
overview: 'Flyzipline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drone Delivery, Logistics, Autonomous Systems, and Healthcare.


  Flyzipline''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flyzipline/flyzipline-2026-07-25T214906.png
security:
- kind: domain-security
  name: Flyzipline Domain Security
  slug: flyzipline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flyzipline
tags:
- Company
- Drone Delivery
- Logistics
- Autonomous Systems
- Healthcare
- Robotics
- Last Mile Delivery
- Instant Logistics
website: https://www.zipline.com/
---
