---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Trackingplan Agentic Access
  operation_count: 2
  slug: trackingplan-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Real-time access to Trackingplan monitoring data straight from the data exploration views, for BI tools, internal dashboards and custom workflows. Set up on request through Trackingplan support; no pu
  name: Trackingplan Exploration API
  slug: trackingplan-exploration-api
- description: Remote HTTP MCP server that connects a tracking plan to Claude, Cursor, ChatGPT or an IDE; users sign in as themselves via OAuth (or an access token) and can ask about and change their plans. Listed i
  name: Trackingplan MCP Endpoint
  slug: trackingplan-mcp-endpoint
- baseURL: https://eu-api.trackingplan.com/
  baseurl_source: declared
  description: Export the data from your plan in CSV or JSON format
  name: Trackingplan Export API
  slug: trackingplan-export-api
- baseURL: https://eu-api.trackingplan.com/
  baseurl_source: declared
  description: Retrieve the status of events and properties for each day and provider in your tracking plan
  name: Trackingplan Status By Day And Provider API
  slug: trackingplan-status-by-day-and-provider-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/trackingplan/agentic-access/trackingplan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trackingplan-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trackingplan/plans/trackingplan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trackingplan-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trackingplan/rules/trackingplan-rules.yml
  title: ''
  type: Spectral
  url: rules/trackingplan-rules.yml
- group: design
  href: https://artifacts.apis.io/trackingplan/json-ld/trackingplan-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trackingplan-context.jsonld
- group: design
  href: https://artifacts.apis.io/trackingplan/vocabulary/trackingplan-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trackingplan-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trackingplan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trackingplan/data-model/trackingplan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trackingplan-data-model.yml
- group: build
  href: https://artifacts.apis.io/trackingplan/cli/trackingplan-cli.yml
  title: ''
  type: CLI
  url: cli/trackingplan-cli.yml
- group: operate
  href: https://artifacts.apis.io/trackingplan/changelog/trackingplan-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trackingplan-changelog.yml
- group: design
  href: https://artifacts.apis.io/trackingplan/conventions/trackingplan-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trackingplan-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trackingplan/authentication/trackingplan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trackingplan-authentication.yml
- group: operate
  href: https://artifacts.apis.io/trackingplan/lifecycle/trackingplan-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/trackingplan-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trackingplan/lifecycle/trackingplan-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trackingplan-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trackingplan/errors/trackingplan-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trackingplan-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trackingplan/conformance/trackingplan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trackingplan-conformance.yml
- group: other
  href: https://artifacts.apis.io/trackingplan/overlays/trackingplan-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trackingplan-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trackingplan/llms/trackingplan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trackingplan-llms.txt
- group: build
  href: https://artifacts.apis.io/trackingplan/mcp/trackingplan-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trackingplan-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trackingplan/mcp/trackingplan-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trackingplan-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trackingplan/well-known/trackingplan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trackingplan-well-known.yml
- group: other
  href: https://artifacts.apis.io/trackingplan/hosts/trackingplan-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trackingplan-hosts.yml
- group: build
  href: https://artifacts.apis.io/trackingplan/integrations/trackingplan-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trackingplan-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trackingplan/vendors/trackingplan-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trackingplan-vendors.yml
- group: build
  href: https://artifacts.apis.io/trackingplan/packages/trackingplan-packages.yml
  title: ''
  type: SDKs
  url: packages/trackingplan-packages.yml
- group: build
  href: https://artifacts.apis.io/trackingplan/packages/trackingplan-packages.yml
  title: ''
  type: Packages
  url: packages/trackingplan-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.trackingplan.com/team/agus-gomez
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.trackingplan.com`
- group: auth
  href: https://artifacts.apis.io/trackingplan/security/trackingplan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trackingplan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trackingplan.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.trackingplan.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.trackingplan.com/docs/trackingplan-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trackingplan.com/docs/installing-trackingplan
- group: operate
  title: ''
  type: Support
  url: mailto:support@trackingplan.com
- group: company
  title: ''
  type: Blog
  url: https://www.trackingplan.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.trackingplan.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trackingplan.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.trackingplan.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.trackingplan.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trackingplan
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trackingplan
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/trackingplanco
- group: company
  title: ''
  type: About
  url: https://www.trackingplan.com/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trackingplan.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trackingplan.com/privacy-policy
created: '2026-12-24'
description: Trackingplan is a digital analytics monitoring and QA platform that positions itself as a digital analytics agent. It automatically discovers and audits the analytics, marketing pixel, data layer and consent data that websites, mobile apps and server-side integrations send, warns teams about broken tracking, missing events, naming-convention and privacy/consent issues, and answers performance, consent and martech questions. It provides web, iOS, Android and React Native SDKs, Slack integration, a Trackingplan API with Exploration and Export APIs, and an MCP endpoint. Backed by Y Combinator, and building since 2021.
image: https://www.trackingplan.com/images/og-home.png
json_schemas:
- name: ExportApiCSVResponse
  property_count: 0
  slug: trackingplan-export-api-csvresponse
- name: ExportApiJSONResponse
  property_count: 2
  slug: trackingplan-export-api-jsonresponse
jsonld:
- class_count: 8
  name: Trackingplan Context
  property_count: 20
  slug: trackingplan-context
layout: provider
mcp_servers:
- description: 'Trackingplan''s official hosted MCP server. You connect it to Claude, Cursor, ChatGPT or an IDE as an HTTP MCP server, and each user signs in as themselves through the browser (OAuth). The docs say no '
  name: Trackingplan MCP Endpoint
  slug: trackingplan-mcp-endpoint
modified: '2026-12-24'
name: Trackingplan
nav: Providers
network: true
overview: 'Trackingplan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Export API, Status By Day And Provider API, and 2 more. Tagged areas include Company, Analytics, Data Quality, Tracking, and Monitoring.


  The Trackingplan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trackingplan''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 37 more developer resources.'
plans:
- name: Trackingplan Plans Pricing
  plan_count: 3
  slug: trackingplan-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Trackingplan Rate Limits
  slug: trackingplan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Trackingplan API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: trackingplan-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 58.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.6
  coverage:
    artifact_dirs: 29
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 68.5
    developer_ergonomics: 73.8
    discoverability: 68.3
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Trackingplan Authentication
  slug: trackingplan-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Trackingplan Domain Security
  slug: trackingplan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: export-and-audit-tracking-plan
  slug: trackingplan-export-and-audit-tracking-plan
  url: https://artifacts.apis.io/trackingplan/skills/trackingplan-export-and-audit-tracking-plan.md
slug: trackingplan
tags:
- Company
- Analytics
- Data Quality
- Tracking
- Monitoring
- Marketing
- Privacy
- Consent Management
website: https://www.trackingplan.com
---
