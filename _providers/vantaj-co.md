---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: documented
    agentic_access: false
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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.vantaj.co
  baseurl_source: declared
  description: Vantaj API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Vantaj API
  slug: vantaj-co-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/vantaj-co/capabilities/vantaj-co-capability-edges.yml
  title: Vantaj Business Capability Map
  type: CapabilityMap
  url: capabilities/vantaj-co-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/vantaj-co/plans/vantaj-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vantaj-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vantaj-co/rules/vantaj-co-rules.yml
  title: ''
  type: Spectral
  url: rules/vantaj-co-rules.yml
- group: design
  href: https://artifacts.apis.io/vantaj-co/json-ld/vantaj-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vantaj-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/vantaj-co/vocabulary/vantaj-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vantaj-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vantaj-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vantaj-co/data-model/vantaj-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vantaj-co-data-model.yml
- group: auth
  href: https://artifacts.apis.io/vantaj-co/authentication/vantaj-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vantaj-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/vantaj-co/conformance/vantaj-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vantaj-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vantaj-co/llms/vantaj-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vantaj-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/vantaj-co/mcp/vantaj-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vantaj-co-mcp.yml
- group: other
  href: https://artifacts.apis.io/vantaj-co/hosts/vantaj-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vantaj-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/vantaj-co/vendors/vantaj-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vantaj-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vantaj.co/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.vantaj.co/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vantaj.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://vantaj.co/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://vantaj.co/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://vantaj.co/changelog
- group: company
  title: ''
  type: Blog
  url: https://vantaj.co/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://vantaj.co/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/vantaj-co/security/vantaj-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vantaj-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vantaj.co/
coverage:
  checked: '2026-11-27'
  detail: Documentation is public but no machine‑readable OpenAPI/GraphQL contract was found.
  evidence:
  - status: 200
    url: https://vantaj.co/docs/api/introduction
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Vantaj provides a comprehensive uptime monitoring platform that delivers real‑time status pages, automated alerts, and performance metrics for websites and APIs. It helps businesses ensure high availability, quickly detect downtime, and maintain service reliability across global infrastructures. The service includes customizable dashboards, multi‑region monitoring, and integration options for incident management workflows.
image: https://vantaj.co/og.png
json_schemas:
- name: DeleteV1StatusPagesIdResponse
  property_count: 1
  slug: vantaj-co-delete-v1-status-pages-id-response
- name: GetV1DomainsResponse
  property_count: 2
  slug: vantaj-co-get-v1-domains-response
- name: GetV1StatusPagesIdResponse
  property_count: 1
  slug: vantaj-co-get-v1-status-pages-id-response
- name: GetV1StatusPagesResponse
  property_count: 2
  slug: vantaj-co-get-v1-status-pages-response
- name: PatchV1StatusPagesIdResponse
  property_count: 1
  slug: vantaj-co-patch-v1-status-pages-id-response
- name: PostV1StatusPagesResponse
  property_count: 1
  slug: vantaj-co-post-v1-status-pages-response
jsonld:
- class_count: 37
  name: Vantaj Co Context
  property_count: 17
  slug: vantaj-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.vantaj.co.
  name: Vantaj MCP Server
  slug: vantaj-co-mcp-yml
modified: '2026-11-27'
name: Vantaj
nav: Providers
network: true
overview: 'Vantaj is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Uptime, Status Pages, and Alerts.


  The Vantaj catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vantaj''s developer surface includes authentication, signup flow, pricing, documentation, changelog, engineering blog, getting-started guide, and 16 more developer resources.'
plans:
- name: Vantaj Plans Pricing
  plan_count: 4
  slug: vantaj-co-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Vantaj API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 3
  slug: vantaj-co-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 38.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.89
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 36.6
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.9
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vantaj Authentication
  slug: vantaj-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vantaj Domain Security
  slug: vantaj-co-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: vantaj-co-create-and-fetch-status-page
  slug: vantaj-co-create-and-fetch-status-page
  url: https://artifacts.apis.io/vantaj-co/skills/vantaj-co-create-and-fetch-status-page.md
- name: vantaj-co-create-monitor
  slug: vantaj-co-create-monitor
  url: https://artifacts.apis.io/vantaj-co/skills/vantaj-co-create-monitor.md
- name: vantaj-co-manage-domain
  slug: vantaj-co-manage-domain
  url: https://artifacts.apis.io/vantaj-co/skills/vantaj-co-manage-domain.md
- name: vantaj-co-project-create-and-retrieve
  slug: vantaj-co-project-create-and-retrieve
  url: https://artifacts.apis.io/vantaj-co/skills/vantaj-co-project-create-and-retrieve.md
slug: vantaj-co
tags:
- Monitoring
- Uptime
- Status Pages
- Alerts
website: https://vantaj.co/
---
