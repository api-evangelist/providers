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
- group: other
  href: https://artifacts.apis.io/shiraz-ai/hosts/shiraz-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shiraz-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/shiraz-ai/vendors/shiraz-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shiraz-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://shiraz.ai
- group: auth
  href: https://artifacts.apis.io/shiraz-ai/security/shiraz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shiraz-ai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://shiraz.ai/blog/
- group: company
  title: ''
  type: Careers
  url: https://shiraz.ai/join-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shiraz-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/Shiraz_AI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/watch?v=OoQvOGrycDg
coverage:
  checked: '2026-12-23'
  detail: shiraz.ai is a four-page static site (home, blog, careers) selling an on-site robot hardware+model deployment; it links no docs, API, SDK or developer page, and /docs, /openapi.json and the api.shiraz.ai and docs.shiraz.ai hosts do not serve one.
  evidence:
  - status: 200
    url: https://shiraz.ai
  - status: 404
    url: https://shiraz.ai/docs
  - status: 404
    url: https://shiraz.ai/openapi.json
  - status: 200
    url: https://shiraz.ai/blog/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Shiraz AI is a Y Combinator-backed (S26) robotics company in San Francisco and Boston that builds a robot foundation model which learns a new manufacturing task from a single human video demonstration, adapting in context without retraining, and delivers it working on the customer's line as a full stack of hardware, model and on-site deployment for high-mix manufacturing. It publishes no public API, SDK or developer program.
image: https://shiraz.ai/assets/og-image.png
layout: provider
modified: '2026-12-23'
name: Shiraz AI
nav: Providers
network: true
overview: 'Shiraz AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Manufacturing, and Foundation Models.


  Shiraz AI''s developer surface includes engineering blog, YouTube channel, and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.75
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shiraz AI Domain Security
  slug: shiraz-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: shiraz-ai
tags:
- Company
- Robotics
- Artificial Intelligence
- Manufacturing
- Foundation Models
- Industrial Automation
website: https://shiraz.ai
---
