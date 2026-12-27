---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  href: https://artifacts.apis.io/imgedify-com/plans/imgedify-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imgedify-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/imgedify-com/llms/imgedify-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imgedify-com-llms.txt
- group: other
  href: https://artifacts.apis.io/imgedify-com/hosts/imgedify-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imgedify-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/imgedify-com/vendors/imgedify-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imgedify-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imgedify.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imgedify.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://imgedify.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://imgedify.com/blog
- group: auth
  href: https://artifacts.apis.io/imgedify-com/security/imgedify-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgedify-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imgedify.com/
coverage:
  checked: '2026-11-12'
  detail: The provider's documentation site returns HTML rendered by JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://imgedify.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: ImgEdify provides a free online AI photo editor and image generator, allowing users to edit photos or create images from text prompts. The platform offers various AI models, lets users compare credit costs, and includes features like text‑to‑image generation, image enhancement, and style transfer, catering to both casual creators and professionals seeking AI‑powered visual content.
image: https://cdn.imgedify.com/media/image/2025/05/696e8b51b300af5e325b83df67598d77.webp
layout: provider
modified: '2026-11-12'
name: ImgEdify
nav: Providers
network: true
overview: 'ImgEdify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Photo Editing, Image Generation, Free, and Online.


  ImgEdify''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: ImgEdify Plans Pricing
  plan_count: 3
  slug: imgedify-com-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 17.9
      score: 7.9
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imgedify-com/imgedify-com-2026-12-08T220218.png
security:
- kind: domain-security
  name: ImgEdify Domain Security
  slug: imgedify-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: imgedify-com
tags:
- Artificial Intelligence
- Photo Editing
- Image Generation
- Free
- Online
website: https://imgedify.com/
---
