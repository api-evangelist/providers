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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.hooklistener.com
  baseurl_source: declared
  description: 'Hooklistener API as documented publicly: 35 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Hooklistener API
  slug: hooklistener-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/hooklistener-com/plans/hooklistener-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hooklistener-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hooklistener-com/rules/hooklistener-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hooklistener-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hooklistener-com/json-ld/hooklistener-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hooklistener-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hooklistener-com/vocabulary/hooklistener-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hooklistener-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hooklistener-com/data-model/hooklistener-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hooklistener-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/hooklistener-com/cli/hooklistener-com-cli.yml
  title: ''
  type: CLI
  url: cli/hooklistener-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/hooklistener-com/changelog/hooklistener-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hooklistener-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/hooklistener-com/conventions/hooklistener-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hooklistener-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hooklistener-com/authentication/hooklistener-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hooklistener-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hooklistener-com/conformance/hooklistener-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hooklistener-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hooklistener-com/llms/hooklistener-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hooklistener-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hooklistener-com/well-known/hooklistener-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hooklistener-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hooklistener-com/hosts/hooklistener-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hooklistener-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hooklistener-com/vendors/hooklistener-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hooklistener-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.hooklistener.com/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hooklistener.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hooklistener.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hooklistener.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.hooklistener.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.hooklistener.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hooklistener.com/guides/mcp-ai-coding-assistants
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hooklistener.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hooklistener.com\
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hooklistener
- group: auth
  href: https://artifacts.apis.io/hooklistener-com/security/hooklistener-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hooklistener-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hooklistener.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hooklistener/skills
coverage:
  checked: '2026-11-11'
  detail: Docs are rendered via Docusaurus JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.hooklistener.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: Hooklistener provides a webhook debugging platform for AI coding agents, offering an MCP server with 67 tools, debug endpoints, monitors, email inboxes, and a CLI tunnel. It enables developers to capture, inspect, and replay webhooks from services like Claude Code, Cursor, or Codex, all for free without requiring a credit card. The service focuses on AI‑assisted development workflows and supports custom webhook responses and testing.
image: https://www.hooklistener.com/preview.png
json_schemas:
- name: GetApiV1EndpointsEndpointidRequestsRequestidForwardsResponse
  property_count: 6
  slug: hooklistener-com-get-api-v1-endpoints-endpointid-requests-requestid-forwards-response
- name: GetApiV1InboxesResponse
  property_count: 2
  slug: hooklistener-com-get-api-v1-inboxes-response
- name: GetApiV1OrganizationsIdMembersResponse
  property_count: 6
  slug: hooklistener-com-get-api-v1-organizations-id-members-response
- name: GetApiV1UptimeMonitorsIdChecksResponse
  property_count: 6
  slug: hooklistener-com-get-api-v1-uptime-monitors-id-checks-response
- name: PostApiV1InboxesResponse
  property_count: 2
  slug: hooklistener-com-post-api-v1-inboxes-response
- name: PostApiV1OrganizationsIdApiKeysResponse
  property_count: 6
  slug: hooklistener-com-post-api-v1-organizations-id-api-keys-response
jsonld:
- class_count: 28
  name: Hooklistener Com Context
  property_count: 23
  slug: hooklistener-com-context
layout: provider
modified: '2026-11-11'
name: Hooklistener
nav: Providers
network: true
overview: 'Hooklistener is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Webhook, Artificial Intelligence, Debugging, Developer Tool, and MCP.


  The Hooklistener catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hooklistener''s developer surface includes CLI, changelog, authentication, pricing, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Hooklistener Plans Pricing
  plan_count: 5
  slug: hooklistener-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Hooklistener API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: hooklistener-com-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 42.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.5
    developer_ergonomics: 52.8
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hooklistener-com/hooklistener-com-2026-12-08T215016.png
security:
- kind: authentication
  name: Hooklistener Authentication
  slug: hooklistener-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Hooklistener Domain Security
  slug: hooklistener-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hooklistener-com
tags:
- Webhook
- Artificial Intelligence
- Debugging
- Developer Tool
- MCP
website: https://hooklistener.com/
---
