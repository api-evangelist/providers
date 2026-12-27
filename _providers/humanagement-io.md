---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP) that lets an AI assistant work inside a Humanagement company with the user''s own permissions: search, read, create, edit, publish, archive or del'
  name: Humanagement MCP Connector
  slug: humanagement-mcp-connector
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/humanagement-io/plans/humanagement-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humanagement-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/humanagement-io/well-known/humanagement-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humanagement-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/humanagement-io/hosts/humanagement-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/humanagement-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/humanagement-io/integrations/humanagement-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/humanagement-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/humanagement-io/vendors/humanagement-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/humanagement-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.humanagement.io/articles/public/humanagement/details/10542
- group: auth
  href: https://artifacts.apis.io/humanagement-io/security/humanagement-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanagement-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humanagement.io/
- group: company
  title: ''
  type: Blog
  url: https://humanagement.io/blog-right-sidebar/
- group: commercial
  title: ''
  type: Pricing
  url: https://humanagement.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humanagement.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humanagement.io/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.humanagement.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.humanagement.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.humanagement.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.humanagement.io/signin
- group: other
  title: ''
  type: Leadership
  url: https://humanagement.io/team/
- group: build
  title: ''
  type: Integrations
  url: https://zapier.com/apps/humanagement/integrations
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://humanagement.io/privacy-policy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://humanagement.io/privacy-policy/
created: '2026-12-25'
description: Humanagement (Humanagement LLC, Clearwater, Florida) is an employee training and knowledge management platform that combines a searchable knowledge base, a drag-and-drop course builder with AI quiz generation, compliance tracking with read receipts and update-and-notify versioning, company stats and KPI tracking, and HR tools such as time-off requests and clock in/out. It exposes a remote Model Context Protocol connector at mcp.humanagement.io, secured with OAuth, that lets AI assistants search and write articles, build and assign courses, check compliance, enter stats and manage people with the signed-in user's permissions, and it ships a Zapier app for automation.
layout: provider
mcp_servers:
- description: Remote Model Context Protocol server that lets an AI assistant work inside a Humanagement company with the signed-in user's own permissions.
  name: Humanagement MCP connector
  slug: io-humanagement-humanagement
modified: '2026-12-25'
name: Humanagement
nav: Providers
network: true
overview: 'Humanagement is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Training, Knowledge Management, LMS, and Compliance.


  Humanagement''s developer surface includes getting-started guide, engineering blog, pricing, support, documentation, signup flow, and 14 more developer resources.'
plans:
- name: Humanagement Plans Pricing
  plan_count: 3
  slug: humanagement-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Humanagement Rate Limits
  slug: humanagement-io-rate-limits
scopes:
- name: Humanagement Scopes
  scope_count: 2
  slug: humanagement-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 18.4
      score: 30.7
      weight: 0.15
    base: 26.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.76
  coverage:
    artifact_dirs: 12
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Humanagement Authentication
  slug: humanagement-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Humanagement Domain Security
  slug: humanagement-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: humanagement-io
tags:
- Company
- Employee Training
- Knowledge Management
- LMS
- Compliance
- Human Resources
- MCP
- Software-as-a-Service
website: https://humanagement.io/
---
