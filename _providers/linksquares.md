---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: LinkSquares Agentic Access
  operation_count: 18
  slug: linksquares-agentic-access
  summary_line: 18 operations · 6 acting
api_count: 1
apis:
- description: User and group lifecycle management is offered through SCIM 2.0 provisioning on the Enterprise tier rather than a public REST endpoint. There is no documented public REST user-management API, base pat
  name: LinkSquares User and Group Provisioning (SCIM)
  slug: linksquares-scim-provisioning-api
- baseURL: https://api.linksquares.com/api/analyze
  baseurl_source: declared
  description: Identity and status of the API user (confirmed).
  name: LinkSquares Account API
  slug: linksquares-account-api
- baseURL: https://api.linksquares.com/api/analyze
  baseurl_source: declared
  description: Analyze agreements and document import/upload (confirmed).
  name: LinkSquares Agreements API
  slug: linksquares-agreements-api
- baseURL: https://api.linksquares.com/api/analyze
  baseurl_source: declared
  description: Additional attachments on Analyze agreements (confirmed).
  name: LinkSquares Attachments API
  slug: linksquares-attachments-api
- baseURL: https://api.linksquares.com/api/analyze
  baseurl_source: declared
  description: Finalize templates, tasks, and agreement creation (MODELED paths).
  name: LinkSquares Finalize API
  slug: linksquares-finalize-api
- baseURL: https://api.linksquares.com/api/analyze
  baseurl_source: declared
  description: Terms, Smart Values, hierarchy, and agreement types (confirmed).
  name: LinkSquares Metadata and Smart Values API
  slug: linksquares-metadata-and-smart-values-api
artifact_total: 19
collections:
- collection_type: open
  name: LinkSquares Account API
  slug: open-linksquares-account-api
- collection_type: open
  name: LinkSquares Account Agreements API
  slug: open-linksquares-agreements-api
- collection_type: open
  name: LinkSquares Account Attachments API
  slug: open-linksquares-attachments-api
- collection_type: open
  name: LinkSquares Account Finalize API
  slug: open-linksquares-finalize-api
- collection_type: open
  name: LinkSquares Account Metadata and Smart Values API
  slug: open-linksquares-metadata-and-smart-values-api
- collection_type: open
  name: LinkSquares API
  slug: open-linksquares
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.linksquares.com/rss.xml
- group: other
  href: https://artifacts.apis.io/linksquares/capabilities/linksquares-capability-edges.yml
  title: LinkSquares Business Capability Map
  type: CapabilityMap
  url: capabilities/linksquares-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/linksquares/agentic-access/linksquares-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linksquares-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/linksquares/authentication/linksquares-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linksquares-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://linksquares.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.linksquares.com/hc/en-us/sections/26436087990551-LinkSquares-APIs-Overview
- group: start
  title: ''
  type: SignUp
  url: https://help.linksquares.com/hc/en-us/articles/10575849523735-Managing-API-Keys
- group: commercial
  href: https://artifacts.apis.io/linksquares/plans/linksquares-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linksquares-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/linksquares/rate-limits/linksquares-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linksquares-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linksquares/finops/linksquares-finops.yml
  title: ''
  type: FinOps
  url: finops/linksquares-finops.yml
- group: auth
  href: https://artifacts.apis.io/linksquares/security/linksquares-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linksquares-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/linksquares
- group: company
  title: ''
  type: Blog
  url: https://blog.linksquares.com
created: '2026-07-12'
description: LinkSquares is an AI-powered contract lifecycle management (CLM) platform that helps legal teams draft, review, execute, and analyze agreements. Its public REST API is split across two products - Analyze, which surfaces processed agreements plus the metadata, Smart Values, terms, types, tags, and parent/child hierarchy extracted from them, and lets you import DOCX/PDF documents for AI processing; and Finalize, which lets external systems retrieve templates, create draft/intake/request agreements, and retrieve and approve tasks so stakeholders can collaborate on contracts without leaving their own tools. A single API token is shared across Analyze and Finalize and is passed as an x-api-key header. API access is gated to LinkSquares customers, and keys are self-managed by Administrator users; user and group provisioning is offered through SCIM 2.0 on the Enterprise tier rather than a public REST endpoint.
finops:
- has_sources: true
  method: generated
  name: LinkSquares Finops
  primary_unit: ''
  service_category: Contract Lifecycle Management
  slug: linksquares-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linksquares.png
layout: provider
modified: '2026-10-06'
name: LinkSquares
nav: Providers
network: true
overview: 'LinkSquares publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Agreements API, Attachments API, and 3 more. Tagged areas include Contract Management, Contract Lifecycle Management, Contracts, Artificial Intelligence, and Legal.


  The LinkSquares catalog on APIs.io includes 1 Spectral governance ruleset.


  LinkSquares'' developer surface includes authentication, documentation, signup flow, engineering blog, and 9 more developer resources.'
plans:
- name: LinkSquares Plans Pricing
  plan_count: 1
  slug: linksquares-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: LinkSquares Rate Limits
  slug: linksquares-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: LinkSquares API Rules
  rule_count: 71
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 1
  slug: linksquares-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.72
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 55.1
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 30.7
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
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/linksquares/linksquares-2026-07-25T225259.png
security:
- kind: authentication
  name: LinkSquares Authentication
  slug: linksquares-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LinkSquares Domain Security
  slug: linksquares-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linksquares
tags:
- Contract Management
- Contract Lifecycle Management
- Contracts
- Artificial Intelligence
- Legal
- Agreements
- Document Management
- Contract Analytics
website: https://linksquares.com
---
