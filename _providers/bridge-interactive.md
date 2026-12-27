---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Bridge Interactive Agentic Access
  operation_count: 26
  slug: bridge-interactive-agentic-access
  summary_line: 26 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.bridgedataoutput.com/api/v2
  baseurl_source: declared
  description: The Agents API from Bridge Interactive — 2 operation(s) for agents.
  name: Bridge Interactive Agents API
  slug: bridge-interactive-agents-api
- baseURL: https://api.bridgedataoutput.com/api/v2
  baseurl_source: declared
  description: The Listings API from Bridge Interactive — 2 operation(s) for listings.
  name: Bridge Interactive Listings API
  slug: bridge-interactive-listings-api
- baseURL: https://api.bridgedataoutput.com/api/v2
  baseurl_source: declared
  description: The Offices API from Bridge Interactive — 2 operation(s) for offices.
  name: Bridge Interactive Offices API
  slug: bridge-interactive-offices-api
- baseURL: https://api.bridgedataoutput.com/api/v2
  baseurl_source: declared
  description: The Open Houses API from Bridge Interactive — 1 operation(s) for open houses.
  name: Bridge Interactive Open Houses API
  slug: bridge-interactive-open-houses-api
- baseURL: https://api.bridgedataoutput.com/api/v2
  baseurl_source: declared
  description: The RESO Web API API from Bridge Interactive — 7 operation(s) for reso web api.
  name: Bridge Interactive RESO Web API
  slug: bridge-interactive-reso-web-api-api
- baseURL: https://api.bridgedataoutput.com/api/v2
  baseurl_source: contract
  description: The Webhooks API from Bridge — 3 operation(s) for webhooks.
  name: Bridge Interactive Webhooks API
  slug: bridge-interactive-webhooks-api
- baseURL: https://api.bridgedataoutput.com/api/v2/OData
  baseurl_source: declared
  description: RESO Property resource (listings)
  name: Bridge Interactive Property API
  slug: bridge-interactive-property-api
- baseURL: https://api.bridgedataoutput.com/api/v2/OData
  baseurl_source: declared
  description: RESO Member resource (agents)
  name: Bridge Interactive Member API
  slug: bridge-interactive-member-api
- baseURL: https://api.bridgedataoutput.com/api/v2/OData
  baseurl_source: declared
  description: RESO Office resource (brokerages)
  name: Bridge Interactive Office API
  slug: bridge-interactive-office-api
- description: Zillow Group Data feeds delivered through Bridge — parcels, assessments, transactions, and Zillow Group Econ Data (ZHVI, ZORI, market metrics) — accessible via the same OData/RESO Web API surface as M
  name: Zillow Group Data (ZG Data) API
  slug: bridge-interactive-zillow-group-data-api
artifact_total: 30
collections:
- collection_type: open
  name: Bridge API (Bridge Data Output) Agents API
  slug: open-bridge-interactive-agents-api
- collection_type: open
  name: Bridge API (Bridge Data Output) Agents Listings API
  slug: open-bridge-interactive-listings-api
- collection_type: open
  name: Bridge API (Bridge Data Output) Agents Offices API
  slug: open-bridge-interactive-offices-api
- collection_type: open
  name: Bridge API (Bridge Data Output) Agents Open Houses API
  slug: open-bridge-interactive-open-houses-api
- collection_type: open
  name: Bridge API (Bridge Data Output) Agents RESO Web API API
  slug: open-bridge-interactive-reso-web-api-api
- collection_type: open
  name: Bridge API (Bridge Data Output)
  slug: open-bridge-interactive
common:
- group: design
  href: https://artifacts.apis.io/bridge-interactive/conventions/bridge-interactive-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bridge-interactive-conventions.yml
- group: agent
  href: https://artifacts.apis.io/bridge-interactive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/bridge-interactive/hosts/bridge-interactive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bridge-interactive-hosts.yml
- group: other
  href: https://artifacts.apis.io/bridge-interactive/vendors/bridge-interactive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bridge-interactive-vendors.yml
- group: design
  href: https://artifacts.apis.io/bridge-interactive/rules/bridge-interactive-rules.yml
  title: ''
  type: Spectral
  url: rules/bridge-interactive-rules.yml
- group: design
  href: https://artifacts.apis.io/bridge-interactive/vocabulary/bridge-interactive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bridge-interactive-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bridge-interactive/data-model/bridge-interactive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bridge-interactive-data-model.yml
- group: design
  href: https://artifacts.apis.io/bridge-interactive/errors/bridge-interactive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bridge-interactive-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bridge-interactive/conformance/bridge-interactive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bridge-interactive-conformance.yml
- group: build
  href: https://artifacts.apis.io/bridge-interactive/integrations/bridge-interactive-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bridge-interactive-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bridge-interactive/capabilities/bridge-interactive-capability-edges.yml
  title: Bridge Interactive Business Capability Map
  type: CapabilityMap
  url: capabilities/bridge-interactive-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bridge-interactive/agentic-access/bridge-interactive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bridge-interactive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bridge-interactive/security/bridge-interactive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bridge-interactive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bridge-interactive/authentication/bridge-interactive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bridge-interactive-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bridge-interactive
- group: company
  title: ''
  type: Website
  url: https://www.bridgeinteractive.com
- group: docs
  title: ''
  type: Documentation
  url: https://bridgedataoutput.com/docs/platform/
- group: commercial
  href: https://artifacts.apis.io/bridge-interactive/plans/bridge-interactive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bridge-interactive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bridge-interactive/rate-limits/bridge-interactive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bridge-interactive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bridge-interactive/finops/bridge-interactive-finops.yml
  title: ''
  type: FinOps
  url: finops/bridge-interactive-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.bridgeinteractive.com/developers/bridge-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bridgeinteractive.com/developers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bridgeinteractive.com/privacy-policy/
created: '2026-06-21'
description: Bridge Interactive, owned and operated by Zillow Group, is a technology company founded in 2006 that provides end‑to‑end real‑estate data software. It normalizes MLS listing data to RESO standards and offers both a proprietary RESTful Bridge Web API and a RESO‑compliant OData API for properties, members, offices, open houses, and media. The platform enables brokers and MLSs to access, manage, and distribute real‑estate data securely via bearer token authentication, supporting innovation and faster workflows for real‑estate professionals.
finops:
- has_sources: true
  method: generated
  name: Bridge Interactive Finops
  primary_unit: ''
  service_category: Analytics and Data
  slug: bridge-interactive-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bridge-interactive.png
json_schemas:
- name: Bundle
  property_count: 4
  slug: bridge-interactive-bundle
- name: ODataCollection
  property_count: 3
  slug: bridge-interactive-odata-collection
- name: SingleResource
  property_count: 3
  slug: bridge-interactive-single-resource
- name: Bridge RESO Member
  property_count: 23
  slug: bridge-member
- name: Bridge RESO Property
  property_count: 51
  slug: bridge-property
jsonld:
- class_count: 31
  name: Bridge Interactive Context
  property_count: 1
  slug: bridge-interactive-context
layout: provider
modified: '2026-09-16'
name: Bridge Interactive
nav: Providers
network: true
overview: 'Bridge Interactive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agents API, Listings API, Offices API, and 7 more. Tagged areas include Real Estate, MLS, RESO, Listings, and Property Data.


  The Bridge Interactive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bridge Interactive''s developer surface includes authentication, documentation, API reference, getting-started guide, and 19 more developer resources.'
plans:
- name: Bridge Interactive Plans Pricing
  plan_count: 3
  slug: bridge-interactive-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: Bridge Interactive Rate Limits
  slug: bridge-interactive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Bridge Interactive API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 3
  slug: bridge-interactive-rules
score:
  band: thin
  composite: 33.7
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
    base: 34.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.73
  coverage:
    artifact_dirs: 30
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 25.0
    discoverability: 66.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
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
screenshot: https://apis.io/screenshots/bridge-interactive/bridge-interactive-2026-07-25T203811.png
security:
- kind: authentication
  name: Bridge Interactive Authentication
  slug: bridge-interactive-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bridge Interactive Domain Security
  slug: bridge-interactive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: bridge-interactive-webhook-setup
  slug: bridge-interactive-webhook-setup
  url: https://artifacts.apis.io/bridge-interactive/skills/bridge-interactive-webhook-setup.md
slug: bridge-interactive
tags:
- Real Estate
- MLS
- RESO
- Listings
- Property Data
website: https://www.bridgeinteractive.com
---
