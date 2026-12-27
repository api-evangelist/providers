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
  href: https://artifacts.apis.io/skyryse/security/skyryse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skyryse-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/skyryse/llms/skyryse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skyryse-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.skyryse.com/
- group: company
  title: ''
  type: About
  url: https://www.skyryse.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.skyryse.com/resources
- group: company
  title: ''
  type: News
  url: https://www.skyryse.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Skyryse
- group: operate
  title: ''
  type: Support
  url: https://www.skyryse.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skyryse.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skyryse.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.skyryse.com/careers
- group: commercial
  href: https://artifacts.apis.io/skyryse/terms/skyryse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skyryse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skyryse/privacy/skyryse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skyryse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skyryse/eligibility/skyryse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skyryse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/skyryse/ai-preferences/skyryse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/skyryse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/skyryse/data-license/skyryse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skyryse-data-license.yml
created: '2026-08-02'
description: Skyryse is an El Segundo, California aviation technology company founded in 2016 by Mark Groden and Mitch Adler that builds SkyOS, a universal operating system for flight. SkyOS is a retrofittable hardware and software stack that replaces complex mechanical flight controls with a triply redundant, software-driven system, letting a pilot fly an airplane or helicopter with a single control stick and touchscreens. The platform delivers simplified flight controls, inherent stability, automated maneuvers, emergency autorotation, automated zero-visibility landing, envelope protection, and optionally piloted capability. Skyryse also produces Skyryse One, a SkyOS-powered production helicopter, and Skylar, a universal AI flight assistant. Customers and partners span the U.S. military, law enforcement, Cal Fire, emergency medical services, disaster response, and private operators. In February 2026 the company raised over $300 million in Series C funding at a $1.15 billion post-money valuation,
  co-led by Autopilot and Fidelity Investments. Skyryse operates as a certified-avionics and aircraft manufacturer and does not publish a public developer API, SDK, or developer portal.
image: https://cdn.prod.website-files.com/6660a66a69426ff7d3108c95/67d4fa088169d95d7acb2f77_fc37eb3bd38be3249001a3dfda8f2c8e_Skyryse-One_interior-03.jpg
layout: provider
modified: '2026-08-02'
name: Skyryse
nav: Providers
network: true
overview: 'Skyryse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Aerospace, Flight Automation, and Avionics.


  Skyryse''s developer surface includes engineering blog, product news, support, and 13 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.45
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skyryse/skyryse-2026-09-02T155815.png
security:
- kind: domain-security
  name: Skyryse Domain Security
  slug: skyryse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skyryse
tags:
- Company
- Aviation
- Aerospace
- Flight Automation
- Avionics
- Autonomy
- Helicopters
- Defense
- Transportation
website: https://www.skyryse.com/
---
