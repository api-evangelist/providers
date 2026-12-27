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
  href: https://artifacts.apis.io/helmai/plans/helmai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helmai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/helmai/rate-limits/helmai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/helmai-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/helmai/security/helmai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helmai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/helmai/llms/helmai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helmai-llms.txt
- group: design
  href: https://artifacts.apis.io/helmai/conformance/helmai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helmai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/helmai/conformance/helmai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/helmai-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://helm.ai/
- group: company
  title: ''
  type: Blog
  url: https://helm.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://helm.ai/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/helm-ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helm.ai/privacy-policy
- group: company
  title: ''
  type: Press
  url: https://helm.ai/news
- group: company
  title: ''
  type: PressKit
  url: https://helm.ai/press-kit
- group: other
  href: https://artifacts.apis.io/helmai/privacy/helmai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helmai-privacy-policy.yml
coverage:
  checked: '2026-08-22'
  detail: Helm.ai licenses embedded perception and autonomy software into OEM vehicle programs (Honda, Volkswagen) and runs no developer surface whatsoever — api./docs./developer./ app./console./status.helm.ai are all NXDOMAIN, /developers /api /sdk /documentation /pricing and every /.well-known/ path return 404 from its Webflow marketing site, and the strings "SDK", "developer" and "docs" appear ZERO times across its seven product and technology pages, which all end at a "BOOK A DEMO" contact form.
  evidence:
  - status: 404
    url: https://helm.ai/openapi.json
  - status: 404
    url: https://helm.ai/developers
  - status: 404
    url: https://helm.ai/.well-known/agent-card.json
  - status: 404
    url: https://helm.ai/.well-known/api-catalog
  - status: 404
    url: https://helm.ai/graphql
  - status: 200
    url: https://api.github.com/orgs/helm-ai/repos
  - status: 200
    url: https://helm.ai/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Helm.ai is an AI software company for autonomous driving and robotics, founded in 2016 and headquartered in Redwood City, California. It develops camera-first perception, path prediction and end-to-end autonomy stacks — Helm.ai Vision and Helm.ai Driver — alongside the generative AI development and validation tools VidGen-3, GenSim-3 and WorldGen-1, all trained with its proprietary Deep Teaching unsupervised learning method. The software is licensed to automotive OEMs and Tier 1 suppliers (Honda, Volkswagen, Ambarella, NVIDIA, Qualcomm, Texas Instruments) as embedded, hardware-agnostic components for production vehicle programs rather than as a public developer API. As of 2026-08-22 the company publishes no developer portal, API reference, SDK, or machine-readable specification on any host it controls.
image: https://cdn.prod.website-files.com/65f47b0c0401bc4c08dd802a/6664edcabcd4c93b85b3c222_256x256.png
layout: provider
modified: '2026-08-22'
name: Helm.ai
nav: Providers
network: true
overview: 'Helm.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Autonomous Driving, Automotive, and ADAS.


  Helm.ai''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: Helm.ai Plans Pricing
  plan_count: 0
  slug: helmai-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Helm.ai Rate Limits
  slug: helmai-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.62
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helmai/helmai-2026-09-02T145720.png
security:
- kind: domain-security
  name: Helm.ai Domain Security
  slug: helmai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helmai
tags:
- Company
- Artificial Intelligence
- Autonomous Driving
- Automotive
- ADAS
- Computer Vision
- Machine Learning
- Generative AI
- Simulation
- Robotics
website: https://helm.ai/
---
