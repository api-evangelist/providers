---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-20'
api_count: 4
apis:
- description: 'Hosted, unauthenticated Streamable-HTTP MCP server on the AirMDR documentation host (Mintlify-operated) exposing three tools: search the AirMDR documentation, run read-only queries against a virtual f'
  name: AirMDR Documentation MCP Server
  slug: airmdr-documentation-mcp-server
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The AlertCatalog API from AirMDR — 8 operation(s) for alertcatalog.
  name: AirMDR Alert Catalog API
  slug: airmdr-alertcatalog-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Alerts API from AirMDR — 15 operation(s) for alerts.
  name: AirMDR Alerts API
  slug: airmdr-alerts-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The AlertTypes API from AirMDR — 3 operation(s) for alerttypes.
  name: AirMDR Alert Types API
  slug: airmdr-alerttypes-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Case Manager API from AirMDR — 32 operation(s) for case manager.
  name: AirMDR Case Manager API
  slug: airmdr-case-manager-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Case Manager Internal API from AirMDR — 10 operation(s) for case manager internal.
  name: AirMDR Case Manager Internal API
  slug: airmdr-case-manager-internal-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Case Manager V2 API from AirMDR — 43 operation(s) for case manager v2.
  name: AirMDR Case Manager V2 API
  slug: airmdr-case-manager-v2-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The CaseDecisionAutomation API from AirMDR — 4 operation(s) for casedecisionautomation.
  name: AirMDR Case Decision Automation API
  slug: airmdr-casedecisionautomation-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Dashboard API from AirMDR — 20 operation(s) for dashboard.
  name: AirMDR Dashboard API
  slug: airmdr-dashboard-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Internal API from AirMDR — 8 operation(s) for internal.
  name: AirMDR Internal API
  slug: airmdr-internal-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The MitreTactics API from AirMDR — 1 operation(s) for mitretactics.
  name: AirMDR Mitre Tactics API
  slug: airmdr-mitretactics-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to manage organizations
  name: AirMDR Organization API
  slug: airmdr-organization-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to manage user password
  name: AirMDR Password API
  slug: airmdr-password-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to read system permissions
  name: AirMDR Permission API
  slug: airmdr-permission-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Ping API from AirMDR — 1 operation(s) for ping.
  name: AirMDR Ping API
  slug: airmdr-ping-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Query DSL API from AirMDR — 3 operation(s) for query dsl.
  name: AirMDR Query DSL API
  slug: airmdr-query-dsl-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Security Review API from AirMDR — 5 operation(s) for security review.
  name: AirMDR Security Review API
  slug: airmdr-security-review-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to manage sessions
  name: AirMDR Session API
  slug: airmdr-session-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to manage tokens
  name: AirMDR Token API
  slug: airmdr-token-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Trial API from AirMDR — 1 operation(s) for trial.
  name: AirMDR Trial API
  slug: airmdr-trial-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to manager users
  name: AirMDR User API
  slug: airmdr-user-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to manage user groups
  name: AirMDR User Group API
  slug: airmdr-user-group-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Webhooks API from AirMDR — 3 operation(s) for webhooks.
  name: AirMDR Webhooks API
  slug: airmdr-webhooks-api
artifact_total: 35
asyncapis:
- description: ''
  name: Airmdr Webhooks
  slug: airmdr-webhooks
common:
- group: other
  href: https://artifacts.apis.io/airmdr/capabilities/airmdr-capability-edges.yml
  title: AirMDR Business Capability Map
  type: CapabilityMap
  url: capabilities/airmdr-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/airmdr/security/airmdr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airmdr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airmdr/authentication/airmdr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airmdr-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://airmdr.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.airmdr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.airmdr.com/essentials/Landingpage
- group: docs
  title: ''
  type: APIReference
  url: https://docs.airmdr.com/api-reference/apilandingpage
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.airmdr.com/api-reference/apitoken
- group: company
  title: ''
  type: Blog
  url: https://airmdr.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://airmdr.com/blog/rss.xml
- group: company
  title: ''
  type: Newsroom
  url: https://airmdr.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://airmdr.com/about-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AirMDR
- group: commercial
  title: ''
  type: Pricing
  url: https://airmdr.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.airmdr.com/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airmdr.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://airmdr.com/contact-us
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.airmdr.com/changelog/changelog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airmdr/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AirMDR_Company
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC_qHwQAACG8K20-X3JaB-yA
- group: build
  href: https://artifacts.apis.io/airmdr/packages/airmdr-packages.yml
  title: ''
  type: Packages
  url: packages/airmdr-packages.yml
- group: agent
  href: https://artifacts.apis.io/airmdr/well-known/airmdr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airmdr-well-known.yml
- group: other
  href: https://artifacts.apis.io/airmdr/a2a/airmdr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/airmdr-a2a.yml
- group: agent
  href: https://artifacts.apis.io/airmdr/mcp/airmdr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/airmdr-mcp.yml
- group: build
  href: https://artifacts.apis.io/airmdr/mcp/airmdr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/airmdr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/airmdr/llms/airmdr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airmdr-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.airmdr.com/llms.txt
- group: other
  href: https://artifacts.apis.io/airmdr/overlays/airmdr-case-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airmdr-case-manager-overlay.yaml
- group: other
  href: https://artifacts.apis.io/airmdr/overlays/airmdr-user-management-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airmdr-user-management-service-overlay.yaml
- group: design
  href: https://artifacts.apis.io/airmdr/conformance/airmdr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airmdr-conformance.yml
- group: design
  href: https://artifacts.apis.io/airmdr/errors/airmdr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airmdr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airmdr/lifecycle/airmdr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airmdr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/airmdr/conventions/airmdr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airmdr-conventions.yml
- group: design
  href: https://artifacts.apis.io/airmdr/data-model/airmdr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airmdr-data-model.yml
- group: operate
  href: https://artifacts.apis.io/airmdr/changelog/airmdr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/airmdr-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/airmdr/plans/airmdr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airmdr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/airmdr/rate-limits/airmdr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airmdr-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/airmdr/asyncapi/airmdr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/airmdr-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/airmdr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/airmdr/regulatory/airmdr-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/airmdr-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/airmdr/privacy/airmdr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airmdr-privacy-policy.yml
created: '2026-09-19'
description: AirMDR is an AI-native managed detection and response (MDR) provider whose virtual security analyst, Darryl, automates alert triage, investigation and response across endpoint, cloud, SaaS, identity, email and network tools. The platform ingests alerts from 200+ integrations, runs automated or AI-generated investigation playbooks, and produces documented cases; it is sold as a full-service MDR for small security teams, an AI SOC platform for MSSPs and enterprise SOCs, and a free plan with 100 alert investigations. Programmatic access is a REST API on app.airmdr.com (Case Manager and User Management services, documented in Redoc), authenticated with an API token sent as a Session cookie, plus a webhook endpoint for pushing alerts into the platform.
finops:
- has_sources: true
  method: derived
  name: AirMDR Finops
  primary_unit: ''
  service_category: ''
  slug: airmdr-finops
  template: true
image: https://airmdr.com/hubfs/Favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.airmdr.com over streamable HTTP; 3 tools listed.
  name: AirMDR documentation MCP
  slug: airmdr-documentation-mcp
modified: '2026-09-19'
name: AirMDR
nav: Providers
network: true
overview: 'AirMDR publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Alert Catalog API, Alerts API, Alert Types API, and 20 more. Tagged areas include Security, Managed Detection and Response, Security Operations, Alert Triage, and Incident Response.


  The AirMDR catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AirMDR''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 35 more developer resources.'
plans:
- name: AirMDR Plans Pricing
  plan_count: 3
  slug: airmdr-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: AirMDR Rate Limits
  slug: airmdr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: AirMDR API Rules
  rule_count: 53
  severity_counts:
    error: 33
    hint: 0
    info: 5
    warn: 15
  slug: airmdr-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.11
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 52.2
    developer_ergonomics: 62.8
    discoverability: 83.3
    operational_transparency: 26.2
  previous_composite: 53.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/airmdr/airmdr-2026-10-11T093426.png
security:
- kind: authentication
  name: AirMDR Authentication
  slug: airmdr-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: AirMDR Domain Security
  slug: airmdr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: airmdr-api-token-lifecycle
  slug: airmdr-api-token-lifecycle
- name: airmdr-ingest-alert-and-track-investigation
  slug: airmdr-ingest-alert-and-track-investigation
- name: airmdr
  slug: airmdr-provider-skill
- name: airmdr-triage-and-close-case
  slug: airmdr-triage-and-close-case
slug: airmdr
tags:
- Security
- Managed Detection and Response
- Security Operations
- Alert Triage
- Incident Response
- AI Agents
- SOC Automation
- Threat Detection
- MCP
- A2A
website: https://airmdr.com/
---
