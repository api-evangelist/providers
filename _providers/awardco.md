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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
api_count: 5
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
- baseURL: https://api.awardco.com/api
  baseurl_source: declared
  description: Awardco API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Awardco API
  slug: awardco-api
artifact_total: 14
asyncapis:
- description: ''
  name: Awardco Webhooks
  slug: awardco-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/awardco/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/awardco/rules/awardco-rules.yml
  title: ''
  type: Spectral
  url: rules/awardco-rules.yml
- group: design
  href: https://artifacts.apis.io/awardco/vocabulary/awardco-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/awardco-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/awardco/asyncapi/awardco-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/awardco-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/awardco/authentication/awardco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/awardco-authentication.yml
- group: design
  href: https://artifacts.apis.io/awardco/conformance/awardco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/awardco-conformance.yml
- group: agent
  href: https://artifacts.apis.io/awardco/mcp/awardco-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/awardco-mcp.yml
- group: agent
  href: https://artifacts.apis.io/awardco/well-known/awardco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/awardco-well-known.yml
- group: other
  href: https://artifacts.apis.io/awardco/hosts/awardco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awardco-hosts.yml
- group: build
  href: https://artifacts.apis.io/awardco/integrations/awardco-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/awardco-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/awardco/vendors/awardco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/awardco-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.awardco.com
- group: operate
  title: ''
  type: Support
  url: https://help.awardco.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.awardco.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.awardco.com/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.awardco.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.awardco.com/start/login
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
- group: build
  title: ''
  type: Integrations
  url: https://www.awardco.com/platform/integrations
- group: commercial
  href: https://artifacts.apis.io/awardco/plans/awardco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awardco-plans-pricing.yml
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
coverage:
  checked: '2026-12-08'
  detail: Awardco publishes developer documentation but serves no machine‑readable contract from it.
  evidence:
  - status: 406
    url: https://api.awardco.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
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
overview: 'Awardco is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Employee Recognition, Rewards, Engagement, Human Resources, and Incentives.


  The Awardco catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Awardco''s developer surface includes authentication, support, pricing, documentation, engineering blog, and 22 more developer resources.'
plans:
- name: Awardco Plans Pricing
  plan_count: 6
  slug: awardco-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Awardco Rate Limits
  slug: awardco-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Awardco API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: awardco-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 18.8
      score: 21.9
      weight: 0.15
    base: 28.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.44
  coverage:
    artifact_dirs: 23
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 20.3
    developer_ergonomics: 23.8
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 29.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/awardco/awardco-2026-07-25T202020.png
security:
- kind: authentication
  name: Awardco Authentication
  slug: awardco-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Awardco Domain Security
  slug: awardco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: awardco-start-report-task
  slug: awardco-start-report-task
  url: https://artifacts.apis.io/awardco/skills/awardco-start-report-task.md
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
