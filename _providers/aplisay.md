---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://llm-agent.aplisay.com/api
  baseurl_source: declared
  description: Create, run and observe LLM-powered voice agents.
  name: LLM Agent API
  slug: llm-agent-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/aplisay/json-ld/aplisay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aplisay-context.jsonld
- group: design
  href: https://artifacts.apis.io/aplisay/vocabulary/aplisay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aplisay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aplisay/data-model/aplisay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aplisay-data-model.yml
- group: design
  href: https://artifacts.apis.io/aplisay/conformance/aplisay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aplisay-conformance.yml
- group: other
  href: https://artifacts.apis.io/aplisay/hosts/aplisay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aplisay-hosts.yml
- group: other
  href: https://artifacts.apis.io/aplisay/vendors/aplisay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aplisay-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aplisay/security/aplisay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aplisay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aplisay/authentication/aplisay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aplisay-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://aplisay.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://aplisay.com/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aplisay
created: '2026-11-29'
description: Aplisay is an open-source conversational AI platform that enables developers to build voice agents using JSON-defined prompts, models, voices, and tools. The platform supports phone calls over SIP and browser interactions via WebRTC, and is released under the MIT license. Users can self‑host the stack with Docker Compose, run a health check at /api/health, and access the full OpenAPI specification at /api/api-docs. Commercial hosted access is available by agreement, while the core code is available on GitHub.
jsonld:
- class_count: 85
  name: Aplisay Context
  property_count: 332
  slug: aplisay-context
layout: provider
modified: '2026-11-29'
name: Aplisay
nav: Providers
network: true
overview: 'Aplisay is listed with 1 API on the [APIs.io](https://apis.io/) network: LLM Agent API. Tagged areas include Company, Conversational AI, Voice, Open Source, and MIT License.


  The Aplisay catalog on APIs.io includes 1 JSON-LD context.


  Aplisay''s developer surface includes authentication, documentation, getting-started guide, and 8 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 17.9
      score: 11.3
      weight: 0.15
    base: 20.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.05
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 8.3
    contract_quality: 22.6
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 19.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aplisay/aplisay-2026-12-08T192451.png
security:
- kind: authentication
  name: Aplisay Authentication
  slug: aplisay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Aplisay Domain Security
  slug: aplisay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aplisay
tags:
- Company
- Conversational AI
- Voice
- Open Source
- MIT License
---
