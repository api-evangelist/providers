---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://altair.com/altair-rapidminer'', ''status'': 307, ''note'': ''declared website redirects to https://www.siemens.com/en-us/products/rapidminer/ — a different registrable domain (altair.com -> siemens.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/rapidminer/python-rapidminer/issues
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/rapidminer/python-rapidminer/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://altair.com/altair-rapidminer
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rapidminer.com/latest/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rapidminer.com/latest/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rapidminer
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/rapidminer/python-rapidminer
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/rapidminer/python-rapidminer/blob/master/CHANGES.md
- group: build
  href: https://artifacts.apis.io/rapidminer/packages/rapidminer-packages.yml
  title: ''
  type: Packages
  url: packages/rapidminer-packages.yml
- group: build
  href: https://artifacts.apis.io/rapidminer/packages/rapidminer-packages.yml
  title: ''
  type: SDKs
  url: packages/rapidminer-packages.yml
- group: operate
  href: https://artifacts.apis.io/rapidminer/changelog/rapidminer-changelog.yml
  title: Python package changelog (artifact)
  type: ChangeLog
  url: changelog/rapidminer-changelog.yml
- group: auth
  href: https://artifacts.apis.io/rapidminer/authentication/rapidminer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rapidminer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rapidminer/security/rapidminer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapidminer-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rapidminer/llms/rapidminer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rapidminer-llms.txt
created: '2026-07-17'
description: RapidMiner (now Altair RapidMiner / Altair AI) is a data science and machine learning platform that unites data preparation, machine learning, and predictive model deployment in a visual, low-code environment. The developer surface is centered on the official `rapidminer` Python package for interacting with Altair AI Studio and Altair AI Hub — reading and writing data, running and scheduling processes, managing git-based versioned projects and connections, and calling deployed Web API and Scoring endpoints — plus a Java/Python extension SDK for building custom operators. AI Hub authenticates via OAuth (offline token against a Keycloak-style authentication server). The company was surfaced as a portfolio company of Earlybird; RapidMiner was acquired by Altair, now part of Siemens.
image: https://avatars.githubusercontent.com/u/4490278?v=4
layout: provider
modified: '2026-07-20'
name: Rapidminer
nav: Providers
network: true
overview: 'Rapidminer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Data Science, and Predictive Analytics.


  Rapidminer''s developer surface includes documentation, changelog, authentication, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    - against: base
      contribution: -1.55
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 15.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 0.0
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rapidminer/rapidminer-2026-09-02T152855.png
security:
- kind: authentication
  name: Rapidminer Authentication
  slug: rapidminer-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Rapidminer Domain Security
  slug: rapidminer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rapidminer
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Data Science
- Predictive Analytics
- Data Preparation
- Model Deployment
- Analytics
website: https://altair.com/altair-rapidminer
---
