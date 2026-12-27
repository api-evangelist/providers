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
  href: https://artifacts.apis.io/wayve/security/wayve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wayve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wayve.ai
- group: company
  title: ''
  type: AboutUs
  url: https://wayve.ai/about/
- group: company
  title: ''
  type: Newsroom
  url: https://wayve.ai/press/
- group: company
  title: ''
  type: Blog
  url: https://wayve.ai/thinking/
- group: other
  title: ''
  type: Research
  url: https://wayve.ai/science/
- group: other
  title: ''
  type: Technology
  url: https://wayve.ai/technology/
- group: other
  title: ''
  type: Product
  url: https://wayve.ai/product/
- group: other
  title: ''
  type: Safety
  url: https://wayve.ai/safety/
- group: company
  title: ''
  type: Careers
  url: https://wayve.ai/careers/
- group: operate
  title: ''
  type: Contact
  url: https://wayve.ai/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wayve
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/wayve_ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@wayve_ai
created: '2026-05-23'
description: Wayve is a London-based embodied AI company pioneering AV2.0, an end-to-end, mapless, vehicle-agnostic approach to autonomous driving built on large-scale self-supervised learning rather than hand-engineered HD maps and rule stacks. Wayve's core technology stack includes the Wayve AI Driver (the production driving stack licensed to automakers), GAIA generative world models that synthesize realistic driving video from text and serve as simulators for policy training, and LINGO, a vision-language-action research line that uses natural language to train and explain driving decisions. Backed by SoftBank, Microsoft, NVIDIA, and Uber with a 1.5 billion USD funding round, Wayve is partnering with Nissan, Mercedes-Benz, and Stellantis on production programmes, and with Uber and Nissan on a Tokyo robotaxi launch. Wayve does not publish a public developer API; its public surface is research, press, and product positioning material.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wayve.png
layout: provider
modified: '2026-05-23'
name: Wayve
nav: Providers
network: true
overview: 'Wayve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Autonomous Vehicles, Embodied AI, End-to-End Learning, World Models, and Generative AI.


  Wayve''s developer surface includes engineering blog, YouTube channel, and 12 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 17.9
      score: 3.1
      weight: 0.15
    base: 5.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.02
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.2
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wayve/wayve-2026-06-20T201301.png
security:
- kind: domain-security
  name: Wayve Domain Security
  slug: wayve-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wayve
tags:
- Autonomous Vehicles
- Embodied AI
- End-to-End Learning
- World Models
- Generative AI
- Self-Driving
- AV2.0
- GAIA
- LINGO
website: https://wayve.ai
---
