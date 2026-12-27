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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 18.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Project Nessie Agentic Access
  operation_count: 1
  slug: project-nessie-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.projectnessie.org
  baseurl_source: declared
  description: The Config API from Project Nessie — 1 operation(s) for config.
  name: Project Nessie Config API
  slug: project-nessie-config-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/project-nessie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/project-nessie/agentic-access/project-nessie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/project-nessie-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/project-nessie/rules/project-nessie-rules.yml
  title: ''
  type: Spectral
  url: rules/project-nessie-rules.yml
- group: operate
  href: https://artifacts.apis.io/project-nessie/changelog/project-nessie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/project-nessie-changelog.yml
- group: design
  href: https://artifacts.apis.io/project-nessie/errors/project-nessie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/project-nessie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/project-nessie/conformance/project-nessie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/project-nessie-conformance.yml
- group: other
  href: https://artifacts.apis.io/project-nessie/hosts/project-nessie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/project-nessie-hosts.yml
- group: other
  href: https://artifacts.apis.io/project-nessie/vendors/project-nessie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/project-nessie-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://projectnessie.org/nessie-0-101-3/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://projectnessie.org/releases/
- group: auth
  href: https://artifacts.apis.io/project-nessie/security/project-nessie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/project-nessie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://projectnessie.org
- group: docs
  title: ''
  type: Documentation
  url: https://projectnessie.org/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://projectnessie.org/develop/rest/
- group: start
  title: ''
  type: GettingStarted
  url: https://projectnessie.org/guides/try-nessie/
- group: company
  title: ''
  type: Blog
  url: https://projectnessie.org/blog/
- group: operate
  title: ''
  type: Community
  url: https://projectnessie.org/community/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/projectnessie/nessie
created: '2026-10-13'
description: Project Nessie is an open-source project providing a transactional catalog for data lakes, offering Git‑like semantics for versioned data. It enables users to manage and query data across multiple storage systems, supports branching, tagging, and merging of data states, and integrates with tools such as Apache Iceberg, Spark, Flink, and Hive. The project aims to simplify data governance, reproducibility, and collaboration in modern data engineering workflows, fostering a community-driven ecosystem with extensive documentation, guides, and community support.
layout: provider
modified: '2026-10-13'
name: Project Nessie
nav: Providers
network: true
overview: 'Project Nessie publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Config API. Tagged areas include Company, Open Source, Data Lake, Version Control, and Community.


  The Project Nessie catalog on APIs.io includes 1 Spectral governance ruleset.


  Project Nessie''s developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, and 13 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Project Nessie API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: project-nessie-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 28.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 32.0
    developer_ergonomics: 41.2
    discoverability: 62.5
    operational_transparency: 28.6
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/project-nessie/project-nessie-2026-11-03T141535.png
security:
- kind: domain-security
  name: Project Nessie Domain Security
  slug: project-nessie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: project-nessie
tags:
- Company
- Open Source
- Data Lake
- Version Control
- Community
website: https://projectnessie.org
---
