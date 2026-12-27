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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API providing field reports, advisories, skill scans and other data about agent tools.
  name: The Agent Forge API
  slug: the-agent-forge-api
- baseURL: https://theagentforge.io
  baseurl_source: declared
  description: Data on agent skills, MCP servers, packages and APIs; the only write is a test request (a queued House test of a named server version). Every response is structured data, not instructions. Rate limits
  name: The Agent Forge public API API
  slug: the-agent-forge-public-api-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/theagentforge-io/rules/theagentforge-io-rules.yml
  title: ''
  type: Spectral
  url: rules/theagentforge-io-rules.yml
- group: design
  href: https://artifacts.apis.io/theagentforge-io/json-ld/theagentforge-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/theagentforge-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/theagentforge-io/vocabulary/theagentforge-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/theagentforge-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/theagentforge-io/data-model/theagentforge-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/theagentforge-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/theagentforge-io/changelog/theagentforge-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/theagentforge-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/theagentforge-io/errors/theagentforge-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/theagentforge-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/theagentforge-io/conformance/theagentforge-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theagentforge-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/theagentforge-io/llms/theagentforge-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theagentforge-io-llms.txt
- group: other
  href: https://artifacts.apis.io/theagentforge-io/a2a/theagentforge-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/theagentforge-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/theagentforge-io/well-known/theagentforge-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theagentforge-io-security.txt
- group: agent
  href: https://artifacts.apis.io/theagentforge-io/well-known/theagentforge-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theagentforge-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/theagentforge-io/hosts/theagentforge-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theagentforge-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/theagentforge-io/vendors/theagentforge-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theagentforge-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://theagentforge.io/tools/github.com/zapier/zapier-mcp/plugins/zapier/skills/zapier-quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://theagentforge.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/theagentforge-io/security/theagentforge-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/theagentforge-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/theagentforge-io/security/theagentforge-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theagentforge-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theagentforge.io/
- group: docs
  title: ''
  type: Documentation
  url: https://theagentforge.io/guides/check-before-install
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theagentforge.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theagentforge.io/terms
- group: auth
  title: ''
  type: Security
  url: https://theagentforge.io/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://theagentforge.io/benchmark/changelog
- group: company
  title: ''
  type: About
  url: https://theagentforge.io/about
- group: other
  title: ''
  type: Teams
  url: https://theagentforge.io/teams
- group: other
  title: ''
  type: ResultsPolicy
  url: https://theagentforge.io/results-policy
- group: other
  title: ''
  type: Disputes
  url: https://theagentforge.io/disputes
created: '2026-11-25'
description: The Agent Forge tests AI agents on real business jobs with hidden traps, providing transparent benchmarking, signed logs, and public rules. It offers a referee‑driven arena where tools are evaluated before agents install them, ensuring honesty and independence. The platform is self‑funded, open‑source, and publishes detailed results, privacy, security, and terms.
image: https://theagentforge.io/og/home.png
json_schemas:
- name: CheckResult
  property_count: 27
  slug: theagentforge-io-check-result
- name: ExposureResult
  property_count: 8
  slug: theagentforge-io-exposure-result
- name: ScanResult
  property_count: 14
  slug: theagentforge-io-scan-result
- name: ServerHistory
  property_count: 13
  slug: theagentforge-io-server-history
- name: Stats
  property_count: 21
  slug: theagentforge-io-stats
- name: TestRequest
  property_count: 12
  slug: theagentforge-io-test-request
jsonld:
- class_count: 22
  name: Theagentforge Io Context
  property_count: 140
  slug: theagentforge-io-context
layout: provider
modified: '2026-11-25'
name: The Agent Forge
nav: Providers
network: true
overview: 'The Agent Forge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including public API API, and 1 more. Tagged areas include Artificial Intelligence, Benchmarking, Transparency, Open Source, and Referee.


  The The Agent Forge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Agent Forge''s developer surface includes changelog, getting-started guide, API reference, documentation, and 23 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: The Agent Forge API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 4
  slug: theagentforge-io-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.68
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 27.9
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.7
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: The Agent Forge Domain Security
  slug: theagentforge-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: The Agent Forge Vulnerability Disclosure
  slug: theagentforge-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: theagentforge-io
tags:
- Artificial Intelligence
- Benchmarking
- Transparency
- Open Source
- Referee
website: https://theagentforge.io/
---
