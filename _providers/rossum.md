---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Rossum Agentic Access
  operation_count: 9
  slug: rossum-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- description: REST API for managing organizations, users, workspaces, queues, schemas, documents, annotations and webhook/serverless extensions (hooks). Token authentication; access tokens valid ~162 hours by defau
  name: Rossum REST API v1
  slug: rest-v1
- description: Same REST surface served from each customer's tenant subdomain (https://<tenant>.rossum.app/api/v1/) for organisations created after November 2022 or migrated to the new platform.
  name: Rossum Tenant API (rossum.app)
  slug: tenant-app
- baseURL: https://api.elis.rossum.ai/v1
  baseurl_source: declared
  description: The Annotations API from Rossum — 2 operation(s) for annotations.
  name: Rossum Annotations API
  slug: rossum-annotations-api
- baseURL: https://api.elis.rossum.ai/v1
  baseurl_source: declared
  description: The Authentication API from Rossum — 2 operation(s) for authentication.
  name: Rossum Authentication API
  slug: rossum-authentication-api
- baseURL: https://api.elis.rossum.ai/v1
  baseurl_source: declared
  description: The Queues API from Rossum — 2 operation(s) for queues.
  name: Rossum Queues API
  slug: rossum-queues-api
- baseURL: https://api.elis.rossum.ai/v1
  baseurl_source: declared
  description: The Schemas API from Rossum — 1 operation(s) for schemas.
  name: Rossum Schemas API
  slug: rossum-schemas-api
- baseURL: https://api.elis.rossum.ai/v1
  baseurl_source: declared
  description: The Uploads API from Rossum — 1 operation(s) for uploads.
  name: Rossum Uploads API
  slug: rossum-uploads-api
artifact_total: 21
collections:
- collection_type: open
  name: Rossum REST Annotations API
  slug: open-rossum-annotations-api
- collection_type: open
  name: Rossum REST Annotations Authentication API
  slug: open-rossum-authentication-api
- collection_type: open
  name: Rossum REST Annotations Queues API
  slug: open-rossum-queues-api
- collection_type: open
  name: Rossum REST Annotations Schemas API
  slug: open-rossum-schemas-api
- collection_type: open
  name: Rossum REST Annotations Uploads API
  slug: open-rossum-uploads-api
- collection_type: open
  name: Rossum REST API
  slug: open-rossum
common:
- group: agent
  href: https://artifacts.apis.io/rossum/agentic-access/rossum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rossum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rossum/security/rossum-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rossum-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rossum/security/rossum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rossum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rossum/authentication/rossum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rossum-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://rossum.ai/blog/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rossum
- group: company
  title: ''
  type: Website
  url: https://rossum.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://elis.rossum.ai/api/docs/
- group: other
  title: ''
  type: DeveloperHub
  url: https://developers.rossum.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://rossum.ai/pricing/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/rossumai
- group: commercial
  href: https://artifacts.apis.io/rossum/plans/rossum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rossum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rossum/rate-limits/rossum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rossum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rossum/finops/rossum-finops.yml
  title: ''
  type: FinOps
  url: finops/rossum-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://rossum.ai/integrations/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rossumai/claude-marketplace
created: '2026-05-08'
description: Rossum is an AI-powered document processing platform specialised in transactional documents — invoices, purchase orders, contracts — with cognitive data capture, validation workflows and integration extensions. The Rossum REST API exposes organizations, users, workspaces, queues, schemas, annotations, documents and hooks/extensions across two deployment domains (legacy elis.rossum.ai and the newer per-tenant rossum.app).
finops:
- has_sources: true
  method: generated
  name: Rossum Finops
  primary_unit: page
  service_category: Document AI / AP Automation
  slug: rossum-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rossum.png
layout: provider
modified: '2026-05-08'
name: Rossum
nav: Providers
network: true
overview: 'Rossum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Annotations API, Authentication API, Queues API, and 4 more. Tagged areas include Artificial Intelligence, Document AI, Intelligent Document Processing, Invoices, and OCR.


  The Rossum catalog on APIs.io includes 1 Spectral governance ruleset.


  Rossum''s developer surface includes authentication, engineering blog, documentation, pricing, GitHub presence, and 11 more developer resources.'
plans:
- name: Rossum Plans Pricing
  plan_count: 5
  slug: rossum-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Rossum Rate Limits
  slug: rossum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Rossum API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: rossum-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.03
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 52.1
    developer_ergonomics: 29.5
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rossum/rossum-2026-06-20T193224.png
security:
- kind: authentication
  name: Rossum Authentication
  slug: rossum-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rossum Domain Security
  slug: rossum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rossum Vulnerability Disclosure
  slug: rossum-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rossum
tags:
- Artificial Intelligence
- Document AI
- Intelligent Document Processing
- Invoices
- OCR
- Workflows
- AP Automation
website: https://rossum.ai/
---
