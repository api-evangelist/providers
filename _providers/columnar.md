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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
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
  score: 7.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://columnar.tech/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://columnar.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.columnar.tech/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.columnar.tech/dbc/getting_started/installation/
- group: company
  title: ''
  type: Blog
  url: https://columnar.tech/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/columnar-tech
- group: operate
  title: ''
  type: Support
  url: https://columnar.tech/interested/
- group: agent
  href: https://artifacts.apis.io/columnar/skills/_index.yml
  title: Columnar ADBC / dbc / databow Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/columnar/cli/columnar-cli.yml
  title: dbc and databow CLIs
  type: CLI
  url: cli/columnar-cli.yml
- group: build
  href: https://artifacts.apis.io/columnar/packages/columnar-packages.yml
  title: ''
  type: Packages
  url: packages/columnar-packages.yml
- group: agent
  href: https://artifacts.apis.io/columnar/llms/columnar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/columnar-llms.txt
- group: operate
  href: https://artifacts.apis.io/columnar/changelog/columnar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/columnar-changelog.yml
- group: auth
  href: https://artifacts.apis.io/columnar/security/columnar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/columnar-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/columnar-tech/
- group: other
  title: ''
  type: X
  url: https://x.com/columnar_tech
- group: company
  title: ''
  type: Bluesky
  url: https://bsky.app/profile/columnar.tech
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/columnar-tech/skills
created: '2026-07-17'
description: Columnar is a data-infrastructure company advancing open standards for database connectivity. It builds and maintains tooling around ADBC (Apache Arrow Database Connectivity), including dbc — a cross-platform command-line package manager that installs and manages ADBC drivers across macOS, Linux, and Windows and eight programming languages — and databow, a command-line SQL query tool over ADBC. Columnar also ships the DuckDB ADBC community extension and publishes Agent Skills so AI agents can connect to and query databases through ADBC. The company was surfaced as a portfolio company of Bessemer Venture Partners and is built on the Apache Arrow open-source ecosystem.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/columnar.png
layout: provider
modified: '2026-10-06'
name: Columnar
nav: Providers
network: true
overview: 'Columnar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, ADBC, Apache Arrow, and Database Connectivity.


  Columnar''s developer surface includes documentation, getting-started guide, engineering blog, support, CLI, changelog, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 16.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.08
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 15.1
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/columnar/columnar-2026-07-25T210101.png
security:
- kind: domain-security
  name: Columnar Domain Security
  slug: columnar-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: adbc
  slug: columnar-adbc
  url: https://artifacts.apis.io/columnar/skills/columnar-adbc.md
- name: databow
  slug: columnar-databow
  url: https://artifacts.apis.io/columnar/skills/columnar-databow.md
- name: dbc
  slug: columnar-dbc
  url: https://artifacts.apis.io/columnar/skills/columnar-dbc.md
- name: duckdb-adbc
  slug: columnar-duckdb-adbc
  url: https://artifacts.apis.io/columnar/skills/columnar-duckdb-adbc.md
slug: columnar
tags:
- Company
- Data
- ADBC
- Apache Arrow
- Database Connectivity
- Drivers
- CLI
- DuckDB
- Open Source
- Agent Skills
website: https://columnar.tech/
---
