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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Fillout Agentic Access
  operation_count: 8
  slug: fillout-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: REST API for retrieving forms and submissions. Bearer API key auth. Endpoints under /v1/api/ — /forms, /forms/{formId}, /forms/{formId}/ submissions, etc. Self-hosted Fillout and the EU agent return t
  name: Fillout REST API
  slug: rest
- baseURL: https://api.fillout.com/v1/api
  baseurl_source: declared
  description: The Forms API from Fillout — 4 operation(s) for forms.
  name: Fillout Forms API
  slug: fillout-forms-api
- baseURL: https://api.fillout.com/v1/api
  baseurl_source: declared
  description: The Webhook API from Fillout — 2 operation(s) for webhook.
  name: Fillout Webhook API
  slug: fillout-webhook-api
artifact_total: 14
collections:
- collection_type: open
  name: Fillout REST Forms API
  slug: open-fillout-forms-api
- collection_type: open
  name: Fillout REST Forms Webhook API
  slug: open-fillout-webhook-api
- collection_type: open
  name: Fillout REST API
  slug: open-fillout
common:
- group: agent
  href: https://artifacts.apis.io/fillout/agentic-access/fillout-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fillout-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fillout/security/fillout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fillout-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fillout/authentication/fillout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fillout-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fillout
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fillout
- group: company
  title: ''
  type: Website
  url: https://www.fillout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fillout.com/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fillout.com/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.fillout.com/help
- group: commercial
  href: https://artifacts.apis.io/fillout/plans/fillout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fillout-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fillout/rate-limits/fillout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fillout-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fillout/finops/fillout-finops.yml
  title: ''
  type: FinOps
  url: finops/fillout-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.fillout.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.fillout.com/blog
created: '2026-05-08'
description: Fillout is a form builder with deep native integrations into Airtable, Notion, Salesforce, HubSpot and Google Sheets — focused on connected data workflows. The Fillout REST API exposes forms and submissions endpoints under /v1/api/. Bearer-token authentication via API keys generated in the Fillout developer settings.
finops:
- has_sources: true
  method: generated
  name: Fillout Finops
  primary_unit: plan-month
  service_category: Forms / Workflow
  slug: fillout-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fillout.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fillout.com over HTTP.
  name: Fillout MCP Server
  slug: fillout
modified: '2026-05-08'
name: Fillout
nav: Providers
network: true
overview: 'Fillout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Forms API, Webhook API, and 1 more. Tagged areas include Forms, Surveys, No-Code, Airtable, and Notion.


  The Fillout catalog on APIs.io includes 1 Spectral governance ruleset.


  Fillout''s developer surface includes authentication, documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Fillout Plans Pricing
  plan_count: 5
  slug: fillout-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Fillout Rate Limits
  slug: fillout-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Fillout API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: fillout-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.02
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 59.6
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fillout/fillout-2026-06-20T181207.png
security:
- kind: authentication
  name: Fillout Authentication
  slug: fillout-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fillout Domain Security
  slug: fillout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fillout
tags:
- Forms
- Surveys
- No-Code
- Airtable
- Notion
- Salesforce
- HubSpot
- Workflows
website: https://www.fillout.com/
---
