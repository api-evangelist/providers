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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Contractbook Agentic Access
  operation_count: 18
  slug: contractbook-agentic-access
  summary_line: 18 operations · 11 acting
api_count: 1
apis:
- description: Contractbook's document life-cycle notification (webhook) mechanism. When a document is created, updated, or signed, Contractbook sends an HTTP request to a client-configured callback URL, letting int
  name: Contractbook Document Webhooks
  slug: contractbook-document-webhooks
- baseURL: https://api.contractbook.com/v3
  baseurl_source: declared
  description: The Attachments API from Contractbook — 1 operation(s) for attachments.
  name: Contractbook Attachments API
  slug: contractbook-attachments-api
- baseURL: https://api.contractbook.com/v3
  baseurl_source: declared
  description: The Automations API from Contractbook — 2 operation(s) for automations.
  name: Contractbook Automations API
  slug: contractbook-automations-api
- baseURL: https://api.contractbook.com/v3
  baseurl_source: declared
  description: The Document sharing API from Contractbook — 1 operation(s) for document sharing.
  name: Contractbook Document sharing API
  slug: contractbook-document-sharing-api
- baseURL: https://api.contractbook.com/v3
  baseurl_source: declared
  description: The Documents API from Contractbook — 5 operation(s) for documents.
  name: Contractbook Documents API
  slug: contractbook-documents-api
- baseURL: https://api.contractbook.com/v3
  baseurl_source: declared
  description: The Spaces API from Contractbook — 2 operation(s) for spaces.
  name: Contractbook Spaces API
  slug: contractbook-spaces-api
- baseURL: https://api.contractbook.com/v3
  baseurl_source: declared
  description: The Templates API from Contractbook — 2 operation(s) for templates.
  name: Contractbook Templates API
  slug: contractbook-templates-api
artifact_total: 21
collections:
- collection_type: open
  name: Contractbook Attachments API
  slug: open-contractbook-attachments-api
- collection_type: open
  name: Contractbook Attachments Automations API
  slug: open-contractbook-automations-api
- collection_type: open
  name: Contractbook Attachments Document sharing API
  slug: open-contractbook-document-sharing-api
- collection_type: open
  name: Contractbook Attachments Documents API
  slug: open-contractbook-documents-api
- collection_type: open
  name: Contractbook Attachments Spaces API
  slug: open-contractbook-spaces-api
- collection_type: open
  name: Contractbook Attachments Templates API
  slug: open-contractbook-templates-api
- collection_type: open
  name: Contractbook API v3
  slug: open-contractbook
common:
- group: auth
  href: https://artifacts.apis.io/contractbook/security/contractbook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contractbook-domain-security.yml
- group: other
  href: https://artifacts.apis.io/contractbook/capabilities/contractbook-capability-edges.yml
  title: Contractbook Business Capability Map
  type: CapabilityMap
  url: capabilities/contractbook-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/contractbook/agentic-access/contractbook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contractbook-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/contractbook/authentication/contractbook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contractbook-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/contractbook
- group: company
  title: ''
  type: Website
  url: https://contractbook.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.contractbook.com/v3/docs
- group: operate
  title: ''
  type: SupportCenter
  url: https://support.contractbook.com
- group: commercial
  href: https://artifacts.apis.io/contractbook/plans/contractbook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contractbook-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/contractbook/rate-limits/contractbook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contractbook-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/contractbook/finops/contractbook-finops.yml
  title: ''
  type: FinOps
  url: finops/contractbook-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://contractbook.com/blog
created: '2026-07-11'
description: Contractbook is a contract lifecycle management (CLM) platform that turns static contracts into structured, automatable data. Its Public API v3 (base https://api.contractbook.com/v3, Bearer API-key auth) lets teams generate pre-filled contract drafts from any data source, send documents for electronic signature, manage templates, organize documents into spaces, run automations, upload attachments, and receive webhook notifications on document life-cycle events. Contractbook covers the full contract lifecycle - drafting, negotiation, signing, storage, and post-signature management - for legal, sales, HR, and procurement teams.
finops:
- has_sources: true
  method: generated
  name: Contractbook Finops
  primary_unit: ''
  service_category: Contract Lifecycle Management
  slug: contractbook-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/contractbook.png
layout: provider
modified: '2026-07-11'
name: Contractbook
nav: Providers
network: true
overview: 'Contractbook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Attachments API, Automations API, Document sharing API, and 4 more. Tagged areas include Contract Management, Contract Lifecycle Management, Legal, E-Signature, and Contracts.


  The Contractbook catalog on APIs.io includes 1 Spectral governance ruleset.


  Contractbook''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Contractbook Plans Pricing
  plan_count: 4
  slug: contractbook-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: Contractbook Rate Limits
  slug: contractbook-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Contractbook API Rules
  rule_count: 67
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 7
  slug: contractbook-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.84
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 60.4
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 31.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/contractbook/contractbook-2026-07-25T210337.png
security:
- kind: authentication
  name: Contractbook Authentication
  slug: contractbook-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Contractbook Domain Security
  slug: contractbook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: contractbook
tags:
- Contract Management
- Contract Lifecycle Management
- Legal
- E-Signature
- Contracts
- Document Automation
- Legal Tech
website: https://contractbook.com
---
