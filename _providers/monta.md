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
    pagination_ratio: paginated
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Monta Agentic Access
  operation_count: 17
  slug: monta-agentic-access
  summary_line: 17 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Signed webhook payloads deliver real-time platform events without polling, covering charge transactions, OCPP messages, sites, teams, wallet transactions, and more. Webhook subscription configuration '
  name: Monta Webhooks
  slug: webhooks
- baseURL: https://public-api.monta.com/api/v1
  baseurl_source: declared
  description: The Authentication API from Monta — 3 operation(s) for authentication.
  name: Monta Authentication API
  slug: monta-authentication-api
- baseURL: https://public-api.monta.com/api/v1
  baseurl_source: declared
  description: The Charge Points API from Monta — 5 operation(s) for charge points.
  name: Monta Charge Points API
  slug: monta-charge-points-api
- baseURL: https://public-api.monta.com/api/v1
  baseurl_source: declared
  description: The Charges API from Monta — 4 operation(s) for charges.
  name: Monta Charges API
  slug: monta-charges-api
- baseURL: https://public-api.monta.com/api/v1
  baseurl_source: declared
  description: The Utilities API from Monta — 1 operation(s) for utilities.
  name: Monta Utilities API
  slug: monta-utilities-api
- baseURL: https://public-api.monta.com/api/v1
  baseurl_source: declared
  description: The Wallet Transactions API from Monta — 3 operation(s) for wallet transactions.
  name: Monta Wallet Transactions API
  slug: monta-wallet-transactions-api
artifact_total: 19
collections:
- collection_type: open
  name: Monta Public Authentication API
  slug: open-monta-authentication-api
- collection_type: open
  name: Monta Public Authentication Charge Points API
  slug: open-monta-charge-points-api
- collection_type: open
  name: Monta Public Authentication Charges API
  slug: open-monta-charges-api
- collection_type: open
  name: Monta Public Authentication Utilities API
  slug: open-monta-utilities-api
- collection_type: open
  name: Monta Public Authentication Wallet Transactions API
  slug: open-monta-wallet-transactions-api
- collection_type: open
  name: Monta Public API
  slug: open-monta
common:
- group: company
  title: ''
  type: Blog
  url: https://monta.com/en/blog/
- group: other
  href: https://artifacts.apis.io/monta/capabilities/monta-capability-edges.yml
  title: Monta Business Capability Map
  type: CapabilityMap
  url: capabilities/monta-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/monta/agentic-access/monta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/monta-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/monta/security/monta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monta-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/monta/authentication/monta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monta-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/monta-app
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/montaapp
- group: company
  title: ''
  type: Website
  url: https://www.monta.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.public-api.monta.com/
- group: commercial
  href: https://artifacts.apis.io/monta/plans/monta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monta-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/monta/rate-limits/monta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monta-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/monta/finops/monta-finops.yml
  title: ''
  type: FinOps
  url: finops/monta-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/monta-app/claude-plugin-monta
created: '2026-06-21'
description: Monta is an EV-charging software platform that operates charge points, a consumer driver app, and back-office tools for installers, businesses, and charge point operators. The Monta Public API exposes charge points, charges (charging sessions), EVSE availability and pricing, and wallet transactions via a REST interface secured with OAuth2 client-credentials bearer tokens, plus signed webhooks for real-time platform events.
finops:
- has_sources: true
  method: generated
  name: Monta Finops
  primary_unit: ''
  service_category: EV Charging and Energy
  slug: monta-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/monta.png
layout: provider
modified: '2026-10-06'
name: Monta
nav: Providers
network: true
overview: 'Monta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Charge Points API, Charges API, and 3 more. Tagged areas include EV Charging, Electric Vehicles, Energy, and Mobility.


  The Monta catalog on APIs.io includes 1 Spectral governance ruleset.


  Monta''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Monta Plans Pricing
  plan_count: 2
  slug: monta-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: Monta Rate Limits
  slug: monta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Monta API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: monta-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.2
      score: 5.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.29
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 52.5
    developer_ergonomics: 37.7
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 29.3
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
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/monta/monta-2026-08-07T184221.png
security:
- kind: authentication
  name: Monta Authentication
  slug: monta-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Monta Domain Security
  slug: monta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: monta
tags:
- EV Charging
- Electric Vehicles
- Energy
- Mobility
website: https://www.monta.com
---
