---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://screenshotapi.to
  baseurl_source: spec
  conformant_ops: 1
  description: Capture URLs or HTML as images or PDFs.
  name: ScreenshotAPI Screenshots API
  slug: screenshotapi-to-screenshots-api
artifact_total: 4
collections:
- collection_type: open
  name: Screenshot Screenshots API
  slug: open-screenshotapi-to-screenshots-api
common:
- group: auth
  href: https://artifacts.apis.io/screenshotapi-to/security/screenshotapi-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenshotapi-to-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://screenshotapi.to/blog
- group: company
  title: ''
  type: Website
  url: https://screenshotapi.to
created: '2026-08-02'
description: 'ScreenshotAPI (screenshotapi.to) is a hosted screenshot and PDF capture API — send a URL or raw HTML, get back a PNG, JPEG, WebP or PDF without running browser infrastructure. The contract is deliberately small: one screenshot resource answering both GET and POST, plus a health check. What sets it apart from its size is the agent-readable surface around it — an llms.txt on the root, a 302KB llms-full.txt, a separate docs llms.txt, an agent install guide, a dedicated AI-agents page, and per-page markdown by appending .md to any /docs/ URL. An MCP server exists but runs locally over stdio and is not yet published to npm, so it is described here rather than advertised as a hosted endpoint. Not to be confused with ScreenshotAPI.net, a different company in the same category — see the screenshotapi-net entry.'
layout: provider
modified: '2026-10-06'
name: ScreenshotAPI
nav: Providers
network: true
overview: 'ScreenshotAPI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Screenshots API. Tagged areas include Screenshots, Website Screenshots, URL to Image, URL to PDF, and HTML to Image.


  The ScreenshotAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  ScreenshotAPI''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: ScreenshotAPI API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: screenshotapi-to-rules
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 13.6
    contract_quality: 59.8
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 23.9
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/screenshotapi-to/screenshotapi-to-2026-09-02T154610.png
security:
- kind: domain-security
  name: ScreenshotAPI Domain Security
  slug: screenshotapi-to-domain-security
  summary_line: TLSv1.3 · HSTS
slug: screenshotapi-to
tags:
- Screenshots
- Website Screenshots
- URL to Image
- URL to PDF
- HTML to Image
- Developer Tools
- Browser Automation
- Visual Testing
- Agent-readable
website: https://screenshotapi.to
---
