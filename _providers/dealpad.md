---
access_model:
  confidence: high
  label: Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - https://www.dealpad.io/pricing
  - https://www.dealpad.io/request-demo
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/dealpad/security/dealpad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealpad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dealpad.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dealpad.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.dealpad.io/request-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dealpad.io/privacy-policy
- group: agent
  href: https://artifacts.apis.io/dealpad/llms/dealpad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dealpad-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dealpad/plans/dealpad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dealpad-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dealpad/rate-limits/dealpad-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dealpad-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dealpad/lifecycle/dealpad-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dealpad-lifecycle.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dealpad-io/
coverage:
  checked: '2026-08-13'
  detail: Dealpad sells "API integrations" as a line item on its $2,999/month Large tier behind a "Talk to our Enterprise Team" button, and publishes no reference, spec, or developer page anywhere — its only API is a session-authenticated /apiv1/ application backend that answers anonymous callers with HTTP 403.
  evidence:
  - status: 200
    url: https://www.dealpad.io/pricing
  - status: 403
    url: https://api.dealpad.io/apiv1/c/userLoad
  - status: 404
    url: https://www.dealpad.io/openapi.json
  - status: 404
    url: https://api.dealpad.io/openapi.json
  - status: 404
    url: https://www.dealpad.io/llms.txt
  - status: 526
    url: https://app.dealpad.io/
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: 'Dealpad is an AI-powered buyer-enablement and digital-sales-room platform for B2B sales teams. It centralizes the buyer and seller relationship into shared digital sales rooms, mutual action plans, and curated content, then layers "Sales Mind AI" predictive insight over each opportunity to help sellers progress complex, multi-stakeholder deals faster. Dealpad integrates with major CRMs including Salesforce, HubSpot, and Zoho, and targets sales leaders, account executives, and enterprise revenue teams. Added to the API Evangelist network as a portfolio company of 500 Global. Dealpad publishes no public developer API, OpenAPI definition, developer portal, SDK, or webhook catalog: "API integrations" is sold as a feature of the Large enterprise tier (from $2,999/month) behind a talk-to-sales gate, so the contract is not readable without a commercial conversation.'
image: https://www.dealpad.io/e45464bfae270d5d26cf.png
layout: provider
modified: '2026-08-13'
name: Dealpad
nav: Providers
network: true
overview: 'Dealpad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Enablement, Buyer Enablement, Digital Sales Room, and Sales.


  Dealpad''s developer surface includes pricing, signup flow, and 8 more developer resources.'
plans:
- name: Dealpad Plans Pricing
  plan_count: 3
  slug: dealpad-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Dealpad Rate Limits
  slug: dealpad-rate-limits
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 15.1
      score: 4.7
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dealpad/dealpad-2026-07-25T211512.png
security:
- kind: domain-security
  name: Dealpad Domain Security
  slug: dealpad-domain-security
  summary_line: DMARC
slug: dealpad
tags:
- Company
- Sales Enablement
- Buyer Enablement
- Digital Sales Room
- Sales
- CRM
- B2B
- Artificial Intelligence
website: https://dealpad.io
---
