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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://plg-api.preciser.io/v1
  baseurl_source: declared
  description: The Chart Data API from Preciser — 1 operation(s) for chart data.
  name: Preciser Chart Data API
  slug: preciser-chart-data-api
- baseURL: https://plg-api.preciser.io/v1
  baseurl_source: declared
  description: The Opp Team Data API from Preciser — 1 operation(s) for opp team data.
  name: Preciser Opp Team Data API
  slug: preciser-opp-team-data-api
artifact_total: 6
collections:
- collection_type: open
  name: Preciser Chart Data API
  slug: open-preciser-chart-data-api
- collection_type: open
  name: Preciser Chart Data Opp Team Data API
  slug: open-preciser-opp-team-data-api
common:
- group: company
  title: ''
  type: Website
  url: https://preciser.io
- group: docs
  title: ''
  type: APIReference
  url: https://api.preciser.io/
- group: company
  title: ''
  type: Blog
  url: https://preciser.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.preciser.io
- group: start
  title: ''
  type: Login
  url: https://app.preciser.io
- group: operate
  title: ''
  type: Support
  url: https://preciser.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://preciser.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://preciser.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/preciserai/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/preciserai
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/precisersports/
- group: docs
  href: https://artifacts.apis.io/preciser/openapi/_original/preciser-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/preciser-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/preciser/overlays/preciser-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/preciser-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/preciser/mcp/preciser-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/preciser-mcp.yml
- group: agent
  href: https://artifacts.apis.io/preciser/llms/preciser-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/preciser-llms.txt
- group: design
  href: https://artifacts.apis.io/preciser/conformance/preciser-conformance.yml
  title: ''
  type: Conformance
  url: conformance/preciser-conformance.yml
- group: design
  href: https://artifacts.apis.io/preciser/data-model/preciser-data-model.yml
  title: ''
  type: DataModel
  url: data-model/preciser-data-model.yml
- group: auth
  href: https://artifacts.apis.io/preciser/security/preciser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preciser-domain-security.yml
- group: other
  href: https://artifacts.apis.io/preciser/privacy/preciser-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/preciser-privacy-policy.yml
created: '2026-07-17'
description: Preciser is an AI and computer-vision sports analytics platform that automatically converts basketball and baseball game footage into statistics, trends, and player insights, removing the traditionally manual work of video tagging. Its three-part product covers Capture (InstaStats converts video to stats), Analyze (a Data Management System that generates statistics and insights), and Monetize (APIs that expose live stats feeds and widgets). The Preciser API advertises game chart-data and opponent-team-data endpoints under https://plg-api.preciser.io/v1. The company reports roughly 85% average accuracy, a two-hour average turnaround per game, and 10x faster analysis than manual tagging. Preciser is backed by 500 Global and the NVIDIA Inception Program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/preciser.png
layout: provider
modified: '2026-07-20'
name: Preciser
nav: Providers
network: true
overview: 'Preciser publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Chart Data API and Opp Team Data API. Tagged areas include Company, Sports, Sports Analytics, Computer Vision, and Artificial Intelligence.


  The Preciser catalog on APIs.io includes 1 Spectral governance ruleset.


  Preciser''s developer surface includes API reference, engineering blog, signup flow, support, and 15 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Preciser API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: preciser-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 23.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.73
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 21.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/preciser/preciser-2026-09-02T151907.png
security:
- kind: domain-security
  name: Preciser Domain Security
  slug: preciser-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: preciser
tags:
- Company
- Sports
- Sports Analytics
- Computer Vision
- Artificial Intelligence
- Video Analysis
- Statistics
- Basketball
- Baseball
- Data
website: https://preciser.io
---
