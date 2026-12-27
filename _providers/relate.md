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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 37.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.relate.so/v1
  baseurl_source: declared
  description: 'REST API for a Relate workspace''s CRM data: contacts, organizations, notes, custom fields, lists and processes, list entries (deals), synced calendar events and notetaker recordings. Authenticated wit'
  name: Relate Public API
  slug: relate-public-api
- description: Hosted remote Model Context Protocol server that lets MCP-capable AI agents query and manage Relate CRM data (contacts, organizations, deals, notes, lists, email, campaigns and sequences, notetaker re
  name: Relate MCP
  slug: relate-mcp
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/relate/mcp/relate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/relate-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/relate/plans/relate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relate-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/relate/rules/relate-rules.yml
  title: ''
  type: Spectral
  url: rules/relate-rules.yml
- group: design
  href: https://artifacts.apis.io/relate/json-ld/relate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/relate-context.jsonld
- group: design
  href: https://artifacts.apis.io/relate/vocabulary/relate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/relate-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/relate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/relate/data-model/relate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relate-data-model.yml
- group: operate
  href: https://artifacts.apis.io/relate/changelog/relate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/relate-changelog.yml
- group: design
  href: https://artifacts.apis.io/relate/conventions/relate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/relate-conventions.yml
- group: auth
  href: https://artifacts.apis.io/relate/authentication/relate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relate-authentication.yml
- group: design
  href: https://artifacts.apis.io/relate/conformance/relate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/relate/well-known/relate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relate-well-known.yml
- group: other
  href: https://artifacts.apis.io/relate/hosts/relate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/relate-hosts.yml
- group: build
  href: https://artifacts.apis.io/relate/integrations/relate-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/relate-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/relate/vendors/relate-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/relate-vendors.yml
- group: auth
  href: https://artifacts.apis.io/relate/security/relate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.relate.so/
- group: docs
  title: ''
  type: Documentation
  url: https://www.relate.so/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://www.relate.so/docs/api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.relate.so/docs/setup/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.relate.so/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.relate.so/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.relate.so/pricing
- group: start
  title: ''
  type: Login
  url: https://app.relate.so/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.relate.so/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.relate.so/terms
- group: other
  title: ''
  type: Subprocessors
  url: https://www.relate.so/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.relate.so/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.relate.so/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.relate.so/mcp
  - status: 401
    url: https://app.relate.so/mcp
  - status: 401
    url: https://admin.relate.so/mcp
  - status: 200
    url: https://www.relate.so/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Relate is a Y Combinator-backed sales CRM for B2B companies, covering contacts, organizations, deals and sales processes, email sync, campaigns and sequences, a meeting notetaker, and reporting. Developers can work with workspace CRM data through the Relate Public API at api.relate.so/v1 (Bearer API key) and connect AI agents through the hosted Relate MCP server at app.relate.so/mcp (OAuth or an rk_ workspace token).
image: https://relate-public-static.s3.ap-northeast-2.amazonaws.com/marketing/relate-so/_framer/framerusercontent.com/assets/FEXsehpQehTCOKxTjOwvRAedrOE.png
json_schemas:
- name: GetV1CustomFieldsCustomfieldidResponse
  property_count: 8
  slug: relate-get-v1-custom-fields-customfieldid-response
- name: GetV1CustomFieldsResponse
  property_count: 8
  slug: relate-get-v1-custom-fields-response
- name: GetV1ListsListidEntriesResponse
  property_count: 9
  slug: relate-get-v1-lists-listid-entries-response
- name: GetV1ListsListidResponse
  property_count: 8
  slug: relate-get-v1-lists-listid-response
- name: GetV1ListsResponse
  property_count: 8
  slug: relate-get-v1-lists-response
- name: PostV1ListsResponse
  property_count: 9
  slug: relate-post-v1-lists-response
jsonld:
- class_count: 16
  name: Relate Context
  property_count: 27
  slug: relate-context
layout: provider
mcp_servers:
- description: Hosted remote MCP server for the Relate sales CRM. Agents query and manage contacts, organizations, deals/entries, notes, lists, email, campaigns and sequences, sender identities, notetaker records, r
  name: Relate MCP
  slug: relate-mcp
modified: '2026-12-23'
name: Relate
nav: Providers
network: true
overview: 'Relate is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Public API, and 1 more. Tagged areas include Company, CRM, Sales, B2B, and Email Marketing.


  The Relate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Relate''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: Relate Plans Pricing
  plan_count: 5
  slug: relate-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Relate Rate Limits
  slug: relate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Relate API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: relate-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 39.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 43.6
    discoverability: 68.3
    operational_transparency: 14.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Relate Authentication
  slug: relate-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Relate Domain Security
  slug: relate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: relate-capture-lead
  slug: relate-capture-lead
  url: https://artifacts.apis.io/relate/skills/relate-capture-lead.md
- name: relate-meeting-recap
  slug: relate-meeting-recap
  url: https://artifacts.apis.io/relate/skills/relate-meeting-recap.md
- name: relate-pipeline-entry
  slug: relate-pipeline-entry
  url: https://artifacts.apis.io/relate/skills/relate-pipeline-entry.md
slug: relate
tags:
- Company
- CRM
- Sales
- B2B
- Email Marketing
- MCP
- Contacts
website: https://www.relate.so/
---
