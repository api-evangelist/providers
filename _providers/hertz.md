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
  href: https://artifacts.apis.io/hertz/security/hertz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hertz-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hertz/llms/hertz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hertz-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hertz
- group: company
  title: ''
  type: Website
  url: https://www.hertz.com
- group: operate
  title: ''
  type: Support
  url: https://www.hertz.com/supporthub/
- group: company
  title: ''
  type: Blog
  url: https://www.hertz.com/us/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hertz.com/rentacar/navigation/templates/legalView.jsp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hertz.com/rentacar/privacypolicy/index.jsp?targetPage=privacyPolicyView.jsp
- group: commercial
  href: https://artifacts.apis.io/hertz/terms/hertz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hertz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hertz/eligibility/hertz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hertz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hertz/ai-preferences/hertz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hertz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hertz/data-license/hertz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hertz-data-license.yml
coverage:
  checked: '2026-09-13'
  detail: Hertz's own Travel Agent "GDS Tools" page hands integrators quick-reference guides for Amadeus, Galileo by Travelport, SABRE Travel Network and Worldspan instead of publishing an API reference, and the only developer-shaped hostname, developers.hertz.com, is a dangling Akamai CNAME whose certificate does not match the name.
  evidence:
  - status: 200
    url: https://www.hertz.com/rentacar/misc/index.jsp?targetPage=GDSindex_TA.jsp
  - status: 0
    url: https://developers.hertz.com/
  - status: 404
    url: https://api.hertz.com/openapi.json
  - status: 403
    url: https://api.hertz.io/openapi.json
  - status: 404
    url: https://www.hertz.com/.well-known/api-catalog
  reason: marketplace-only
  state: gated
created: '2026-03-21'
description: 'The Hertz Corporation is a global vehicle rental company operating the Hertz, Dollar and Thrifty brands from airport and neighbourhood locations in roughly 160 countries, renting cars, vans and trucks to leisure, corporate, government and rideshare customers and running the Hertz Gold Plus Rewards loyalty programme. Hertz publishes no public developer programme: probing on 2026-09-13 found no developer portal, no OpenAPI or other machine-readable contract, no SDKs, no first-party MCP server and no /.well-known/ discovery documents on any Hertz host. Third-party integrators reach Hertz rates and availability through the global distribution systems — Amadeus, Sabre and Travelport — which Hertz''s own Travel Agent GDS Tools page directs them to, rather than through a first-party API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hertz.png
layout: provider
modified: '2026-09-13'
name: Hertz
nav: Providers
network: true
overview: 'Hertz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Car Rental, Vehicle Rental, Travel, and Mobility.


  Hertz''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hertz/hertz-2026-10-11T190527.png
security:
- kind: domain-security
  name: Hertz Domain Security
  slug: hertz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hertz
tags:
- Fortune 500
- Car Rental
- Vehicle Rental
- Travel
- Mobility
- Transportation
- Fleet Management
website: https://www.hertz.com
---
