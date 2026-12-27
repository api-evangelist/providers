---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.crawlhub.ai
  baseurl_source: declared
  description: One endpoint for the Web Scraping API and the SERP API, plus status and result downloads for asynchronous jobs. Authentication is HTTP Basic. The contract was generated from the documentation by API E
  name: Crawlhub API
  slug: crawlhub-ai-api
artifact_total: 14
asyncapis:
- description: ''
  name: Crawlhub Ai Webhooks
  slug: crawlhub-ai-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/crawlhub-ai/rate-limits/crawlhub-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crawlhub-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/asyncapi/crawlhub-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/crawlhub-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/conventions/crawlhub-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crawlhub-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/lifecycle/crawlhub-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crawlhub-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/errors/crawlhub-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/crawlhub-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/errors/crawlhub-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crawlhub-ai-problem-types.yml
- group: build
  href: https://artifacts.apis.io/crawlhub-ai/mcp/crawlhub-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/crawlhub-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crawlhub-ai/mcp/crawlhub-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crawlhub-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/crawlhub-ai/integrations/crawlhub-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/crawlhub-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/crawlhub-ai/capabilities/crawlhub-ai-capability-edges.yml
  title: Crawlhub Business Capability Map
  type: X-CapabilityMap
  url: capabilities/crawlhub-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/crawlhub-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/crawlhub-ai/plans/crawlhub-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawlhub-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/rules/crawlhub-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/crawlhub-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/json-ld/crawlhub-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crawlhub-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/vocabulary/crawlhub-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crawlhub-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/data-model/crawlhub-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crawlhub-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/crawlhub-ai/changelog/crawlhub-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crawlhub-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/crawlhub-ai/authentication/crawlhub-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crawlhub-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/crawlhub-ai/conformance/crawlhub-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crawlhub-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crawlhub-ai/llms/crawlhub-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crawlhub-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/crawlhub-ai/hosts/crawlhub-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/crawlhub-ai-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://crawlhub.ai/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crawlhub.ai/legal/privacy/
- group: start
  title: ''
  type: Login
  url: https://crawlhub.ai/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://crawlhub.ai/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://crawlhub.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.crawlhub.ai/getting-started/account/
- group: auth
  href: https://artifacts.apis.io/crawlhub-ai/security/crawlhub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawlhub-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crawlhub.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developers.crawlhub.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.crawlhub.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.crawlhub.ai/products/web-scraping-api/
- group: start
  title: ''
  type: SignUp
  url: https://crawlhub.ai/start/
- group: commercial
  title: ''
  type: Pricing
  url: https://crawlhub.ai/pricing/residential-proxies/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crawlhub.ai/legal/crawlhub-general-conditions/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://crawlhub.ai/legal/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://crawlhub.ai/legal/crawlhub-data-processing-agreement/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://crawlhub.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-09'
description: Crawlhub is a web data platform. It sells residential, ISP and datacenter proxies, a Web Scraping API that returns the HTML of any public page, and a SERP API that returns Google Search results, ads and AI Overviews as JSON or HTML. The APIs use HTTP Basic authentication and offer realtime requests, asynchronous jobs, batches and callbacks. Usage is paid from one prepaid wallet. Residential proxies are priced by GB, ISP and datacenter proxies by IP, and the APIs by successful requests.
image: https://crawlhub.ai/images/og-crawlhub-v1.png
json_schemas:
- name: Job
  property_count: 3
  slug: crawlhub-ai-job
- name: SerpQuery
  property_count: 13
  slug: crawlhub-ai-serp-query
- name: SerpResponse
  property_count: 1
  slug: crawlhub-ai-serp-response
- name: WebScrapingQuery
  property_count: 10
  slug: crawlhub-ai-web-scraping-query
jsonld:
- class_count: 11
  name: Crawlhub Ai Context
  property_count: 45
  slug: crawlhub-ai-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 1 tool listed.
  name: Crawlhub MCP Server
  slug: crawlhub-ai-mcp-yml
modified: '2026-12-24'
name: Crawlhub
nav: Providers
network: true
overview: 'Crawlhub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Proxies, Web Scraping, and Search.


  The Crawlhub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Crawlhub''s developer surface includes changelog, authentication, support, engineering blog, getting-started guide, documentation, API reference, and 30 more developer resources.'
plans:
- name: Crawlhub Plans Pricing
  plan_count: 20
  slug: crawlhub-ai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Crawlhub Rate Limits
  slug: crawlhub-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Crawlhub API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: crawlhub-ai-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    base: 50.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.6
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.7
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 36.6
    developer_ergonomics: 57.6
    discoverability: 71.7
    operational_transparency: 50.0
  previous_composite: 37.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Crawlhub Authentication
  slug: crawlhub-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Crawlhub Domain Security
  slug: crawlhub-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: serp-query
  slug: serp-query-skill
  url: https://artifacts.apis.io/crawlhub-ai/skills/serp-query-skill.md
slug: crawlhub-ai
tags:
- Company
- Data
- Proxies
- Web Scraping
- Search
- SERP
website: https://crawlhub.ai
---
