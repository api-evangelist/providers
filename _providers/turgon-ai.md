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
- description: API platform for Turgon AI offering AI-driven enterprise automation services.
  name: Turgon AI API
  slug: turgon-ai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/turgon-ai/llms/turgon-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turgon-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/turgon-ai/hosts/turgon-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turgon-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/turgon-ai/vendors/turgon-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/turgon-ai-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.turgon.ai/
- group: auth
  href: https://artifacts.apis.io/turgon-ai/security/turgon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turgon-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.turgon.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.turgon.ai/privacy-policy
- group: other
  href: https://artifacts.apis.io/turgon-ai/privacy/turgon-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/turgon-ai-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://dev.turgon.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Turgon AI provides AI-driven solutions for enterprise automation, offering a platform that integrates large language models, data pipelines, and workflow orchestration. The company focuses on enabling businesses to build custom AI applications without deep ML expertise, delivering tools for model deployment, monitoring, and scaling. Backed by a founder collective, Turgon AI aims to accelerate digital transformation across industries such as finance, healthcare, and logistics, emphasizing security, compliance, and ease of integration.
image: https://cdn.prod.website-files.com/68e77b470301548d2cff39c4/6aac3becd504f4bb62715ce3_SEO_1200x630.png
layout: provider
modified: '2026-10-29'
name: Turgon AI
nav: Providers
network: true
overview: 'Turgon AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Enterprise, and Platform.


  Turgon AI''s developer surface includes documentation and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 10.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/turgon-ai/turgon-ai-2026-11-03T145444.png
security:
- kind: domain-security
  name: Turgon AI Domain Security
  slug: turgon-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turgon-ai
tags:
- Company
- Artificial Intelligence
- Automation
- Enterprise
- Platform
website: https://www.turgon.ai/
---
