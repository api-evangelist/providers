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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: TECO Energy Agentic Access
  operation_count: 11
  slug: teco-energy-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 2
apis:
- description: Tampa Electric provides a developer portal powered by Azure API Management at developer.tecoenergy.com. The portal enables developers to discover APIs, review documentation, try APIs interactively, an
  name: Tampa Electric API Management
  slug: developer-api
- baseURL: https://developer.tecoenergy.com
  baseurl_source: declared
  description: The Accounts API from TECO Energy — 1 operation(s) for accounts.
  name: TECO Energy Accounts API
  slug: teco-energy-accounts-api
- baseURL: https://developer.tecoenergy.com
  baseurl_source: declared
  description: The Billing API from TECO Energy — 3 operation(s) for billing.
  name: TECO Energy Billing API
  slug: teco-energy-billing-api
- baseURL: https://developer.tecoenergy.com
  baseurl_source: declared
  description: The Energy Usage API from TECO Energy — 1 operation(s) for energy usage.
  name: TECO Energy Usage API
  slug: teco-energy-energy-usage-api
- baseURL: https://developer.tecoenergy.com
  baseurl_source: declared
  description: The Outages API from TECO Energy — 4 operation(s) for outages.
  name: TECO Energy Outages API
  slug: teco-energy-outages-api
- baseURL: https://developer.tecoenergy.com
  baseurl_source: declared
  description: The Service Requests API from TECO Energy — 1 operation(s) for service requests.
  name: TECO Energy Service Requests API
  slug: teco-energy-service-requests-api
artifact_total: 27
collections:
- collection_type: open
  name: Tampa Electric Account API
  slug: open-teco-energy-account
- collection_type: open
  name: Tampa Electric Account Accounts API
  slug: open-teco-energy-accounts-api
- collection_type: open
  name: Tampa Electric Account Accounts Billing API
  slug: open-teco-energy-billing-api
- collection_type: open
  name: Tampa Electric Account Accounts Energy Usage API
  slug: open-teco-energy-energy-usage-api
- collection_type: open
  name: Tampa Electric Outage API
  slug: open-teco-energy-outage
- collection_type: open
  name: Tampa Electric Account Accounts Outages API
  slug: open-teco-energy-outages-api
- collection_type: open
  name: Tampa Electric Account Accounts Service Requests API
  slug: open-teco-energy-service-requests-api
common:
- group: commercial
  href: https://artifacts.apis.io/teco-energy/plans/teco-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teco-energy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/teco-energy/rate-limits/teco-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teco-energy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/teco-energy/finops/teco-energy-finops.yml
  title: ''
  type: FinOps
  url: finops/teco-energy-finops.yml
- group: other
  href: https://artifacts.apis.io/teco-energy/capabilities/teco-energy-capability-edges.yml
  title: TECO Energy Business Capability Map
  type: CapabilityMap
  url: capabilities/teco-energy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/teco-energy/agentic-access/teco-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teco-energy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/teco-energy/security/teco-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teco-energy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/teco-energy/authentication/teco-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teco-energy-authentication.yml
- group: company
  title: TECO Energy
  type: Website
  url: https://www.tecoenergy.com
- group: start
  title: Tampa Electric API Developer Portal
  type: DeveloperPortal
  url: https://developer.tecoenergy.com/
- group: company
  title: Tampa Electric
  type: Website
  url: https://www.tampaelectric.com/
- group: start
  title: TECO Account Portal
  type: Portal
  url: https://account.tecoenergy.com/
- group: operate
  title: Tampa Electric Outage Map
  type: StatusPage
  url: https://account.tecoenergy.com/Outage/Outagemap
- group: company
  title: TECO Energy on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/teco-energy
created: '2026-03-24'
description: TECO Energy is an energy holding company and subsidiary of Emera Inc., operating Tampa Electric (electric utility serving west central Florida) and Peoples Gas (natural gas utility serving Florida). TECO Energy provides a developer portal powered by Azure API Management at developer.tecoenergy.com, exposing APIs for outage management, account services, energy usage, billing, and grid operations. Tampa Electric serves approximately 800,000 customers across the Tampa Bay area and parts of central Florida.
examples:
- key_count: 2
  name: TECO Energy Get Usage Example
  slug: teco-energy-get-usage-example
- key_count: 2
  name: TECO Energy List Outages Example
  slug: teco-energy-list-outages-example
finops:
- has_sources: true
  method: generated
  name: TECO Energy Finops
  primary_unit: ''
  service_category: Energy / Utilities
  slug: teco-energy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teco-energy.png
json_schemas:
- name: Tampa Electric Customer Account
  property_count: 9
  slug: teco-energy-account
- name: Tampa Electric Outage
  property_count: 9
  slug: teco-energy-outage
json_structures:
- name: TECO Energy Outage Structure
  property_count: 0
  slug: teco-energy-outage-structure
jsonld:
- class_count: 36
  name: Teco Energy Context
  property_count: 0
  slug: teco-energy-context
layout: provider
modified: '2026-09-16'
name: TECO Energy
nav: Providers
network: true
overview: 'TECO Energy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounts API, Billing API, Usage API, and 3 more. Tagged areas include Energy, Utilities, Electric, Natural Gas, and Smart Grid.


  The TECO Energy catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TECO Energy''s developer surface includes authentication, developer portal, and 11 more developer resources.'
plans:
- name: TECO Energy Plans Pricing
  plan_count: 1
  slug: teco-energy-plans-pricing
press:
- date: ''
  title: TECO
  url: https://www.fox13news.com/tag/organization/teco
- date: ''
  title: Carlos Alfonso - TECO Energy
  url: https://www.linkedin.com/in/carlos-alfonso-07333937
- date: ''
  title: Social Media
  url: https://www.tampaelectric.com/socialmedia/
- date: ''
  title: Foxconn eyes $1 trillion AI data centre market with TECO ...
  url: https://invezz.com/news/2025/07/30/foxconn-eyes-1-trillion-ai-data-centre-market-with-teco-stake/
- date: ''
  title: Tampa Electric is warning customers about a growing ...
  url: https://www.facebook.com/FOX13TampaBay/posts/tampa-electric-is-warning-customers-about-a-growing-wave-of-utility-scams-using-/1458260039680854/
random_paper: 2
rate_limits:
- limit_count: 1
  name: TECO Energy Rate Limits
  slug: teco-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TECO Energy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: teco-energy-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: TECO Energy API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 1
    info: 0
    warn: 5
  slug: teco-energy-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 13.2
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.6
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.5
    catalog_earned_first_party: 0.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 67.3
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/teco-energy/teco-energy-2026-06-20T195017.png
security:
- kind: authentication
  name: TECO Energy Authentication
  slug: teco-energy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TECO Energy Domain Security
  slug: teco-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: teco-energy
tags:
- Energy
- Utilities
- Electric
- Natural Gas
- Smart Grid
- Tampa Bay
- Fortune 1000
website: https://www.tecoenergy.com
---
