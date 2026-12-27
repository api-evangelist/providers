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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 71.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 1
  name: Rankability Agentic Access
  operation_count: 157
  slug: rankability-com-agentic-access
  summary_line: 157 operations · 61 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Saved backlink profile evidence for a client, and explicit refreshes.
  name: Rankability Backlink profile API
  slug: rankability-com-backlink-profile-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: 'Client campaign records: context, log entries, snapshots and attached documents.'
  name: Rankability Campaigns API
  slug: rankability-com-campaigns-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: 'Client workspaces: identity, settings, integrations and Search Console data.'
  name: Rankability Clients API
  slug: rankability-com-clients-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Signed webhooks for completed Tracker scans, Researcher jobs, and Page, Site, and connected GBP audits.
  name: Rankability Completion events API
  slug: rankability-com-completion-events-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: SEO content jobs in auto, stepped or Autopilot mode, plus entity research.
  name: Rankability Copywriter API
  slug: rankability-com-copywriter-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Scrape single pages, crawl sites within bounds and extract structured data.
  name: Rankability Crawler API
  slug: rankability-com-crawler-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Run connected Google Business Profile audits and read saved reports.
  name: Rankability GBP Auditor API
  slug: rankability-com-gbp-auditor-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: One status contract for asynchronous jobs, artifact inventory and exports.
  name: Rankability Jobs and exports API
  slug: rankability-com-jobs-and-exports-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Rankability Help Center content for grounding agents.
  name: Rankability Knowledge Base API
  slug: rankability-com-knowledge-base-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: A client's Knowledge sources used for content and Serena grounding.
  name: Rankability Knowledge sources API
  slug: rankability-com-knowledge-sources-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: The mcp API from Rankability — 1 operation(s) for mcp.
  name: Rankability MCP API
  slug: rankability-com-mcp-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Durable page optimization runs scored against SERP competitors.
  name: Rankability Optimize API
  slug: rankability-com-optimize-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Single-page and batch AEO/SEO page audits.
  name: Rankability Page Auditor API
  slug: rankability-com-page-auditor-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: AI visibility reports for prospects.
  name: Rankability Prospect scans API
  slug: rankability-com-prospect-scans-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Opportunity discovery and saved outreach lists.
  name: Rankability Prospector API
  slug: rankability-com-prospector-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: 'AI and organic rank tracking: projects, scans, results, trends and visibility.'
  name: Rankability Reporter API
  slug: rankability-com-reporter-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Keyword research jobs and saved Researcher projects.
  name: Rankability Researcher API
  slug: rankability-com-researcher-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Recurring Routine state and confirmed, draft-only CMS delivery.
  name: Rankability Routines and publishing API
  slug: rankability-com-routines-and-publishing-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Saved Batch URL Analyzer runs.
  name: Rankability Saved audit artifacts API
  slug: rankability-com-saved-audit-artifacts-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Live queries across Google and AI platforms.
  name: Rankability Search Intelligence API
  slug: rankability-com-search-intelligence-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: SEO Research jobs and usage.
  name: Rankability SEO Research API
  slug: rankability-com-seo-research-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Read-only consultation with Serena, Rankability's AI SEO director.
  name: Rankability Serena API
  slug: rankability-com-serena-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: Full-site crawls with page-level issues.
  name: Rankability Site Auditor API
  slug: rankability-com-site-auditor-api
- baseURL: https://app.rankability.com
  baseurl_source: declared
  description: The active metering contract, limits, usage events and estimates.
  name: Rankability Usage API
  slug: rankability-com-usage-api
artifact_total: 40
asyncapis:
- description: ''
  name: Rankability Com Webhooks
  slug: rankability-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/rankability-com/capabilities/rankability-com-capability-edges.yml
  title: Rankability Business Capability Map
  type: CapabilityMap
  url: capabilities/rankability-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rankability-com/agentic-access/rankability-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rankability-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rankability-com/plans/rankability-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rankability-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rankability-com/rules/rankability-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rankability-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rankability-com/json-ld/rankability-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rankability-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rankability-com/vocabulary/rankability-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rankability-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rankability-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rankability-com/asyncapi/rankability-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rankability-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rankability-com/data-model/rankability-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rankability-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rankability-com/changelog/rankability-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rankability-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/rankability-com/conventions/rankability-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rankability-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/rankability-com/conventions/rankability-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rankability-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.rankability.com/trust/
- group: auth
  href: https://artifacts.apis.io/rankability-com/authentication/rankability-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rankability-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/rankability-com/errors/rankability-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rankability-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rankability-com/conformance/rankability-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rankability-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rankability-com/llms/rankability-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rankability-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rankability-com/mcp/rankability-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rankability-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rankability-com/well-known/rankability-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rankability-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rankability-com/hosts/rankability-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rankability-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rankability-com/vendors/rankability-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rankability-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.rankability.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.rankability.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://platform.rankability.com/sign-up
- group: auth
  href: https://artifacts.apis.io/rankability-com/scopes/rankability-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rankability-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/rankability-com/security/rankability-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rankability-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rankability-com/security/rankability-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankability-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rankability.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.rankability.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.rankability.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.rankability.com/getting-started/what-is-rankability.html
- group: company
  title: ''
  type: Blog
  url: https://www.rankability.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rankability.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rankability.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rankability.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://help.rankability.com/
created: '2026-11-22'
description: Rankability is an AI‑driven search marketing company that helps businesses improve their online visibility by optimizing content for AI‑powered search results. Their platform offers tools for research, creation, optimization, auditing, promotion, tracking, and automation, serving marketing teams, agencies, and small businesses. Rankability provides consulting, training, and a suite of SEO services to boost authority and rankings across search engines.
image: https://www.rankability.com/assets/rankability-og-image.png
jsonld:
- class_count: 1
  name: Rankability Com Context
  property_count: 1
  slug: rankability-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at help.rankability.com.
  name: Rankability MCP Server
  slug: rankability-com-mcp-yml
modified: '2026-11-22'
name: Rankability
nav: Providers
network: true
overview: 'Rankability publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Backlink profile API, Campaigns API, Clients API, and 21 more. Tagged areas include AI Search, SEO, Marketing Platform, Agency Services, and Analytics.


  The Rankability catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rankability''s developer surface includes changelog, authentication, signup flow, documentation, API reference, getting-started guide, engineering blog, and 29 more developer resources.'
plans:
- name: Rankability Plans Pricing
  plan_count: 4
  slug: rankability-com-plans-pricing
- name: Rankability Plans
  plan_count: 3
  slug: rankability-com-plans
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Rankability API Rules
  rule_count: 75
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 9
  slug: rankability-com-rules
scopes:
- name: Rankability Scopes
  scope_count: 38
  slug: rankability-com-scopes
  summary_line: 38 scopes · authorizationCode
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 53.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.03
  coverage:
    artifact_dirs: 27
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Rankability Authentication
  slug: rankability-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rankability Domain Security
  slug: rankability-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rankability Trust Center
  slug: rankability-com-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 5
skills:
- name: rankability-com-create-and-retrieve-client
  slug: rankability-com-create-and-retrieve-client
  url: https://artifacts.apis.io/rankability-com/skills/rankability-com-create-and-retrieve-client.md
- name: rankability-com-create-and-scan-reporter-project
  slug: rankability-com-create-and-scan-reporter-project
  url: https://artifacts.apis.io/rankability-com/skills/rankability-com-create-and-scan-reporter-project.md
- name: rankability-com-create-campaign-with-document
  slug: rankability-com-create-campaign-with-document
  url: https://artifacts.apis.io/rankability-com/skills/rankability-com-create-campaign-with-document.md
- name: rankability-com-fetch-job-results
  slug: rankability-com-fetch-job-results
  url: https://artifacts.apis.io/rankability-com/skills/rankability-com-fetch-job-results.md
- name: rankability-com-prospector-search-and-save
  slug: rankability-com-prospector-search-and-save
  url: https://artifacts.apis.io/rankability-com/skills/rankability-com-prospector-search-and-save.md
slug: rankability-com
tags:
- AI Search
- SEO
- Marketing Platform
- Agency Services
- Analytics
- Automation
website: https://rankability.com/
---
