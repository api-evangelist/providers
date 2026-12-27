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
    agent_skills: documented
    agentic_access: derived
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
  score: 2.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: OSV Agentic Access
  operation_count: 2
  slug: osv-dev-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: Public API for querying open source vulnerabilities.
  name: OSV API
  slug: osv-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/osv-dev/agentic-access/osv-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/osv-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/osv-dev/rules/osv-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/osv-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/osv-dev/vocabulary/osv-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/osv-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/osv-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/osv-dev/conformance/osv-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osv-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/osv-dev/hosts/osv-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/osv-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/osv-dev/packages/osv-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/osv-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/osv-dev/packages/osv-dev-packages.yml
  title: ''
  type: Packages
  url: packages/osv-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/osv-dev/security/osv-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osv-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osv.dev/
created: '2026-11-16'
description: OSV provides an open, precise, and distributed vulnerability database for open source software. It aggregates vulnerability data from multiple sources, offers a machine‑readable OSV schema, and supplies a public API for querying vulnerabilities by package version or commit hash. The service also includes tools such as OSV‑Scanner for scanning projects and integrates with various ecosystems like PyPI, npm, Maven, and more.
layout: provider
modified: '2026-11-16'
name: OSV
nav: Providers
network: true
overview: 'OSV is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Vulnerability Database, Open Source, Scanner, Remediation, and CI/CD.


  The OSV catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: OSV API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: osv-dev-rules
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 10.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 8.7
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 9.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OSV Domain Security
  slug: osv-dev-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: query
  slug: osv-dev-query
  url: https://artifacts.apis.io/osv-dev/skills/osv-dev-query.md
slug: osv-dev
tags:
- Vulnerability Database
- Open Source
- Scanner
- Remediation
- CI/CD
- Container Scanning
website: https://osv.dev/
---
