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
api_count: 1
apis:
- description: haimaAPI compatible OpenAI‑style RESTful API offering models, chat completions and embeddings.
  name: haimaAPI
  slug: haimaapi
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/haimacloud/hosts/haimacloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/haimacloud-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://render.haimacloud.com/docs-center/terms-company.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://render.haimacloud.com/docs-center/privacy-company.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.haimacloud.com/guide/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.haimacloud.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HAIMACloud
- group: auth
  href: https://artifacts.apis.io/haimacloud/security/haimacloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haimacloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.haimacloud.com
coverage:
  checked: '2026-12-03'
  detail: Documentation provides a base URL and endpoint list but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.haimacloud.com/api/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Haimacloud, founded in 2014 in Beijing, China, provides GPU-as-a-Service (GPUaaS) and a full‑stack AI platform that powers native intelligent agents, cloud rendering, and multimodal AI applications. The company operates a global compute network, offering unified model access via haimaAPI, real‑time rendering, and AI‑enhanced content creation services. It aims to advance the “AI+Content” ecosystem, supporting developers, enterprises, and creators with scalable infrastructure and AI services.
image: https://www.haimacloud.com/seo/og-brand.png
layout: provider
modified: '2026-12-03'
name: Haimacloud
nav: Providers
network: true
overview: 'Haimacloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Haimacloud''s developer surface includes getting-started guide, documentation, and 6 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.92
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haimacloud/haimacloud-2026-12-08T213745.png
security:
- kind: domain-security
  name: Haimacloud Domain Security
  slug: haimacloud-domain-security
  summary_line: TLSv1.2
slug: haimacloud
tags:
- Company
website: https://www.haimacloud.com
---
