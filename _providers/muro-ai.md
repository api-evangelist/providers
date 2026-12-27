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
- group: company
  title: ''
  type: Website
  url: https://muro.ai/
- group: company
  title: ''
  type: Blog
  url: https://muro.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Muro-AI
- group: auth
  href: https://artifacts.apis.io/muro-ai/security/muro-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muro-ai-domain-security.yml
created: '2026-07-17'
description: Muro AI is an early-stage construction-technology startup building PrecOS, a pre-construction operating system marketed as a pre-con manager's AI assistant that carries general contractors from scoping through handover. The platform applies domain-adapted large language models, image models, agentic workflows, RAG pipelines, and document/plan parsing (OCR and computer vision) to automate bid comparison, estimation, bill-of-materials, and budget updates for teams that still run on spreadsheets. Muro is backed by Techstars and integrates with industry tools such as Procore. As of this profiling the company publishes a marketing site, a blog, and careers pages, but exposes no public API, developer portal, SDKs, or technical documentation, so this record captures identity and a domain-security probe rather than an API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/muro-ai.png
layout: provider
modified: '2026-07-20'
name: Muro AI
nav: Providers
network: true
overview: 'Muro AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Technology, Preconstruction, and Artificial Intelligence.


  Muro AI''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.82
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/muro-ai/muro-ai-2026-08-07T184443.png
security:
- kind: domain-security
  name: Muro AI Domain Security
  slug: muro-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: muro-ai
tags:
- Company
- Construction
- Construction Technology
- Preconstruction
- Artificial Intelligence
- Machine Learning
- AI Agents
website: https://muro.ai/
---
