---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: ws://127.0.0.1:9222
  baseurl_source: declared
  description: Lightpanda's primary programmable interface. The browser runs as a CDP server (`lightpanda serve`) and exposes the Chrome DevTools Protocol over a WebSocket endpoint (default `ws://127.0.0.1:9222`). C
  name: Lightpanda CDP WebSocket Interface
  slug: lightpanda-cdp-websocket-interface
- baseURL: wss://cloud.lightpanda.io/ws
  baseurl_source: declared
  description: Managed, hosted CDP browser endpoints reached over secure WebSocket (e.g. `wss://euwest.cloud.lightpanda.io/ws`, `wss://uswest.cloud.lightpanda.io/ws`). Authentication is a `token` query-string parame
  name: Lightpanda Cloud
  slug: lightpanda-cloud
- description: The open-source command-line binary (AGPL-3.0, written in Zig). `lightpanda serve` starts the CDP-over-WebSocket server; `lightpanda fetch` retrieves and dumps a URL as HTML or markdown; `lightpanda a
  name: Lightpanda CLI / Binary
  slug: lightpanda-cli-binary
artifact_total: 10
asyncapis:
- description: AsyncAPI 2.6 description of Lightpanda's programmable interface. Lightpanda is a headless browser; it does **not** expose a REST API. Its interface is the **Chrome DevTools Protocol (CDP)**, a bidirec
  name: Lightpanda CDP over WebSocket
  slug: lightpanda-asyncapi
collections:
- collection_type: open
  name: Lightpanda
  slug: open-lightpanda
common:
- group: auth
  href: https://artifacts.apis.io/lightpanda/security/lightpanda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightpanda-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lightpanda-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lightpanda
- group: company
  title: ''
  type: Website
  url: https://lightpanda.io
- group: docs
  title: ''
  type: Documentation
  url: https://lightpanda.io/docs
- group: commercial
  href: https://artifacts.apis.io/lightpanda/plans/lightpanda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightpanda-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lightpanda/rate-limits/lightpanda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lightpanda-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lightpanda/finops/lightpanda-finops.yml
  title: ''
  type: FinOps
  url: finops/lightpanda-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://lightpanda.io/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lightpanda-io/agent-skill
created: '2026-06-20'
description: Lightpanda is an open-source headless browser built from scratch in Zig for AI agents and large-scale automation. It is not a REST API; its programmable interface is the Chrome DevTools Protocol (CDP) exposed over a WebSocket endpoint, making it a drop-in target for Puppeteer, Playwright, and chromedp clients. It ships as an open-source binary/CLI (AGPL-3.0) and as Lightpanda Cloud, a managed CDP browser service.
finops:
- has_sources: true
  method: generated
  name: Lightpanda Finops
  primary_unit: ''
  service_category: Web and Application Services
  slug: lightpanda-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lightpanda.png
layout: provider
modified: '2026-06-20'
name: Lightpanda
nav: Providers
network: true
overview: 'Lightpanda publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including CDP WebSocket Interface, Cloud, and 1 more. Tagged areas include Browser Automation, WebSocket, AI Agents, Web Scraping, and Real-Time.


  The Lightpanda catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lightpanda''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Lightpanda Plans Pricing
  plan_count: 2
  slug: lightpanda-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Lightpanda Rate Limits
  slug: lightpanda-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Lightpanda — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: lightpanda-asyncapi-spectral-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 26.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.2
  coverage:
    artifact_dirs: 14
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 44.8
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 24.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lightpanda/lightpanda-2026-06-20T184520.png
security:
- kind: domain-security
  name: Lightpanda Domain Security
  slug: lightpanda-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lightpanda
tags:
- Browser Automation
- WebSocket
- AI Agents
- Web Scraping
- Real-Time
- Chrome DevTools Protocol
website: https://lightpanda.io
---
