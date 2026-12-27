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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Packlink Agentic Access
  operation_count: 24
  slug: packlink-agentic-access
  summary_line: 24 operations · 7 acting
api_count: 6
apis:
- baseURL: https://api.packlink.com
  baseurl_source: declared
  description: Client account, warehouses, and API keys.
  name: Packlink Clients API
  slug: packlink-clients-api
- baseURL: https://api.packlink.com
  baseurl_source: declared
  description: Customs invoices and customs-union lookups.
  name: Packlink Customs API
  slug: packlink-customs-api
- baseURL: https://api.packlink.com
  baseurl_source: declared
  description: Register and manage platform integrations.
  name: Packlink Integrations API
  slug: packlink-integrations-api
- baseURL: https://api.packlink.com
  baseurl_source: declared
  description: Postal code, postal zone, and drop-off lookups.
  name: Packlink Locations API
  slug: packlink-locations-api
- baseURL: https://api.packlink.com
  baseurl_source: declared
  description: Compare and query available shipping services.
  name: Packlink Services API
  slug: packlink-services-api
- baseURL: https://api.packlink.com
  baseurl_source: declared
  description: Create shipments, print labels, and track parcels.
  name: Packlink Shipments API
  slug: packlink-shipments-api
artifact_total: 19
asyncapis:
- description: ''
  name: Packlink Webhooks
  slug: packlink-webhooks
collections:
- collection_type: open
  name: Packlink PRO Shipping Clients API
  slug: open-packlink-clients-api
- collection_type: open
  name: Packlink PRO Shipping Clients Customs API
  slug: open-packlink-customs-api
- collection_type: open
  name: Packlink PRO Shipping Clients Integrations API
  slug: open-packlink-integrations-api
- collection_type: open
  name: Packlink PRO Shipping Clients Locations API
  slug: open-packlink-locations-api
- collection_type: open
  name: Packlink PRO Shipping Clients Services API
  slug: open-packlink-services-api
- collection_type: open
  name: Packlink PRO Shipping Clients Shipments API
  slug: open-packlink-shipments-api
common:
- group: other
  href: https://artifacts.apis.io/packlink/capabilities/packlink-capability-edges.yml
  title: Packlink Business Capability Map
  type: CapabilityMap
  url: capabilities/packlink-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/packlink/overlays/packlink-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/packlink-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: http://www.packlink.com
- group: start
  title: ''
  type: Portal
  url: https://pro.packlink.com
- group: operate
  title: ''
  type: Support
  url: https://support.packlink.com/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://packlink.com/en-GB/blog/
- group: build
  title: ''
  type: Integrations
  url: https://packlink.com/en-GB/integrations/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/packlink-dev
- group: start
  title: ''
  type: SignUp
  url: https://auth.packlink.com/register/?platform=PRO
- group: commercial
  title: ''
  type: TermsOfService
  url: https://packlink.com/en-GB/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://packlink.com/en-GB/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/packlink/authentication/packlink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/packlink-authentication.yml
- group: agent
  href: https://artifacts.apis.io/packlink/agentic-access/packlink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/packlink-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/packlink/mcp/packlink-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/packlink-mcp.yml
- group: design
  href: https://artifacts.apis.io/packlink/conventions/packlink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/packlink-conventions.yml
- group: design
  href: https://artifacts.apis.io/packlink/lifecycle/packlink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/packlink-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/packlink/errors/packlink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/packlink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/packlink/data-model/packlink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/packlink-data-model.yml
- group: design
  href: https://artifacts.apis.io/packlink/conformance/packlink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/packlink-conformance.yml
- group: build
  href: https://artifacts.apis.io/packlink/packages/packlink-packages.yml
  title: ''
  type: Packages
  url: packages/packlink-packages.yml
- group: build
  href: https://artifacts.apis.io/packlink/packages/packlink-packages.yml
  title: ''
  type: SDKs
  url: packages/packlink-packages.yml
- group: design
  href: https://artifacts.apis.io/packlink/asyncapi/packlink-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/packlink-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/packlink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/packlink/llms/packlink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/packlink-llms.txt
- group: auth
  href: https://artifacts.apis.io/packlink/security/packlink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packlink-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/packlink/terms/packlink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/packlink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/packlink/privacy/packlink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/packlink-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/packlink/eligibility/packlink-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/packlink-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/packlink/data-license/packlink-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/packlink-data-license.yml
created: '2026-07-17'
description: Packlink is a multi-carrier shipping comparison and management platform for e-commerce, founded in Spain and backed by Accel. It lets individuals and businesses compare courier services (UPS, DPD, DHL, Evri, Royal Mail and more) and send parcels nationally and internationally at negotiated rates. Its Packlink PRO product adds a business shipping dashboard with marketplace and e-commerce integrations (Shopify, WooCommerce, Magento, PrestaShop, Amazon, eBay). The Packlink PRO Shipping API (api.packlink.com) exposes service comparison, shipment creation, label printing, parcel tracking, warehouse management, customs invoicing, and integration management, and Packlink maintains open-source e-commerce integration modules on GitHub.
image: http://www.packlink.com
layout: provider
modified: '2026-07-20'
name: Packlink
nav: Providers
network: true
overview: 'Packlink is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Clients API, Customs API, Integrations API, and 3 more. Tagged areas include Company, E-Commerce, Shipping, Logistics, and Parcel Delivery.


  The Packlink catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Packlink''s developer surface includes developer portal, support, engineering blog, signup flow, authentication, and 24 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Packlink API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: packlink-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.28
  coverage:
    artifact_dirs: 29
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 22.5
    developer_ergonomics: 36.6
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/packlink/packlink-2026-08-07T191246.png
security:
- kind: authentication
  name: Packlink Authentication
  slug: packlink-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Packlink Domain Security
  slug: packlink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Quote carrier services and create a shipment
  slug: packlink-quote-and-ship
  url: https://artifacts.apis.io/packlink/skills/packlink-quote-and-ship.md
- name: Track a shipment and sync status
  slug: packlink-track-shipment
  url: https://artifacts.apis.io/packlink/skills/packlink-track-shipment.md
slug: packlink
tags:
- Company
- E-Commerce
- Shipping
- Logistics
- Parcel Delivery
- Carrier
- Fulfillment
website: http://www.packlink.com
---
