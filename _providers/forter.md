---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - finops
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Forter Agentic Access
  operation_count: 8
  slug: forter-agentic-access
  summary_line: 8 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.forter.secure.com
  baseurl_source: declared
  description: Signup and login (account takeover) decisions.
  name: Forter Accounts API
  slug: forter-accounts-api
- baseURL: https://api.forter.secure.com
  baseurl_source: declared
  description: Data-subject profile access for privacy and compliance.
  name: Forter Data Privacy API
  slug: forter-data-privacy-api
- baseURL: https://api.forter.secure.com
  baseurl_source: declared
  description: Chargeback disputes and customer compensation requests.
  name: Forter Disputes API
  slug: forter-disputes-api
- baseURL: https://api.forter.secure.com
  baseurl_source: declared
  description: Order and checkout fraud/abuse decisions and order status.
  name: Forter Orders API
  slug: forter-orders-api
artifact_total: 17
collections:
- collection_type: open
  name: Forter Accounts API
  slug: open-forter-accounts-api
- collection_type: open
  name: Forter Accounts Data Privacy API
  slug: open-forter-data-privacy-api
- collection_type: open
  name: Forter Accounts Disputes API
  slug: open-forter-disputes-api
- collection_type: open
  name: Forter Accounts Orders API
  slug: open-forter-orders-api
- collection_type: open
  name: Forter API
  slug: open-forter
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.forter.com/platform/payment-optimization/
- group: other
  href: https://artifacts.apis.io/forter/capabilities/forter-capability-edges.yml
  title: Forter Business Capability Map
  type: CapabilityMap
  url: capabilities/forter-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/forter/a2a/forter-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/forter-a2a.yml
- group: agent
  href: https://artifacts.apis.io/forter/agentic-access/forter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/forter/security/forter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forter-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/forter/authentication/forter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forter-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/forter
- group: company
  title: ''
  type: Website
  url: https://www.forter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.forter.com/
- group: commercial
  href: https://artifacts.apis.io/forter/plans/forter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/forter/rate-limits/forter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/forter/finops/forter-finops.yml
  title: ''
  type: FinOps
  url: finops/forter-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.forter.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://docs.forter.com/contact
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.forter.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://forter.com/.well-known/agent-skills/index.json
created: '2026-07-12'
description: Forter is a fraud prevention and digital identity platform for online commerce. Its Decision API returns real-time trust-or-not decisions for orders, payments, account signups, and logins, drawing on a global identity graph and machine learning trained across a large network of merchants. Beyond fraud management, Forter covers chargeback recovery, abuse prevention, payment optimization, 3DS orchestration, and identity protection. Access is enterprise / contact-sales - API credentials (a per-account site ID and API key) are provisioned by Forter during onboarding, and requests are sent to a dedicated per-tenant host.
finops:
- has_sources: true
  method: generated
  name: Forter Finops
  primary_unit: ''
  service_category: Fraud Prevention and Identity
  slug: forter-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.forter.com over HTTP; 5 tools listed.
  name: Forter MCP Server
  slug: forter
modified: '2026-07-12'
name: Forter
nav: Providers
network: true
overview: 'Forter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Data Privacy API, Disputes API, and 1 more. Tagged areas include Fraud Prevention, Identity, Trust, Payments, and Chargebacks.


  The Forter catalog on APIs.io includes 1 Spectral governance ruleset.


  Forter''s developer surface includes pricing, authentication, documentation, engineering blog, support, and 11 more developer resources.'
plans:
- name: Forter Plans Pricing
  plan_count: 0
  slug: forter-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Forter Rate Limits
  slug: forter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Forter API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: forter-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.79
      facet: regulatory
      mean: 19.5
      score: 7.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 43.5
    catalog_earned_first_party: 0.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 13.6
    contract_quality: 54.3
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/forter/forter-2026-07-25T215001.png
security:
- kind: authentication
  name: Forter Authentication
  slug: forter-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Forter Domain Security
  slug: forter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forter
tags:
- Fraud Prevention
- Identity
- Trust
- Payments
- Chargebacks
- Account Protection
- E-Commerce
- Risk Management
- Machine Learning
- A2A
website: https://www.forter.com/
---
