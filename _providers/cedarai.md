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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
api_count: 8
apis:
- baseURL: https://api-lg-k-h1.arms.cedarai.com
  baseurl_source: contract
  description: The ChargeService API from Cedarai — 3 operation(s) for chargeservice.
  name: Cedarai ChargeService API
  slug: cedarai-chargeservice-api
- baseURL: https://api-lg.arms.cedarai.com
  baseurl_source: declared
  description: The Equipment History API from Cedarai — 1 operation(s) for equipment history.
  name: Cedarai Equipment History API
  slug: cedarai-equipment-history-api
- baseURL: https://api-lg.arms.cedarai.com
  baseurl_source: declared
  description: The Ims API from Cedarai — 16 operation(s) for ims.
  name: Cedarai Ims API
  slug: cedarai-ims-api
- baseURL: https://api-lg-k.arms.cedarai.com
  baseurl_source: contract
  description: The InvoicesService API from Cedarai — 3 operation(s) for invoicesservice.
  name: Cedarai InvoicesService API
  slug: cedarai-invoicesservice-api
- baseURL: https://api.linda.cedarai.com
  baseurl_source: contract
  description: The LindaService API from Cedarai — 9 operation(s) for lindaservice.
  name: Cedarai LindaService API
  slug: cedarai-lindaservice-api
- baseURL: https://api-lg-k-h1.arms.cedarai.com
  baseurl_source: contract
  description: The NetworkStructureService API from Cedarai — 1 operation(s) for networkstructureservice.
  name: Cedarai NetworkStructureService API
  slug: cedarai-networkstructureservice-api
- baseURL: https://api-lg-k.arms.cedarai.com
  baseurl_source: contract
  description: The QuotesService API from Cedarai — 3 operation(s) for quotesservice.
  name: Cedarai QuotesService API
  slug: cedarai-quotesservice-api
- baseURL: https://api-lg-k.arms.cedarai.com
  baseurl_source: contract
  description: The TruckLoadTenderService API from Cedarai — 5 operation(s) for truckloadtenderservice.
  name: Cedarai TruckLoadTenderService API
  slug: cedarai-truckloadtenderservice-api
- baseURL: https://api-lg-k-h1.arms.cedarai.com
  baseurl_source: contract
  description: The WorkOrderService API from Cedarai — 10 operation(s) for workorderservice.
  name: Cedarai WorkOrderService API
  slug: cedarai-workorderservice-api
artifact_total: 25
asyncapis:
- description: ''
  name: Cedarai Webhooks
  slug: cedarai-webhooks
collections:
- collection_type: open
  name: protobuf/arms/charge.proto ChargeService API
  slug: open-cedarai-chargeservice-api
- collection_type: open
  name: protobuf/arms/charge.proto ChargeService Equipment History API
  slug: open-cedarai-equipment-history-api
- collection_type: open
  name: protobuf/arms/charge.proto ChargeService Ims API
  slug: open-cedarai-ims-api
- collection_type: open
  name: protobuf/arms/charge.proto ChargeService InvoicesService API
  slug: open-cedarai-invoicesservice-api
- collection_type: open
  name: protobuf/arms/charge.proto ChargeService LindaService API
  slug: open-cedarai-lindaservice-api
- collection_type: open
  name: protobuf/arms/charge.proto ChargeService NetworkStructureService API
  slug: open-cedarai-networkstructureservice-api
- collection_type: open
  name: protobuf/arms/charge.proto ChargeService QuotesService API
  slug: open-cedarai-quotesservice-api
- collection_type: open
  name: protobuf/arms/charge.proto ChargeService TruckLoadTenderService API
  slug: open-cedarai-truckloadtenderservice-api
- collection_type: open
  name: protobuf/arms/charge.proto ChargeService WorkOrderService API
  slug: open-cedarai-workorderservice-api
common:
- group: agent
  href: https://artifacts.apis.io/cedarai/mcp/cedarai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/cedarai-hosted-mcp.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cedarai.com/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cedarai.com/feed/
- group: other
  href: https://artifacts.apis.io/cedarai/capabilities/cedarai-capability-edges.yml
  title: Cedarai Business Capability Map
  type: CapabilityMap
  url: capabilities/cedarai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cedarai/overlays/cedarai-external-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cedarai-external-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://cedarai.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cedarai.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cedarai.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cedarai.com/user-docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cedarai.com/user-docs/admin/getting-started
- group: start
  title: ''
  type: Login
  url: https://arms.cedarai.com/
- group: company
  title: ''
  type: Blog
  url: https://cedarai.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cedarai.com/privacy-policy/
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://www.cedarai.com/aup/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cedarai.com
- group: auth
  href: https://artifacts.apis.io/cedarai/authentication/cedarai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cedarai-authentication.yml
- group: design
  href: https://artifacts.apis.io/cedarai/conventions/cedarai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cedarai-conventions.yml
- group: design
  href: https://artifacts.apis.io/cedarai/errors/cedarai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cedarai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cedarai/asyncapi/cedarai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cedarai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cedarai/lifecycle/cedarai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cedarai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cedarai/conformance/cedarai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cedarai-conformance.yml
- group: design
  href: https://artifacts.apis.io/cedarai/data-model/cedarai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cedarai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cedarai/mcp/cedarai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cedarai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cedarai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cedarai/llms/cedarai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cedarai-llms.txt
- group: auth
  href: https://artifacts.apis.io/cedarai/security/cedarai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cedarai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cedarai/terms/cedarai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cedarai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cedarai/privacy/cedarai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cedarai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cedarai/eligibility/cedarai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cedarai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cedarai/data-license/cedarai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cedarai-data-license.yml
created: '2026-07-17'
description: Cedar AI builds ARMS (Automated Rail Management System), a cloud-native, AI-powered transportation management platform for railroads, industrial shippers, transload and intermodal terminals, and fleet/car owners. The ARMS External API exposes REST and gRPC services for railcar inventory and history, waybills and bills of lading, work orders and train movements, switching and class lists, charges, shipper invoices and quotes, truck load tenders, network structure, and threaded notes (Linda) with AI summaries — plus Ed25519-signed webhooks for real-time operational events, across US (cedarai.com) and EU (cedarai.se) regions. Backed by Felicis.
image: https://arms.cedarai.com/cedar-icon.svg
layout: provider
modified: '2026-10-06'
name: Cedarai
nav: Providers
network: true
overview: 'Cedarai publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including ChargeService API, Equipment History API, Ims API, and 6 more. Tagged areas include Company, Rail, Transportation, Logistics, and Freight.


  The Cedarai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cedarai''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, and 25 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Cedarai API Rules
  rule_count: 57
  severity_counts:
    error: 41
    hint: 0
    info: 7
    warn: 9
  slug: cedarai-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.52
  coverage:
    artifact_dirs: 32
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 58.5
    developer_ergonomics: 52.9
    discoverability: 80.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cedarai/cedarai-2026-07-25T204839.png
security:
- kind: authentication
  name: Cedarai Authentication
  slug: cedarai-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Cedarai Domain Security
  slug: cedarai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Track and move railcar inventory
  slug: cedarai-railcar-inventory
  url: https://artifacts.apis.io/cedarai/skills/cedarai-railcar-inventory.md
- name: Export charges and reconcile shipper invoices
  slug: cedarai-shipper-billing
  url: https://artifacts.apis.io/cedarai/skills/cedarai-shipper-billing.md
- name: Run a train work order
  slug: cedarai-train-work-order
  url: https://artifacts.apis.io/cedarai/skills/cedarai-train-work-order.md
slug: cedarai
tags:
- Company
- Rail
- Transportation
- Logistics
- Freight
- Supply Chain
- Railcar Management
- Transportation Management System
- Fleet Management
- Artificial Intelligence
website: https://cedarai.com
---
