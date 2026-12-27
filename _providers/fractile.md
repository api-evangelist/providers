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
- group: company
  title: ''
  type: Website
  url: https://fractile.ai
- group: company
  title: ''
  type: About
  url: https://fractile.ai/about
- group: company
  title: ''
  type: Blog
  url: https://fractile.ai/news
- group: operate
  title: ''
  type: Support
  url: https://fractile.ai/#contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fractile-landing-page.cdn.prismic.io/fractile-landing-page/ajWUko1P9HI4UwKB_Fractile-Websitetermsofuse.docx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fractile-landing-page.cdn.prismic.io/fractile-landing-page/ajWUkI1P9HI4UwJ__Fractile-PrivacyPolicy.docx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fractile/
- group: auth
  href: https://artifacts.apis.io/fractile/security/fractile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fractile-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fractile/terms/fractile-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fractile-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fractile/privacy/fractile-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fractile-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fractile/eligibility/fractile-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fractile-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fractile/ai-preferences/fractile-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fractile-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fractile/data-license/fractile-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fractile-data-license.yml
created: '2026-07-17'
description: Fractile is a UK-based semiconductor startup, founded in 2022 and headquartered in London with an engineering base in Bristol, designing a new class of AI inference processors. Its architecture physically interleaves memory and compute to overcome the memory-bandwidth bottleneck that limits large language model inference, targeting frontier model serving up to 25x faster and at roughly 1/10th the cost of existing hardware. The company takes a full-stack approach spanning transistor-level circuit design through cloud inference server logic, and in May 2026 raised $220M to build the next generation of inference hardware. Backers include Accel and Felicis. Led by founder and CEO Walter Goodwin, Fractile is a hardware/compute company and does not currently publish a public developer API, SDK, or developer portal.
image: https://images.prismic.io/fractile-landing-page/aEg02bh8WN-LV75U_Thumbnail.jpg
layout: provider
modified: '2026-07-19'
name: Fractile
nav: Providers
network: true
overview: 'Fractile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Semiconductors, Inference, and AI Hardware.


  Fractile''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.38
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.4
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
screenshot: https://apis.io/screenshots/fractile/fractile-2026-10-11T185719.png
security:
- kind: domain-security
  name: Fractile Domain Security
  slug: fractile-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fractile
tags:
- Company
- Artificial Intelligence
- Semiconductors
- Inference
- AI Hardware
- Compute
- Chips
- Deep Learning
website: https://fractile.ai
---
