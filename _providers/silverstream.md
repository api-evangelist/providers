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
  band: human-only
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.silverstream.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.silverstream.ai/blog-news
- group: operate
  title: ''
  type: Support
  url: https://www.silverstream.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.silverstream.ai/terms-condition
- group: auth
  href: https://artifacts.apis.io/silverstream/security/silverstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silverstream-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/silverstream/terms/silverstream-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/silverstream-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/silverstream/eligibility/silverstream-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/silverstream-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/silverstream/data-license/silverstream-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/silverstream-data-license.yml
created: '2026-07-17'
description: Silverstream AI builds infrastructure for autonomous AI agents, focused on making web-browsing and enterprise-workflow agents reliable enough for real-world, production use. Its work includes Silverstream Bench (a platform for storing, reviewing, and sharing Claude Code sessions), the open Pasta-1T dataset of web trajectories for training browser agents, and benchmark results such as 94% accuracy (2-sigma reliability) on ServiceNow tasks. The company emerged from stealth in March 2025 with a $1.2M pre-seed round. As of this profile it publishes a marketing site and product pages but no public API, developer documentation, SDK, or OpenAPI surface, so most API-facing enrichment is not applicable.
image: https://cdn.prod.website-files.com/66513634b17c0a6bb2487848/672033c7ed1cd99f73a43386_silverstream_logo_light.png
layout: provider
modified: '2026-07-21'
name: SilverStream
nav: Providers
network: true
overview: 'SilverStream is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Artificial Intelligence, AI Agents, and Autonomous Agents.


  SilverStream''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silverstream/silverstream-2026-09-02T155516.png
security:
- kind: domain-security
  name: SilverStream Domain Security
  slug: silverstream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: silverstream
tags:
- Company
- B2B
- Artificial Intelligence
- AI Agents
- Autonomous Agents
- Browser Automation
- Agent Infrastructure
- Developer Tools
website: https://www.silverstream.ai/
---
