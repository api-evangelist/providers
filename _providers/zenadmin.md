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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://console.zenadmin.ai/api/external
  baseurl_source: declared
  description: The Catalog API from ZenAdmin — 3 operation(s) for catalog.
  name: ZenAdmin Catalog API
  slug: zenadmin-catalog-api
- baseURL: https://console.zenadmin.ai/api/external
  baseurl_source: declared
  description: The Context API from ZenAdmin — 1 operation(s) for context.
  name: ZenAdmin Context API
  slug: zenadmin-context-api
- baseURL: https://console.zenadmin.ai/api/external
  baseurl_source: declared
  description: The Devices API from ZenAdmin — 2 operation(s) for devices.
  name: ZenAdmin Devices API
  slug: zenadmin-devices-api
- baseURL: https://console.zenadmin.ai/api/external
  baseurl_source: declared
  description: The Employees API from ZenAdmin — 2 operation(s) for employees.
  name: ZenAdmin Employees API
  slug: zenadmin-employees-api
- baseURL: https://console.zenadmin.ai/api/external
  baseurl_source: declared
  description: The Orders API from ZenAdmin — 3 operation(s) for orders.
  name: ZenAdmin Orders API
  slug: zenadmin-orders-api
- baseURL: https://console.zenadmin.ai/api/external
  baseurl_source: declared
  description: The Webhooks API from ZenAdmin — 4 operation(s) for webhooks.
  name: ZenAdmin Webhooks API
  slug: zenadmin-webhooks-api
artifact_total: 20
asyncapis:
- description: ''
  name: Zenadmin Webhooks
  slug: zenadmin-webhooks
collections:
- collection_type: open
  name: ZenAdmin External Catalog API
  slug: open-zenadmin-catalog-api
- collection_type: open
  name: ZenAdmin External Catalog Context API
  slug: open-zenadmin-context-api
- collection_type: open
  name: ZenAdmin External Catalog Devices API
  slug: open-zenadmin-devices-api
- collection_type: open
  name: ZenAdmin External Catalog Employees API
  slug: open-zenadmin-employees-api
- collection_type: open
  name: ZenAdmin External Catalog Orders API
  slug: open-zenadmin-orders-api
- collection_type: open
  name: ZenAdmin External Catalog Webhooks API
  slug: open-zenadmin-webhooks-api
common:
- group: agent
  href: https://artifacts.apis.io/zenadmin/skills/zenadmin-inventory-devices-employees.md
  title: ''
  type: AgentSkill
  url: skills/zenadmin-inventory-devices-employees.md
- group: agent
  href: https://artifacts.apis.io/zenadmin/mcp/zenadmin-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zenadmin-mcp.yml
- group: other
  href: https://artifacts.apis.io/zenadmin/overlays/zenadmin-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zenadmin-external-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://zenadmin.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zenadmin.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zenadmin.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zenadmin.ai
- group: start
  title: ''
  type: Login
  url: https://console.zenadmin.ai
- group: company
  title: ''
  type: Blog
  url: https://www.zenadmin.ai/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zenadmin.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zenadmin.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/zenadmin/llms/zenadmin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenadmin-llms.txt
- group: auth
  href: https://artifacts.apis.io/zenadmin/security/zenadmin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenadmin-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zenadmin/well-known/zenadmin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zenadmin-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/zenadmin/terms/zenadmin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zenadmin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zenadmin/privacy/zenadmin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zenadmin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zenadmin/eligibility/zenadmin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zenadmin-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zenadmin/data-license/zenadmin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zenadmin-data-license.yml
created: '2026-07-17'
description: 'ZenAdmin is an all-in-one IT management platform for global teams, covering the full device and employee lifecycle: IT procurement, device lifecycle management, asset and inventory tracking, mobile device management (MDM), identity and access management, SaaS/app management, IT helpdesk, and 24/7 IT support across 150+ countries. ZenAdmin publishes an External API v1 (documented at docs.zenadmin.ai) for programmatic access to devices, hardware orders, a hardware catalog, employees, and outbound webhooks. Authentication is a per-key API key sent via the x-api-key header. This profile was originally surfaced as a 500 Global portfolio company and has been enriched from the live developer documentation.'
image: https://www.zenadmin.ai/favicon.ico
layout: provider
modified: '2026-07-21'
name: ZenAdmin
nav: Providers
network: true
overview: 'ZenAdmin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Catalog API, Context API, Devices API, and 3 more. Tagged areas include Company, IT Management, Device Management, Mobile Device Management, and IT Asset Management.


  The ZenAdmin catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ZenAdmin''s developer surface includes documentation, API reference, engineering blog, and 15 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: ZenAdmin API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: zenadmin-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.41
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 25.9
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 33.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zenadmin/zenadmin-2026-09-02T171553.png
security:
- kind: authentication
  name: ZenAdmin Authentication
  slug: zenadmin-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ZenAdmin Domain Security
  slug: zenadmin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: inventory-devices-employees
  slug: zenadmin-inventory-devices-employees
  url: https://artifacts.apis.io/zenadmin/skills/zenadmin-inventory-devices-employees.md
- name: manage-webhooks
  slug: zenadmin-manage-webhooks
  url: https://artifacts.apis.io/zenadmin/skills/zenadmin-manage-webhooks.md
- name: order-hardware
  slug: zenadmin-order-hardware
  url: https://artifacts.apis.io/zenadmin/skills/zenadmin-order-hardware.md
- name: track-and-cancel-order
  slug: zenadmin-track-and-cancel-order
  url: https://artifacts.apis.io/zenadmin/skills/zenadmin-track-and-cancel-order.md
slug: zenadmin
tags:
- Company
- IT Management
- Device Management
- Mobile Device Management
- IT Asset Management
- SaaS Management
- IT Procurement
- Employee Lifecycle
- Webhook
website: https://zenadmin.ai
---
