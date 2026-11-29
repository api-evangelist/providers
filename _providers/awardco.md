---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-11-28'
api_count: 4
apis:
- description: Provision and manage employees in an Awardco instance. Awardco's public documentation names Create User, Import Users (bulk), and Reset User Password endpoints, all flagged as sensitive and permission
  name: Awardco Users API
  provenance: modeled
  slug: awardco-users-api
- description: Programmatically recognize employees and issue recognition tied to an organization's programs and values. Awardco documents that API keys with the appropriate permission can recognize employees; the e
  name: Awardco Recognition API
  provenance: modeled
  slug: awardco-recognition-api
- description: Award, adjust, and reconcile employee point balances that fund redemptions in Awardco's rewards marketplace (Amazon Business, gift cards, swag, and service awards). Awarding and adjusting points are d
  name: Awardco Points and Awards API
  provenance: modeled
  slug: awardco-points-api
- description: Retrieve reporting data and program activity over REST. Awardco documents that reporting templates can be exported to CSV or scheduled to send via its REST API, and that API keys can retrieve reports.
  name: Awardco Reporting API
  provenance: modeled
  slug: awardco-reporting-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/awardco/security/awardco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awardco-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/awardco
- group: company
  title: ''
  type: Website
  url: https://www.awardco.com
- group: docs
  title: ''
  type: Documentation
  url: https://code.awardco.com/api
- group: auth
  title: ''
  type: Authentication
  url: https://awardco.my.site.com/Customerhelp/s/article/Managing-API-Keys
- group: commercial
  href: https://artifacts.apis.io/awardco/plans/awardco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awardco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/awardco/rate-limits/awardco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/awardco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/awardco/finops/awardco-finops.yml
  title: ''
  type: FinOps
  url: finops/awardco-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.awardco.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.awardco.com/
created: '2026-07-10'
description: Awardco is an all-in-one employee recognition, rewards, and engagement platform built around a global rewards marketplace that includes a native Amazon Business integration, gift cards, service awards, and swag. Awardco exposes a documented public REST API at https://api.awardco.com/api for administrators and integration partners - callers authenticate with a permission-scoped API key passed as a request header, all responses are JSON with a success flag, and all timestamps are ISO 8601. The API is not open self-serve - it is gated behind an Awardco account and the API Key Management permission, and partners additionally send an X-Partner-Id header. Documented capabilities cover user provisioning (create, import, reset password), recognizing employees and awarding points, and retrieving or scheduling reports. Awardco also ships prebuilt HRIS, SSO/SAML, Slack, and Microsoft Teams integrations plus Awardco Connect for custom flows. Exact request and response schemas for individual
  methods are not published on the open web, so the API surfaces below are modeled from Awardco's public documentation and help center rather than a released OpenAPI definition.
finops:
- has_sources: true
  method: generated
  name: Awardco Finops
  primary_unit: ''
  service_category: ''
  slug: awardco-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/awardco.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.awardco.com over HTTP.
  name: Awardco MCP Server
  slug: awardco
modified: '2026-07-10'
name: Awardco
nav: Providers
network: true
overview: 'Awardco is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Employee Recognition, Rewards, Engagement, Human Resources, and Incentives.


  Awardco''s developer surface includes documentation, authentication, engineering blog, and 7 more developer resources.'
plans:
- name: Awardco Plans Pricing
  plan_count: 6
  slug: awardco-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Awardco Rate Limits
  slug: awardco-rate-limits
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.94
      facet: regulatory
      mean: 18.8
      score: 5.9
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 73.3
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/awardco/awardco-2026-07-25T202020.png
security:
- kind: domain-security
  name: Awardco Domain Security
  slug: awardco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: awardco
tags:
- Employee Recognition
- Rewards
- Engagement
- Human Resources
- Incentives
- Points
- Loyalty & Incentives
- Software-as-a-Service
- Employee Engagement
- Recognition
website: https://www.awardco.com
---
