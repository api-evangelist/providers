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
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API (AWS AppSync) for querying and mutating Xemelgo assets, inventory, containers, locations, packages, transfer orders, work orders and webhook subscriptions. Every request carries an IdToken
  name: Xemelgo GraphQL API
  slug: xemelgo-graphql-api
- description: 'REST API that manages the fixed RFID readers connected to Xemelgo: whether a reader is online, whether it is reading tags, and how it reads them (device control, data mode, device settings, GPIO). Req'
  name: Xemelgo Edge Service API
  slug: xemelgo-edge-service-api
- description: Documented M Query connectors that pull Xemelgo assets, containers, inventory, locations, transfer orders and work orders into Power BI using its built-in Web connector.
  name: Xemelgo Power BI Connector
  slug: xemelgo-power-bi-connector
- baseURL: https://api.xemelgo.com/graphql
  baseurl_source: declared
  description: The Asset API from Xemelgo, for asset.
  name: Xemelgo Asset API
  slug: xemelgo-asset-api
- baseURL: https://api.xemelgo.com/graphql
  baseurl_source: declared
  description: The Inventory API from Xemelgo, for inventory.
  name: Xemelgo Inventory API
  slug: xemelgo-inventory-api
- baseURL: https://api.xemelgo.com/graphql
  baseurl_source: declared
  description: The Package API from Xemelgo, for package.
  name: Xemelgo Package API
  slug: xemelgo-package-api
- baseURL: https://api.xemelgo.com/graphql
  baseurl_source: declared
  description: The workorder API from Xemelgo, for workorder.
  name: Xemelgo Workorder API
  slug: xemelgo-workorder-api
artifact_total: 14
asyncapis:
- description: ''
  name: Xemelgo Webhooks
  slug: xemelgo-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/xemelgo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xemelgo/asyncapi/xemelgo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xemelgo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/xemelgo/conventions/xemelgo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xemelgo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/xemelgo/authentication/xemelgo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xemelgo-authentication.yml
- group: operate
  href: https://artifacts.apis.io/xemelgo/lifecycle/xemelgo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/xemelgo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/xemelgo/lifecycle/xemelgo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xemelgo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/xemelgo/errors/xemelgo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/xemelgo-error-codes.yml
- group: design
  href: https://artifacts.apis.io/xemelgo/conformance/xemelgo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xemelgo-conformance.yml
- group: other
  href: https://artifacts.apis.io/xemelgo/overlays/xemelgo-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xemelgo-webhooks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/xemelgo/hosts/xemelgo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xemelgo-hosts.yml
- group: build
  href: https://artifacts.apis.io/xemelgo/integrations/xemelgo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/xemelgo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/xemelgo/vendors/xemelgo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xemelgo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xemelgo/security/xemelgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xemelgo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xemelgo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xemelgo.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.xemelgo.com/api/graphql/Assets
- group: auth
  title: ''
  type: Authentication
  url: https://docs.xemelgo.com/api/Authentication
- group: design
  title: ''
  type: Webhooks
  url: https://docs.xemelgo.com/api/Webhooks
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.xemelgo.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.xemelgo.com/
- group: operate
  title: ''
  type: Contact
  url: https://xemelgo.com/contact
- group: company
  title: ''
  type: About
  url: https://xemelgo.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xemelgo.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xemelgo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xemelgo
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/xemelgoinc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@xemelgo
created: '2026-12-25'
description: Xemelgo, Inc. (Bellevue, Washington) makes cloud-based RFID software for operations, giving manufacturing, supply chain, healthcare/life sciences and retail teams real-time visibility into work-in-process, inventory, assets, shipments and package delivery. The platform offers open APIs (a GraphQL API with REST authentication), webhooks and event-based messaging, ERP/MRP/WMS connectors, a Power BI connector and an Edge Service API, and partners with AWS, Impinj and Zebra.
image: https://xemelgo.com/hubfs/Home%20(2).jpg
layout: provider
modified: '2026-12-25'
name: Xemelgo
nav: Providers
network: true
overview: 'Xemelgo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Asset API, Inventory API, Package API, and 4 more. Tagged areas include Company, RFID, Supply Chain, Manufacturing, and Inventory.


  The Xemelgo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Xemelgo''s developer surface includes authentication, documentation, API reference, engineering blog, YouTube channel, and 22 more developer resources.'
plans:
- name: Xemelgo Plans Pricing
  plan_count: 0
  slug: xemelgo-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Xemelgo Rate Limits
  slug: xemelgo-rate-limits
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 30.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 4.5
    contract_quality: 51.2
    developer_ergonomics: 36.6
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Xemelgo Authentication
  slug: xemelgo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Xemelgo Domain Security
  slug: xemelgo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: xemelgo-reconcile-inventory-events
  slug: xemelgo-reconcile-inventory-events
  url: https://artifacts.apis.io/xemelgo/skills/xemelgo-reconcile-inventory-events.md
- name: xemelgo-track-asset-movements
  slug: xemelgo-track-asset-movements
  url: https://artifacts.apis.io/xemelgo/skills/xemelgo-track-asset-movements.md
slug: xemelgo
tags:
- Company
- RFID
- Supply Chain
- Manufacturing
- Inventory
- Asset Tracking
- IoT
- GraphQL
- Webhook
website: https://xemelgo.com/
---
