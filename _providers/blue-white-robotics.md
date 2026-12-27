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
- group: company
  title: ''
  type: Website
  url: https://www.bluewhite.ai/
- group: company
  title: ''
  type: About
  url: https://www.bluewhite.ai/about
- group: other
  title: ''
  type: Technology
  url: https://www.bluewhite.ai/technology
- group: company
  title: ''
  type: Blog
  url: https://www.bluewhite.ai/blog
- group: company
  title: ''
  type: Press
  url: https://www.bluewhite.ai/press
- group: operate
  title: ''
  type: Support
  url: https://www.bluewhite.ai/contact
- group: start
  title: ''
  type: Login
  url: https://compass.bluewhite.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluewhite.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluewhite.ai/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.bluewhite.ai/cookie-policy
- group: company
  title: ''
  type: Careers
  url: https://www.bluewhite.ai/careers
- group: agent
  href: https://artifacts.apis.io/blue-white-robotics/well-known/blue-white-robotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blue-white-robotics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/blue-white-robotics/security/blue-white-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-white-robotics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/blue-white-robotics/llms/blue-white-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blue-white-robotics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/blue-white-robotics/terms/blue-white-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blue-white-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blue-white-robotics/eligibility/blue-white-robotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blue-white-robotics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blue-white-robotics/ai-preferences/blue-white-robotics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blue-white-robotics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blue-white-robotics/data-license/blue-white-robotics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blue-white-robotics-data-license.yml
coverage:
  checked: '2026-08-07'
  detail: Bluewhite advertises a "Software SDK" and an "API platform" on its technology page but publishes no reference behind them — the only route is the contact form, and the Compass operator platform 302s every path, including /openapi.json, to a Keycloak OIDC login.
  evidence:
  - status: 200
    url: https://www.bluewhite.ai/technology
  - status: 302
    url: https://compass.bluewhite.ai/openapi.json
  - status: 503
    url: https://auth.bluewhite.ai/realms/maia-cloud/.well-known/openid-configuration
  - status: 404
    url: https://www.bluewhite.ai/.well-known/agent-card.json
  - status: 404
    url: https://www.bluewhite.ai/llms.txt
  reason: sales-gate
  state: gated
created: '2026-08-07'
description: 'Blue White Robotics Ltd. — operating as Bluewhite — is an Israeli off-road autonomy company founded in 2017 by Ben Alfi, Yair Shahar and Aviram Shmueli, headquartered in Tel Aviv with a US operation in Fresno, California. Bluewhite builds an OEM-agnostic autonomy stack that retrofits conventional vehicles into unmanned ground vehicles: Pathfinder, an aftermarket autonomy kit combining control, intelligence and perception modules over a distributed CAN network, and Compass, a cloud fleet-operations SaaS that lets operators remotely supervise, task and monitor an autonomous fleet. The company began in permanent-crop agriculture — autonomous spraying, mowing and harvest support across roughly 150,000 US acres for 20-plus growers — and has since extended the same GPS-denied navigation and perception stack to defense and homeland-security ground robotics. Elbit Systems'' FUSE acquired 100% of Blue White Robotics in 2026. Bluewhite markets a Software SDK and an "API platform" for
  OEM and system integration, but publishes no public developer portal, API reference, or machine-readable specification; the Compass operator platform sits behind a Keycloak/OIDC login and integration access runs through a contact-sales form.'
image: https://cdn.prod.website-files.com/63bbd401d9936c49d2edf55f/686fed1ea1aabd319517cf1b_BLUEWHITE-LOGO-HORIZONTAL-FULL_COLOR.png
layout: provider
modified: '2026-08-07'
name: Blue White Robotics
nav: Providers
network: true
overview: 'Blue White Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Autonomous Vehicles, Agriculture, and AgTech.


  Blue White Robotics'' developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blue-white-robotics/blue-white-robotics-2026-08-07T162645.png
security:
- kind: domain-security
  name: Blue White Robotics Domain Security
  slug: blue-white-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blue-white-robotics
tags:
- Company
- Robotics
- Autonomous Vehicles
- Agriculture
- AgTech
- Artificial Intelligence
- Fleet Management
- Defense
- Unmanned Ground Vehicles
- Israel
website: https://www.bluewhite.ai/
---
