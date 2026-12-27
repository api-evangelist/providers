---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.aessensegrows.com/en/
- group: operate
  title: ''
  type: Support
  url: https://www.aessensegrows.com/en/contact-us-cultivation
- group: company
  title: ''
  type: Blog
  url: https://www.aessensegrows.com/en/resources/plant-science-test-kitchen-blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aessensegrows.com/en/corporate/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aessensegrows.com/en/corporate/privacy
- group: auth
  href: https://artifacts.apis.io/aessenseholding/security/aessenseholding-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aessenseholding-domain-security.yml
- group: design
  href: https://artifacts.apis.io/aessenseholding/conformance/aessenseholding-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aessenseholding-conformance.yml
- group: build
  href: https://artifacts.apis.io/aessenseholding/packages/aessenseholding-packages.yml
  title: ''
  type: Packages
  url: packages/aessenseholding-packages.yml
- group: commercial
  href: https://artifacts.apis.io/aessenseholding/plans/aessenseholding-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aessenseholding-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aessenseholding/rate-limits/aessenseholding-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aessenseholding-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/aessenseholding/llms/aessenseholding-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aessenseholding-llms.txt
- group: commercial
  href: https://artifacts.apis.io/aessenseholding/terms/aessenseholding-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aessenseholding-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aessenseholding/privacy/aessenseholding-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aessenseholding-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aessenseholding/eligibility/aessenseholding-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aessenseholding-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aessenseholding/ai-preferences/aessenseholding-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aessenseholding-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aessenseholding/data-license/aessenseholding-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aessenseholding-data-license.yml
coverage:
  checked: '2026-09-12'
  detail: AEssenseGrows sells aeroponic SmartFarm hardware whose Guardian Grow Manager control software ships bundled with the machines as an operator web application reached by demo request — there is no developer portal, no API reference and no GitHub organization, the public Technical Document Library is product brochures and UL/CE datasheets in PDF, and the one regulated machine interface the company is on record as touching (California Metrc seed-to-sale) is one Guardian consumes, not one it publishes.
  evidence:
  - status: 200
    url: https://www.aessensegrows.com/en/
  - status: 200
    url: https://www.aessensegrows.com/sitemap.xml
  - status: 404
    url: https://www.aessensegrows.com/openapi.json
  - status: 404
    url: https://www.aessensegrows.com/.well-known/agent-card.json
  - status: 404
    url: https://www.aessensegrows.com/llms.txt
  - status: 200
    url: https://api.github.com/search/users?q=aessense
  reason: no-developer-program
  state: none
created: '2026-09-12'
description: 'AEssenseGrows is the operating brand of AEssense Corporation (held as AEssense Holding), a precision agtech manufacturer founded in Silicon Valley in 2014 by Robert Chen and headquartered at 205 E Alma Ave, San Jose, California, with a second facility in Jiading, Shanghai. It designs and builds fully automated zero-soil aeroponic SmartFarms for commercial indoor growers — the modular, stackable AEtrium-2.1 cloning and vegging system, the AEtrium-4 and Double Deck AEtrium-4 bloom systems, the compact Nursery-6, and the AEtrium Automated Dosing Unit — together with the AExcel, Aerix, AEdge and Blaze LED and horticultural lighting lines and a design-build-test-train-transfer consulting practice. The hardware is wired with a blanket of precision sensors and driven by Guardian Grow Manager, the company''s own control software, which automates nutrient dosing, irrigation, photoperiod, pH, CO2, humidity and temperature against customer-authored Grow Plan recipes, logs and analyzes
  the resulting grow data, and offers remote access and alerting from any browser. A second brand, AEssenseFresh (aessensefresh.com), takes the same platform to leafy greens and fresh produce; the cannabis line has been licensed to integrate California''s Metrc seed-to-sale system, which makes Guardian a consumer of a third-party regulatory API rather than a producer of one. AEssenseGrows operates no public developer program: there is no developer portal, no API reference, no OpenAPI, AsyncAPI, GraphQL SDL or Postman collection, no first-party SDK on any package registry, and no GitHub organization. Guardian ships only as an end-user product bundled with the hardware it controls, and the public Technical Document Library is product brochures and UL/CE datasheets in PDF. Customer documentation beyond that sits behind a Grow Partner Portal private-access request form.'
image: https://www.aessensegrows.com/hubfs/AEssense%20Grows%20Logo%20V00%20MIXED%202.png
layout: provider
modified: '2026-09-12'
name: AEssenseGrows
nav: Providers
network: true
overview: 'AEssenseGrows is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Aeroponics, and Hydroponics.


  AEssenseGrows'' developer surface includes support, engineering blog, and 14 more developer resources.'
plans:
- name: AEssenseGrows Plans Pricing
  plan_count: 0
  slug: aessenseholding-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: AEssenseGrows Rate Limits
  slug: aessenseholding-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 14.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.66
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aessenseholding/aessenseholding-2026-10-11T092955.png
security:
- kind: domain-security
  name: AEssenseGrows Domain Security
  slug: aessenseholding-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aessenseholding
tags:
- Company
- Agriculture
- AgTech
- Aeroponics
- Hydroponics
- Vertical Farming
- Controlled Environment Agriculture
- Indoor Farming
- Automation
- Industrial IoT
- LED Lighting
- Cannabis
- Hardware
- Manufacturing
website: https://www.aessensegrows.com/en/
---
