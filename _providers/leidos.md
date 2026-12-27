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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/leidos/security/leidos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leidos-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leidosinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leidos
- group: company
  title: ''
  type: Website
  url: https://www.leidos.com
- group: company
  title: ''
  type: Investor Relations
  url: https://investors.leidos.com
- group: company
  title: ''
  type: Blog
  url: https://www.leidos.com/insights
created: '2026-03-21'
description: 'Leidos, a Fortune 500 digital and mission innovator, delivers solutions at the intersection of national security, health, and critical infrastructure. With a global workforce of approximately 47,000, the company is executing its NorthStar 2030 strategy focused on five growth engines: space and maritime, energy infrastructure, digital modernization and cyber, mission software, and managed health. No public REST APIs or developer portal have been identified.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leidos.png
layout: provider
modified: '2026-04-28'
name: Leidos
nav: Providers
network: true
overview: 'Leidos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Defense IT, National Security, Digital Modernization, Cyber, and Mission Software.


  Leidos'' developer surface includes engineering blog and 5 more developer resources.'
press:
- date: ''
  title: Leidos Holdings, Inc. News and Press Releases
  url: https://www.prnewswire.com/news/leidos-holdings%2C-inc./
- date: ''
  title: Leidos, OpenAI deploying AI to transform federal operations
  url: https://investors.leidos.com/news-releases/news-release-details/leidos-openai-deploying-ai-transform-federal-operations
- date: ''
  title: News Releases
  url: https://investors.leidos.com/news-events/news-releases
- date: ''
  title: Leidos, Dropzone AI to accelerate federal agencies' cyber ...
  url: https://investors.leidos.com/news-releases/news-release-details/leidos-dropzone-ai-accelerate-federal-agencies-cyber-responses
- date: ''
  title: LDOS - Leidos Holdings Stock Price, News & Analysis
  url: https://www.stocktitan.net/overview/LDOS/
random_paper: 0
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.69
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 4.7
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
screenshot: https://apis.io/screenshots/leidos/leidos-2026-06-20T184415.png
security:
- kind: domain-security
  name: Leidos Domain Security
  slug: leidos-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leidos
tags:
- Defense IT
- National Security
- Digital Modernization
- Cyber
- Mission Software
- Fortune 500
website: https://www.leidos.com
---
