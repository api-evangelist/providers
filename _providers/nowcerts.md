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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: NowCerts Agentic Access
  operation_count: 21
  slug: nowcerts-agentic-access
  summary_line: 21 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.nowcerts.com/api
  baseurl_source: declared
  description: Obtain and refresh bearer tokens.
  name: NowCerts Authentication API
  slug: nowcerts-authentication-api
- baseURL: https://api.nowcerts.com/api
  baseurl_source: declared
  description: Carrier, underwriter, and line-of-business reference data.
  name: NowCerts Carriers API
  slug: nowcerts-carriers-api
- baseURL: https://api.nowcerts.com/api
  baseurl_source: declared
  description: Policy endorsements and their financial detail.
  name: NowCerts Endorsements API
  slug: nowcerts-endorsements-api
- baseURL: https://api.nowcerts.com/api
  baseurl_source: declared
  description: Insureds and prospects (customers), their contacts, and related data.
  name: NowCerts Insureds API
  slug: nowcerts-insureds-api
- baseURL: https://api.nowcerts.com/api
  baseurl_source: declared
  description: Policies, coverages, and quotes.
  name: NowCerts Policies API
  slug: nowcerts-policies-api
- baseURL: https://api.nowcerts.com/api
  baseurl_source: declared
  description: Tasks, task work groups, and to-do workflow.
  name: NowCerts Tasks API
  slug: nowcerts-tasks-api
artifact_total: 20
collections:
- collection_type: open
  name: NowCerts Authentication API
  slug: open-nowcerts-authentication-api
- collection_type: open
  name: NowCerts Authentication Carriers API
  slug: open-nowcerts-carriers-api
- collection_type: open
  name: NowCerts Authentication Endorsements API
  slug: open-nowcerts-endorsements-api
- collection_type: open
  name: NowCerts Authentication Insureds API
  slug: open-nowcerts-insureds-api
- collection_type: open
  name: NowCerts Authentication Policies API
  slug: open-nowcerts-policies-api
- collection_type: open
  name: NowCerts Authentication Tasks API
  slug: open-nowcerts-tasks-api
- collection_type: open
  name: NowCerts API
  slug: open-nowcerts
common:
- group: company
  title: ''
  type: Blog
  url: https://www.nowcerts.com/blog/
- group: other
  href: https://artifacts.apis.io/nowcerts/capabilities/nowcerts-capability-edges.yml
  title: NowCerts Business Capability Map
  type: CapabilityMap
  url: capabilities/nowcerts-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nowcerts/agentic-access/nowcerts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nowcerts-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nowcerts/security/nowcerts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nowcerts-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nowcerts/authentication/nowcerts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nowcerts-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/momentumamp
- group: company
  title: ''
  type: Website
  url: https://www.nowcerts.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.nowcerts.com/Help
- group: commercial
  href: https://artifacts.apis.io/nowcerts/plans/nowcerts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nowcerts-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nowcerts/rate-limits/nowcerts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nowcerts-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nowcerts/finops/nowcerts-finops.yml
  title: ''
  type: FinOps
  url: finops/nowcerts-finops.yml
created: '2026-07-10'
description: NowCerts (rebranded to Momentum AMP, but the API is still served from api.nowcerts.com) is a cloud insurance agency management system (AMS) for independent agencies. It exposes a documented REST API that lets agencies and their integration partners import, update, and retrieve their own book of business - insureds and prospects, policies and coverages, carriers and underwriters, endorsements and commissions, tasks and workflow, drivers, vehicles, properties, claims, certificates of insurance, notes, SMS, and payments. The API is token-authenticated and reachable by any NowCerts agency whose account has the "API Integration" agent role assigned; API integrations are gated to the Professional tier and above. Endpoints are documented on the public ASP.NET Web API help page at api.nowcerts.com/Help and are widely used through Zapier and partner integrations.
finops:
- has_sources: true
  method: generated
  name: NowCerts Finops
  primary_unit: ''
  service_category: Insurance Agency Management Software
  slug: nowcerts-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nowcerts.png
layout: provider
modified: '2026-10-06'
name: NowCerts
nav: Providers
network: true
overview: 'NowCerts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Carriers API, Endorsements API, and 3 more. Tagged areas include Insurance, Insurtech, Agency Management System, AMS, and Policies.


  The NowCerts catalog on APIs.io includes 1 Spectral governance ruleset.


  NowCerts'' developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: NowCerts Plans Pricing
  plan_count: 4
  slug: nowcerts-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: NowCerts Rate Limits
  slug: nowcerts-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: NowCerts API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 7
  slug: nowcerts-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 16.6
      score: 7.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.9
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nowcerts/nowcerts-2026-08-07T185637.png
security:
- kind: authentication
  name: NowCerts Authentication
  slug: nowcerts-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NowCerts Domain Security
  slug: nowcerts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nowcerts
tags:
- Insurance
- Insurtech
- Agency Management System
- AMS
- Policies
- Insureds
- Certificates of Insurance
- REST
website: https://www.nowcerts.com
---
