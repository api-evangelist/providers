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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/smartex/security/smartex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartex.ai
- group: company
  title: ''
  type: Blog
  url: https://www.smartex.ai/blog
- group: company
  title: ''
  type: Press
  url: https://www.smartex.ai/press
- group: start
  title: ''
  type: Login
  url: https://fact.smartex.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.smartex.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartex.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartex.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/smartex/terms/smartex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smartex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smartex/privacy/smartex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smartex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smartex/eligibility/smartex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smartex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smartex/ai-preferences/smartex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smartex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smartex/data-license/smartex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smartex-data-license.yml
created: '2026-07-17'
description: Smartex is an AI and computer-vision company founded in 2018 and headquartered in Porto, Portugal that builds hardware-enabled software for the textile manufacturing industry. Its systems inspect fabric in real time on the knitting machine to detect defects at the source, cutting textile waste, CO2 emissions, water, energy and rework. The product suite spans CORE (a machine-vision inspection add-on for circular knitting machines), FACT (an all-in-one digital factory-management platform for production visibility and quality control) and LOOP (supply-chain communication and traceability). Smartex is backed by Lightspeed Venture Partners, DCVC, Tony Fadell's Build Collective, H&M Group, SOSV/HAX, Spider Capital, Momenta Ventures and Fashion for Good. It does not currently publish a public developer API, SDK, or developer portal; customer access is through the FACT platform login. This profile was surfaced from the VC-portfolio pipeline and enriched from Smartex's public web surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartex.png
layout: provider
modified: '2026-07-21'
name: Smartex
nav: Providers
network: true
overview: 'Smartex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Textiles, Manufacturing, Computer Vision, and Artificial Intelligence.


  Smartex''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 15.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smartex/smartex-2026-09-02T155917.png
security:
- kind: domain-security
  name: Smartex Domain Security
  slug: smartex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: smartex
tags:
- Company
- Textiles
- Manufacturing
- Computer Vision
- Artificial Intelligence
- Quality Control
- Sustainability
- Industrial IoT
- Hardware
website: https://www.smartex.ai
---
