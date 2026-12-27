---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.pathwren.workers.dev
  baseurl_source: spec
  conformant_ops: 1
  description: The whole dataset in several shapes.
  name: AI Crawler Index Bulk API
  slug: pathwren-bulk-api
- baseURL: https://www.pathwren.workers.dev
  baseurl_source: spec
  conformant_ops: 57
  description: One record per crawler.
  name: AI Crawler Index Crawlers API
  slug: pathwren-crawlers-api
- baseURL: https://www.pathwren.workers.dev
  baseurl_source: spec
  conformant_ops: 0
  description: Operator-published prefixes, normalised.
  name: AI Crawler Index Ip Ranges API
  slug: pathwren-ip-ranges-api
- baseURL: https://www.pathwren.workers.dev
  baseurl_source: spec
  description: Ready-made robots.txt policy files.
  name: AI Crawler Index Robots API
  slug: pathwren-robots-api
- baseURL: https://www.pathwren.workers.dev
  baseurl_source: spec
  conformant_ops: 1
  description: Freshness of the upstream sources.
  name: AI Crawler Index Status API
  slug: pathwren-status-api
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/pathwren/rate-limits/pathwren-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pathwren-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pathwren.workers.dev/.well-known/x402
- group: other
  href: https://artifacts.apis.io/pathwren/overlays/pathwren-ai-crawler-index-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pathwren-ai-crawler-index-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://pathwren.workers.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pathwren.workers.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pathwren.workers.dev/api.html
- group: operate
  title: ''
  type: Support
  url: https://www.pathwren.workers.dev/about.html
- group: commercial
  title: ''
  type: License
  url: https://creativecommons.org/publicdomain/zero/1.0/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.pathwren.workers.dev/status.html
- group: operate
  href: https://artifacts.apis.io/pathwren/changelog/pathwren-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pathwren-changelog.yml
- group: agent
  href: https://artifacts.apis.io/pathwren/well-known/pathwren-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pathwren-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pathwren/well-known/pathwren-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pathwren-security.txt
- group: auth
  href: https://artifacts.apis.io/pathwren/security/pathwren-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pathwren-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pathwren/security/pathwren-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pathwren-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pathwren/security/pathwren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathwren-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pathwren/llms/pathwren-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pathwren-llms.txt
- group: agent
  href: https://artifacts.apis.io/pathwren/mcp/pathwren-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pathwren-mcp.yml
- group: other
  href: https://artifacts.apis.io/pathwren/a2a/pathwren-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pathwren-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pathwren/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/pathwren/packages/pathwren-packages.yml
  title: ''
  type: Packages
  url: packages/pathwren-packages.yml
- group: design
  href: https://artifacts.apis.io/pathwren/conformance/pathwren-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pathwren-conformance.yml
- group: design
  href: https://artifacts.apis.io/pathwren/lifecycle/pathwren-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pathwren-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/pathwren/plans/pathwren-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pathwren-plans-pricing.yml
created: '2026-08-31'
description: 'Every AI crawler on the web, what it is for, what blocking it costs you, and the IP ranges its operator publishes — as JSON, CSV, robots.txt and regex. 56 crawlers from 30 operators, 1887 IPv4 and 1056 IPv6 prefixes mirrored from 12 operator-published endpoints and refreshed every six hours. Read-only static files: no key, no signup, no rate limit, CORS open, CC0.'
finops:
- has_sources: true
  method: derived
  name: AI Crawler Index Finops
  primary_unit: ''
  service_category: ''
  slug: pathwren-finops
  template: true
image: https://www.pathwren.workers.dev/icon.png
json_schemas:
- name: Crawler
  property_count: 17
  slug: pathwren-crawler.schema
layout: provider
mcp_servers:
- description: Remote MCP server at www.pathwren.workers.dev over streamable HTTP; 9 tools listed.
  name: AI Crawler Index MCP Server
  slug: pathwren-mcp-yml
modified: '2026-09-16'
name: AI Crawler Index
nav: Providers
network: true
overview: 'AI Crawler Index publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Bulk API, Crawlers API, Ip Ranges API, and 2 more. Tagged areas include AI Crawlers, Web Crawlers, User Agents, Bot Detection, and GPTBot.


  The AI Crawler Index catalog on APIs.io includes 1 Spectral governance ruleset.


  AI Crawler Index''s developer surface includes pricing, documentation, support, changelog, and 19 more developer resources.'
plans:
- name: AI Crawler Index Plans Pricing
  plan_count: 1
  slug: pathwren-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: AI Crawler Index Rate Limits
  slug: pathwren-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: AI Crawler Index API Rules
  rule_count: 54
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 6
  slug: pathwren-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 13.3
      score: 24.6
      weight: 0.15
    base: 45.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.2
  coverage:
    artifact_dirs: 31
    catalog_earned: 49.9
    catalog_earned_first_party: 8.0
    catalog_gap: 65.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 51.7
    developer_ergonomics: 55.2
    discoverability: 76.7
    operational_transparency: 38.1
  previous_composite: 47.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pathwren/pathwren-2026-09-02T150912.png
security:
- kind: authentication
  name: AI Crawler Index Authentication
  slug: pathwren-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AI Crawler Index Domain Security
  slug: pathwren-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AI Crawler Index Vulnerability Disclosure
  slug: pathwren-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: build-robots-policy
  slug: pathwren-build-robots-policy
  url: https://artifacts.apis.io/pathwren/skills/pathwren-build-robots-policy.md
- name: identify-crawler
  slug: pathwren-identify-crawler
  url: https://artifacts.apis.io/pathwren/skills/pathwren-identify-crawler.md
- name: monitor-index-freshness
  slug: pathwren-monitor-index-freshness
  url: https://artifacts.apis.io/pathwren/skills/pathwren-monitor-index-freshness.md
- name: verify-crawler-ip
  slug: pathwren-verify-crawler-ip
  url: https://artifacts.apis.io/pathwren/skills/pathwren-verify-crawler-ip.md
slug: pathwren
tags:
- AI Crawlers
- Web Crawlers
- User Agents
- Bot Detection
- GPTBot
- Claude Bot
- crawler IP ranges
- llms.txt
- Open Data
- A2A
website: https://pathwren.workers.dev
---
