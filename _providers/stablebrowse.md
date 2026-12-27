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
  type: Blog
  url: https://stablebrowse.ai/blog
- group: auth
  href: https://artifacts.apis.io/stablebrowse/security/stablebrowse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stablebrowse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stablebrowse.ai/
created: '2026-07-17'
description: StableBrowse is a San Francisco startup (Y Combinator, Spring 2026) building browser infrastructure and real-world data pipelines for AI agents and AI labs. Its platform transforms dynamic websites into structured knowledge and execution graphs so agents can reliably complete web-based tasks — form filling, data extraction, authentication flows, and website change detection — without relearning workflows on every run, and it sources, labels, and enriches hard-to-find long-tail, gated, and ephemeral web data until it is worth training on. StableBrowse markets performance gains including large reductions in token usage, faster workflow execution, and high task success rates across use cases such as price monitoring, loan applications, CRM updates, travel booking, and navigation of legacy enterprise systems. The company was founded by Jay Mehta, Deepit Shah, and Somansh Shah (all formerly of Amazon). As of this profile the public site is a marketing landing page with no published
  API, developer documentation, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stablebrowse.png
layout: provider
modified: '2026-10-06'
name: StableBrowse
nav: Providers
network: true
overview: 'StableBrowse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Browser Infrastructure, Browser Automation, and Data Labeling.


  StableBrowse''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stablebrowse/stablebrowse-2026-09-02T160654.png
security:
- kind: domain-security
  name: StableBrowse Domain Security
  slug: stablebrowse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stablebrowse
tags:
- Company
- AI Agents
- Browser Infrastructure
- Browser Automation
- Data Labeling
- Training Data
- Web Scraping
- Y Combinator
website: https://stablebrowse.ai/
---
