---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Tettra Agentic Access
  operation_count: 2
  slug: tettra-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.tettra.co/api
  baseurl_source: declared
  description: The Teams API from Tettra — 2 operation(s) for teams.
  name: Tettra Teams API
  slug: tettra-teams-api
artifact_total: 15
collections:
- collection_type: open
  name: Tettra REST Teams API
  slug: open-tettra-teams-api
common:
- group: other
  href: https://artifacts.apis.io/tettra/capabilities/tettra-capability-edges.yml
  title: Tettra Business Capability Map
  type: CapabilityMap
  url: capabilities/tettra-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tettra/agentic-access/tettra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tettra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tettra/security/tettra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tettra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tettra/authentication/tettra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tettra-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tettra.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.tettra.com/api-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://tettra.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.tettra.co/
- group: operate
  title: ''
  type: Status
  url: https://tettra.statuspage.io/
- group: company
  title: ''
  type: Blog
  url: https://tettra.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tettra
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Tettra
- group: build
  title: ''
  type: Integrations
  url: https://tettra.com/product/
- group: commercial
  href: https://artifacts.apis.io/tettra/plans/tettra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tettra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tettra/rate-limits/tettra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tettra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tettra/finops/tettra-finops.yml
  title: ''
  type: FinOps
  url: finops/tettra-finops.yml
created: '2026-06-13'
description: Tettra is an AI-powered knowledge management system that helps teams curate company policies, processes, and knowledge articles into a searchable internal wiki. It provides a REST API for managing pages, categories, and Q&A workflows, with an AI assistant (Kai) integrated directly into Slack and Microsoft Teams to answer repetitive questions from your knowledge base automatically.
examples:
- key_count: 6
  name: Create Question Request
  slug: create-question-request
- key_count: 3
  name: Search Response
  slug: search-response
finops:
- has_sources: false
  method: generated
  name: Tettra Finops
  primary_unit: ''
  service_category: ''
  slug: tettra-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tettra.png
json_schemas:
- name: Category
  property_count: 3
  slug: category
- name: CreateQuestionRequest
  property_count: 6
  slug: create-question-request
- name: PageResult
  property_count: 7
  slug: page-result
jsonld:
- class_count: 9
  name: Tettra Context
  property_count: 0
  slug: tettra
layout: provider
modified: '2026-06-13'
name: Tettra
nav: Providers
network: true
overview: 'Tettra publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Teams API. Tagged areas include Knowledge Management, Artificial Intelligence, Team Collaboration, Wiki, and Slack Integration.


  The Tettra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tettra''s developer surface includes authentication, documentation, pricing, changelog, status page, engineering blog, GitHub presence, and 9 more developer resources.'
plans:
- name: Tettra Plans Pricing
  plan_count: 2
  slug: tettra-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Tettra Rate Limits
  slug: tettra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tettra — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tettra-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.64
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 63.9
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tettra/tettra-2026-06-20T195201.png
security:
- kind: authentication
  name: Tettra Authentication
  slug: tettra-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tettra Domain Security
  slug: tettra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tettra
tags:
- Knowledge Management
- Artificial Intelligence
- Team Collaboration
- Wiki
- Slack Integration
- Q&A Bot
- Internal Documentation
website: https://tettra.com/
---
