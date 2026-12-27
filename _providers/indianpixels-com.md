---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Indian Pixels offering AI media generation services. Documentation and pricing are available on the developer portal.
  name: Indian Pixels API
  slug: indian-pixels-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/indianpixels-com/plans/indianpixels-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/indianpixels-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/indianpixels-com/llms/indianpixels-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indianpixels-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/indianpixels-com/well-known/indianpixels-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/indianpixels-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/indianpixels-com/hosts/indianpixels-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indianpixels-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/indianpixels-com/vendors/indianpixels-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indianpixels-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.indianpixels.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.indianpixels.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.indianpixels.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.indianpixels.com/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.indianpixels.com/developers
- group: company
  title: ''
  type: Blog
  url: https://www.indianpixels.com/blog
- group: auth
  href: https://artifacts.apis.io/indianpixels-com/security/indianpixels-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indianpixels-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indianpixels.com/
coverage:
  checked: '2026-11-12'
  detail: Developer portal provides API docs but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://www.indianpixels.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Indian Pixels is an AI creative studio offering image, video, audio, and lip‑sync generation using over 200 AI models such as Flux, Midjourney, Kling, Veo, Seedance, Suno and ElevenLabs. Plans start at ₹499/month, with higher tiers providing more credits, priority queue, REST API access and MCP tools. The platform targets creators, marketers and developers seeking affordable, high‑quality AI‑generated media.
image: https://www.indianpixels.com/og-image.png
layout: provider
modified: '2026-11-12'
name: Indian Pixels
nav: Providers
network: true
overview: 'Indian Pixels is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Creative, Media, Generator, and Indian Pixels.


  Indian Pixels'' developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Indian Pixels Plans Pricing
  plan_count: 5
  slug: indianpixels-com-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.79
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 20.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/indianpixels-com/indianpixels-com-2026-12-08T220350.png
security:
- kind: domain-security
  name: Indian Pixels Domain Security
  slug: indianpixels-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: indianpixels-com
tags:
- Artificial Intelligence
- Creative
- Media
- Generator
- Indian Pixels
website: https://indianpixels.com/
---
