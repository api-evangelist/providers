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
    event_surface_described: false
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Nectar Agentic Access
  operation_count: 9
  slug: nectar-hr-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.nectarhr.com
  baseurl_source: declared
  description: The Analytics API from Nectar — 1 operation(s) for analytics.
  name: Nectar Analytics API
  slug: nectar-hr-analytics-api
- baseURL: https://api.nectarhr.com
  baseurl_source: declared
  description: The Custom Awards API from Nectar — 2 operation(s) for custom awards.
  name: Nectar Custom Awards API
  slug: nectar-hr-custom-awards-api
- baseURL: https://api.nectarhr.com
  baseurl_source: declared
  description: The Flows API from Nectar — 1 operation(s) for flows.
  name: Nectar Flows API
  slug: nectar-hr-flows-api
- baseURL: https://api.nectarhr.com
  baseurl_source: declared
  description: The Health API from Nectar — 1 operation(s) for health.
  name: Nectar Health API
  slug: nectar-hr-health-api
- baseURL: https://api.nectarhr.com
  baseurl_source: declared
  description: The Recognition API from Nectar — 1 operation(s) for recognition.
  name: Nectar Recognition API
  slug: nectar-hr-recognition-api
- baseURL: https://api.nectarhr.com
  baseurl_source: declared
  description: The Users API from Nectar — 2 operation(s) for users.
  name: Nectar Users API
  slug: nectar-hr-users-api
artifact_total: 21
collections:
- collection_type: open
  name: Nectar Public Analytics API
  slug: open-nectar-hr-analytics-api
- collection_type: open
  name: Nectar Public Analytics Custom Awards API
  slug: open-nectar-hr-custom-awards-api
- collection_type: open
  name: Nectar Public Analytics Flows API
  slug: open-nectar-hr-flows-api
- collection_type: open
  name: Nectar Public Analytics Health API
  slug: open-nectar-hr-health-api
- collection_type: open
  name: Nectar Public Analytics Recognition API
  slug: open-nectar-hr-recognition-api
- collection_type: open
  name: Nectar Public Analytics Users API
  slug: open-nectar-hr-users-api
common:
- group: company
  title: ''
  type: Blog
  url: https://nectarhr.com/resources/blog
- group: other
  href: https://artifacts.apis.io/nectar-hr/capabilities/nectar-hr-capability-edges.yml
  title: Nectar Business Capability Map
  type: CapabilityMap
  url: capabilities/nectar-hr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nectar-hr/agentic-access/nectar-hr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nectar-hr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nectar-hr/security/nectar-hr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nectar-hr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nectar-hr/security/nectar-hr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nectar-hr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nectar-hr/security/nectar-hr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nectar-hr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nectar-hr/authentication/nectar-hr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nectar-hr-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nectarhr
- group: company
  title: ''
  type: Website
  url: https://nectarhr.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.nectarhr.com/docs
- group: commercial
  href: https://artifacts.apis.io/nectar-hr/plans/nectar-hr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nectar-hr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nectar-hr/rate-limits/nectar-hr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nectar-hr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nectar-hr/finops/nectar-hr-finops.yml
  title: ''
  type: FinOps
  url: finops/nectar-hr-finops.yml
- group: other
  href: https://artifacts.apis.io/nectar-hr/compliance/nectar-hr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nectar-hr-compliance.yml
created: '2026-07-10'
description: Nectar is an employee recognition and rewards platform that helps organizations build culture through peer-to-peer and manager recognition, a points-based global rewards catalog (gift cards, Amazon, swag, custom company rewards), automated milestone celebrations, and internal comms. Nectar exposes a documented Open API (base https://api.nectarhr.com, Swagger at /docs) covering users, the company recognition feed, custom awards, financial redemption analytics, and Flow triggers. The API is an account add-on - access is enabled by Nectar support/your account manager and then a scoped API key is generated in Settings > Integrations; all endpoints use Bearer (JWT) authentication.
finops:
- has_sources: true
  method: generated
  name: Nectar Finops
  primary_unit: ''
  service_category: HR and Employee Recognition
  slug: nectar-hr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nectar-hr.png
layout: provider
modified: '2026-10-06'
name: Nectar
nav: Providers
network: true
overview: 'Nectar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Custom Awards API, Flows API, and 3 more. Tagged areas include Employee Recognition, Rewards, Points, Human Resources, and Employee Engagement.


  The Nectar catalog on APIs.io includes 1 Spectral governance ruleset.


  Nectar''s developer surface includes engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: Nectar Plans Pricing
  plan_count: 4
  slug: nectar-hr-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 6
  name: Nectar Rate Limits
  slug: nectar-hr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Nectar API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 6
    warn: 3
  slug: nectar-hr-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 18.8
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 34.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.97
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 56.1
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/nectar-hr/nectar-hr-2026-08-07T184814.png
security:
- kind: authentication
  name: Nectar Authentication
  slug: nectar-hr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nectar Domain Security
  slug: nectar-hr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nectar Vulnerability Disclosure
  slug: nectar-hr-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nectar Trust Center
  slug: nectar-hr-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: nectar-hr
tags:
- Employee Recognition
- Rewards
- Points
- Human Resources
- Employee Engagement
- Culture
- People Operations
- Loyalty & Incentives
website: https://nectarhr.com
---
