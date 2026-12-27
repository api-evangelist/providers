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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Estes Express Lines Agentic Access
  operation_count: 25
  slug: estes-express-lines-agentic-access
  summary_line: 25 operations · 12 acting
api_count: 1
apis:
- baseURL: https://cloudapi.estes-express.com
  baseurl_source: declared
  description: The API Key API from Estes Express Lines — 1 operation(s) for api key.
  name: Estes Express Lines API Key API
  slug: estes-express-lines-api-key-api
- baseURL: https://cloudapi.estes-express.com
  baseurl_source: declared
  description: The Authentication API from Estes Express Lines — 1 operation(s) for authentication.
  name: Estes Express Lines Authentication API
  slug: estes-express-lines-authentication-api
- baseURL: https://cloudapi.estes-express.com
  baseurl_source: declared
  description: The BOL API from Estes Express Lines — 1 operation(s) for bol.
  name: Estes Express Lines BOL API
  slug: estes-express-lines-bol-api
- baseURL: https://cloudapi.estes-express.com
  baseurl_source: declared
  description: The Images API from Estes Express Lines — 1 operation(s) for images.
  name: Estes Express Lines Images API
  slug: estes-express-lines-images-api
- baseURL: https://cloudapi.estes-express.com
  baseurl_source: declared
  description: The Invoice API from Estes Express Lines — 1 operation(s) for invoice.
  name: Estes Express Lines Invoice API
  slug: estes-express-lines-invoice-api
- baseURL: https://cloudapi.estes-express.com
  baseurl_source: declared
  description: The Pickup API from Estes Express Lines — 2 operation(s) for pickup.
  name: Estes Express Lines Pickup API
  slug: estes-express-lines-pickup-api
- baseURL: https://cloudapi.estes-express.com
  baseurl_source: declared
  description: The Pickup Subscription API from Estes Express Lines — 3 operation(s) for pickup subscription.
  name: Estes Express Lines Pickup Subscription API
  slug: estes-express-lines-pickup-subscription-api
- baseURL: https://cloudapi.estes-express.com
  baseurl_source: declared
  description: The Rate Quote API from Estes Express Lines — 1 operation(s) for rate quote.
  name: Estes Express Lines Rate Quote API
  slug: estes-express-lines-rate-quote-api
- baseURL: https://cloudapi.estes-express.com
  baseurl_source: declared
  description: The RouteGuides API from Estes Express Lines — 1 operation(s) for routeguides.
  name: Estes Express Lines Route Guides API
  slug: estes-express-lines-routeguides-api
- baseURL: https://cloudapi.estes-express.com
  baseurl_source: declared
  description: The Shipment Subscription API from Estes Express Lines — 3 operation(s) for shipment subscription.
  name: Estes Express Lines Shipment Subscription API
  slug: estes-express-lines-shipment-subscription-api
- baseURL: https://cloudapi.estes-express.com
  baseurl_source: declared
  description: The Shipment Tracking API from Estes Express Lines — 1 operation(s) for shipment tracking.
  name: Estes Express Lines Shipment Tracking API
  slug: estes-express-lines-shipment-tracking-api
- baseURL: https://cloudapi.estes-express.com
  baseurl_source: declared
  description: The Shipments API from Estes Express Lines — 1 operation(s) for shipments.
  name: Estes Express Lines Shipments API
  slug: estes-express-lines-shipments-api
artifact_total: 20
asyncapis:
- description: ''
  name: Estes Express Lines Webhooks
  slug: estes-express-lines-webhooks
common:
- group: other
  href: https://artifacts.apis.io/estes-express-lines/capabilities/estes-express-lines-capability-edges.yml
  title: Estes Express Lines Business Capability Map
  type: CapabilityMap
  url: capabilities/estes-express-lines-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/estes-express-lines/agentic-access/estes-express-lines-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/estes-express-lines-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/estes-express-lines/rules/estes-express-lines-rules.yml
  title: ''
  type: Spectral
  url: rules/estes-express-lines-rules.yml
- group: design
  href: https://artifacts.apis.io/estes-express-lines/vocabulary/estes-express-lines-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/estes-express-lines-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/estes-express-lines/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/estes-express-lines/asyncapi/estes-express-lines-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/estes-express-lines-webhooks.yml
- group: design
  href: https://artifacts.apis.io/estes-express-lines/errors/estes-express-lines-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/estes-express-lines-problem-types.yml
- group: design
  href: https://artifacts.apis.io/estes-express-lines/conformance/estes-express-lines-conformance.yml
  title: ''
  type: Conformance
  url: conformance/estes-express-lines-conformance.yml
- group: other
  href: https://artifacts.apis.io/estes-express-lines/hosts/estes-express-lines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/estes-express-lines-hosts.yml
- group: other
  href: https://artifacts.apis.io/estes-express-lines/vendors/estes-express-lines-vendors.yml
  title: ''
  type: Vendors
  url: vendors/estes-express-lines-vendors.yml
- group: auth
  href: https://artifacts.apis.io/estes-express-lines/security/estes-express-lines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estes-express-lines-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/estes-express-lines/authentication/estes-express-lines-authentication.yml
  title: ''
  type: Authentication
  url: authentication/estes-express-lines-authentication.yml
created: '2026-11-29'
description: Estes Express Lines is a leading less‑than‑truckload (LTL) freight carrier in the United States, offering a comprehensive suite of shipping services including regional, national, and international freight, specialized handling, and logistics solutions. The company emphasizes reliable, on‑time delivery, advanced tracking, and customer support, serving businesses of all sizes across a wide network of service centers and terminals.
layout: provider
modified: '2026-11-29'
name: Estes Express Lines
nav: Providers
network: true
overview: 'Estes Express Lines publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API Key API, Authentication API, BOL API, and 9 more. Tagged areas include Company, Freight, Logistics, Shipping, and LTL.


  The Estes Express Lines catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Estes Express Lines'' developer surface includes authentication and 11 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Estes Express Lines API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 6
  slug: estes-express-lines-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.96
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 58.3
    developer_ergonomics: 13.4
    discoverability: 62.5
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Estes Express Lines Authentication
  slug: estes-express-lines-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Estes Express Lines Domain Security
  slug: estes-express-lines-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 3
skills:
- name: estes-express-lines-manage-api-key
  slug: estes-express-lines-manage-api-key
  url: https://artifacts.apis.io/estes-express-lines/skills/estes-express-lines-manage-api-key.md
- name: estes-express-lines-manage-shipment-subscription
  slug: estes-express-lines-manage-shipment-subscription
  url: https://artifacts.apis.io/estes-express-lines/skills/estes-express-lines-manage-shipment-subscription.md
- name: estes-express-lines-pickup-request-flow
  slug: estes-express-lines-pickup-request-flow
  url: https://artifacts.apis.io/estes-express-lines/skills/estes-express-lines-pickup-request-flow.md
slug: estes-express-lines
tags:
- Company
- Freight
- Logistics
- Shipping
- LTL
---
