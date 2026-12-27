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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/magnusmetal/plans/magnusmetal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magnusmetal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/magnusmetal/rate-limits/magnusmetal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/magnusmetal-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/magnusmetal/security/magnusmetal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magnusmetal-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/magnusmetal/llms/magnusmetal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magnusmetal-llms.txt
- group: company
  title: ''
  type: Website
  url: https://magnusmetal.com/
- group: company
  title: ''
  type: About
  url: https://magnusmetal.com/about/
- group: operate
  title: ''
  type: Support
  url: https://magnusmetal.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magnusmetal.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magnusmetal.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://magnusmetal.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/magnusmetal/
- group: commercial
  href: https://artifacts.apis.io/magnusmetal/terms/magnusmetal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/magnusmetal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/magnusmetal/privacy/magnusmetal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/magnusmetal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/magnusmetal/eligibility/magnusmetal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/magnusmetal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/magnusmetal/ai-preferences/magnusmetal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/magnusmetal-ai-preferences.yml
coverage:
  checked: '2026-08-25'
  detail: Magnus Metal manufactures metal castings and Digital Casting machines; its entire public web presence is six WordPress pages plus job listings, with no developer, docs or API section anywhere in its sitemap, and api./docs./developer.magnusmetal.com do not resolve in DNS.
  evidence:
  - status: 200
    url: https://magnusmetal.com/
  - status: 200
    url: https://magnusmetal.com/page-sitemap.xml
  - status: 404
    url: https://magnusmetal.com/openapi.json
  - status: 404
    url: https://magnusmetal.com/.well-known/agent-card.json
  - status: 404
    url: https://magnusmetal.com/docs
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: 'Magnus Metal (MagnusMetal Ltd.) is an Israeli advanced-manufacturing company bringing metal casting into the Industry 4.0 era with its patent-pending Digital Casting System. Founded in 2017 and headquartered at the Revadim Industrial Park in Kibbutz Revadim, Israel, the company builds machines that combine additive-manufacturing and casting principles: a slicer designs a ceramic mold layer by layer and solid alloy is deposited into each layer, so parts are produced from widely available solid metals rather than powders and with no hard tooling. The company markets the process for powertrains, engines, industrial machinery and structural components, claiming removal of 6-18 weeks of tooling lead time, up to 70% raw-material savings and roughly 50% lower energy use. Magnus Metal is a hardware and materials manufacturer - it sells castings and casting systems, not software - and publishes no public developer program, API, SDK or machine-readable contract of any kind.'
image: https://magnusmetal.com/wp-content/uploads/2023/01/Magnus-Elements_02_layers_04_00000.jpg
layout: provider
modified: '2026-08-25'
name: MagnusMetal
nav: Providers
network: true
overview: 'MagnusMetal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Advanced Manufacturing, Metal Casting, and 3D Printing.


  MagnusMetal''s developer surface includes support and 14 more developer resources.'
plans:
- name: MagnusMetal Plans Pricing
  plan_count: 0
  slug: magnusmetal-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: MagnusMetal Rate Limits
  slug: magnusmetal-rate-limits
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.62
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magnusmetal/magnusmetal-2026-09-02T150402.png
security:
- kind: domain-security
  name: MagnusMetal Domain Security
  slug: magnusmetal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: magnusmetal
tags:
- Company
- Manufacturing
- Advanced Manufacturing
- Metal Casting
- 3D Printing
- Industrial
- Materials
- Hardware
- Industry 4.0
- Israel
website: https://magnusmetal.com/
---
