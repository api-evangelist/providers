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
- group: other
  title: IBM
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: auth
  href: https://artifacts.apis.io/seek-ai/security/seek-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seek-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seek.ai
- group: other
  title: ''
  type: Acquirer
  url: https://www.ibm.com/products/watsonx-ai-labs
created: '2026-07-17'
description: Seek AI was a New York City generative-AI enterprise data analytics company, backed by Battery Ventures, that built a conversational analytics agent letting business users query enterprise data in natural language and receive trustworthy answers (translating plain-language questions into SQL and narrative results over a company's own databases and warehouses). In 2025 Seek AI was acquired by IBM and folded into IBM watsonx AI Labs, a developer-first agentic-AI innovation hub in New York City; the company no longer operates an independent product, developer program, or public API. Its former developer subdomain (developers.seek.ai) now redirects to IBM's watsonx AI Labs, and the standalone seek.ai marketing site is no longer served. This API Evangelist profile records Seek AI as an acquired portfolio company and carries no live API surface to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seek-ai.png
layout: provider
modified: '2026-07-21'
name: Seek AI
nav: Providers
network: true
overview: Seek AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Data Analytics, and Natural Language Query.
random_paper: 31
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.37
      facet: regulatory
      mean: 17.9
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.45
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seek-ai/seek-ai-2026-10-11T193240.png
security:
- kind: domain-security
  name: Seek AI Domain Security
  slug: seek-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: seek-ai
tags:
- Company
- Artificial Intelligence
- Generative AI
- Data Analytics
- Natural Language Query
- Enterprise Data
- Business Intelligence
- Acquired
- IBM watsonx
website: https://www.seek.ai
---
