---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/prenav/plans/prenav-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prenav-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.prenav.com/news/
- group: auth
  href: https://artifacts.apis.io/prenav/security/prenav-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prenav-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prenav.com/
- group: company
  title: ''
  type: About
  url: https://www.prenav.com/aboutus
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prenav.com/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prenav.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.prenav.com/contact-us
- group: company
  title: ''
  type: News
  url: https://www.prenav.com/news
- group: company
  title: ''
  type: Jobs
  url: https://www.prenav.com/jobs
- group: other
  title: ''
  type: UseCases
  url: https://www.prenav.com/usecases
- group: other
  title: ''
  type: Product
  url: https://www.prenav.com/product-xyz
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prenav
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/prenavinc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/prenavcorp
- group: agent
  href: https://artifacts.apis.io/prenav/llms/prenav-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prenav-llms.txt
- group: commercial
  href: https://artifacts.apis.io/prenav/terms/prenav-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prenav-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prenav/privacy/prenav-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prenav-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prenav/eligibility/prenav-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prenav-eligibility.yml
coverage:
  checked: '2026-08-26'
  detail: PRENAV sells PRENAV.XYZ as a hosted end-user inspection application with no developer program of any kind — /api, /docs, /developers, /openapi.json, /swagger.json, /llms.txt and every /.well-known/ path all return a real 404 on www.prenav.com, no package exists on npm/PyPI/RubyGems/crates.io, and the prenav.xyz application domain named in PRENAV's own Terms of Use no longer resolves on any public resolver.
  evidence:
  - status: 404
    url: https://www.prenav.com/openapi.json
  - status: 404
    url: https://www.prenav.com/developers
  - status: 404
    url: https://www.prenav.com/.well-known/agent-card.json
  - status: 0
    url: https://demo2.prenav.xyz
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: PRENAV, Inc. is a Belmont, California company that automates the visual inspection of large civil and industrial structures using commercially available drones, photogrammetry and deep learning. Its PRENAV.XYZ web platform stitches thousands of drone photographs into a high-resolution 3D point-cloud digital twin, then runs machine-learning models over that twin to detect cracking in concrete, spalling, exposed rebar, cracks in steel and rust, resolving features under 0.2mm and tracking change over time. A second line, Synthetic Imagery as a Service, procedurally renders thousands of annotated photoreal defect images each month to augment a customer's own AI training sets. PRENAV publishes no developer program, no public API, and no machine-readable API description; the product is sold as an enterprise service through a contact form.
image: https://images.squarespace-cdn.com/content/5c86f3b7e66669535a6c9f4e/1552348158584-N3TXONPXQMFUWZZ4B658/PRENAV_RGB_Color+Gradient.png?content-type=image%2Fpng
layout: provider
modified: '2026-10-06'
name: Prenav
nav: Providers
network: true
overview: 'Prenav is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Infrastructure Inspection, Digital Twin, and Deep Learning.


  Prenav''s developer surface includes engineering blog, support, product news, YouTube channel, and 15 more developer resources.'
plans:
- name: Prenav Plans Pricing
  plan_count: 0
  slug: prenav-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.74
  coverage:
    artifact_dirs: 10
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
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prenav/prenav-2026-09-02T151932.png
security:
- kind: domain-security
  name: Prenav Domain Security
  slug: prenav-domain-security
  summary_line: TLSv1.3 · HSTS
slug: prenav
tags:
- Company
- Drones
- Infrastructure Inspection
- Digital Twin
- Deep Learning
- Computer Vision
- Photogrammetry
- Synthetic Data
- Asset Management
- Construction Technology
website: https://www.prenav.com/
---
