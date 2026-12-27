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
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Zenysis/Harmony/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Zenysis/Harmony/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/Zenysis/Harmony/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.zenysis.com
- group: company
  title: ''
  type: About
  url: https://www.zenysis.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Zenysis/Harmony/wiki
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zenysis
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Zenysis/Harmony
- group: company
  title: ''
  type: Blog
  url: https://www.zenysis.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.zenysis.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.zenysis.com/demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zenysis.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/zenysis/security/zenysis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenysis-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zenysis/llms/zenysis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenysis-llms.txt
- group: other
  href: https://artifacts.apis.io/zenysis/privacy/zenysis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zenysis-privacy-policy.yml
created: '2026-07-17'
description: Zenysis is a health intelligence infrastructure company that helps governments and organizations across low- and middle-income countries turn fragmented, messy health data into actionable insight. Its flagship Harmony Analytics Platform is open source (AGPL-3.0) and transforms, cleans, enriches, and integrates data from many disparate sources for analysis, visualization, and decision support. Zenysis powers national health information systems, disease surveillance, and program monitoring. There is no public hosted API product; Harmony is self-hosted and exposes its own REST (Flask-Potion) and GraphQL interfaces on a per-deployment basis. This repo was surfaced as a portfolio company of 500 Global and enriched from the company's public web and GitHub presence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenysis.png
layout: provider
modified: '2026-07-21'
name: Zenysis
nav: Providers
network: true
overview: 'Zenysis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Health Intelligence, Data Integration, and Analytics.


  Zenysis'' developer surface includes documentation, engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    - against: base
      contribution: 0.61
      facet: open_source
      score: 15.0
      weight: 0.1
    base: 8.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 15.0
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zenysis/zenysis-2026-09-02T171626.png
security:
- kind: domain-security
  name: Zenysis Domain Security
  slug: zenysis-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: zenysis
tags:
- Company
- Health
- Health Intelligence
- Data Integration
- Analytics
- Data Harmonization
- Global Development
- Open Source
website: https://www.zenysis.com
---
