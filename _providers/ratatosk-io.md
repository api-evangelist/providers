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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read‑only public REST API providing release summaries, project lists, and upgrade information as JSON. No authentication required. Rate limit 1200 requests/min per IP.
  name: Ratatosk REST API
  slug: ratatosk-rest-api
- baseURL: https://ratatosk.io
  baseurl_source: declared
  description: ratatosk.io API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: ratatosk.io API
  slug: ratatosk-io-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/ratatosk-io/rules/ratatosk-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ratatosk-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ratatosk-io/json-ld/ratatosk-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ratatosk-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ratatosk-io/vocabulary/ratatosk-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ratatosk-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ratatosk-io/data-model/ratatosk-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ratatosk-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ratatosk-io/changelog/ratatosk-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ratatosk-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ratatosk-io/conformance/ratatosk-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ratatosk-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ratatosk-io/llms/ratatosk-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ratatosk-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ratatosk-io/mcp/ratatosk-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ratatosk-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ratatosk-io/well-known/ratatosk-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ratatosk-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ratatosk-io/hosts/ratatosk-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ratatosk-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ratatosk-io/vendors/ratatosk-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ratatosk-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ratatosk.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ratatosk.io/privacy
- group: start
  title: ''
  type: Login
  url: https://ratatosk.io/en/login
- group: docs
  title: ''
  type: Documentation
  url: https://ratatosk.io/en/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://ratatosk.io/en/releases/cni/v1.3.1
- group: auth
  href: https://artifacts.apis.io/ratatosk-io/security/ratatosk-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ratatosk-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ratatosk.io/
created: '2026-12-24'
description: Ratatosk.io is a CNCF‑affiliated service that aggregates and publishes release notes, change logs, and alerts for CNCF projects. It provides a web portal and API where users can follow projects, receive email notifications, and access RSS feeds. The platform stores minimal personal data for sign‑in via GitHub or Google, and respects privacy with clear retention policies. It aims to keep developers informed about security fixes, enhancements, and deprecations across the cloud‑native ecosystem.
image: https://ratatosk.io/en/opengraph-image?7c0ddc92fb18e84a
json_schemas:
- name: GetV2UpgradeEtcdResponse
  property_count: 2
  slug: ratatosk-io-get-v2-upgrade-etcd-response
- name: PostMcpRequest
  property_count: 9
  slug: ratatosk-io-post-mcp-request
- name: PostMcpResponse
  property_count: 3
  slug: ratatosk-io-post-mcp-response
jsonld:
- class_count: 3
  name: Ratatosk Io Context
  property_count: 14
  slug: ratatosk-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at ratatosk.io.
  name: ratatosk.io MCP Server
  slug: ratatosk-io-mcp-yml
modified: '2026-12-24'
name: ratatosk.io
nav: Providers
network: true
overview: 'ratatosk.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CNCF, Release Notes, Alerts, and Cloud-Native.


  The ratatosk.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ratatosk.io''s developer surface includes changelog, documentation, and 16 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: ratatosk.io API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: ratatosk-io-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 25.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.81
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 9.3
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ratatosk.io Domain Security
  slug: ratatosk-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: cncf-release-check
  slug: ratatosk-io-cncf-release-check
  url: https://artifacts.apis.io/ratatosk-io/skills/ratatosk-io-cncf-release-check.md
slug: ratatosk-io
tags:
- CNCF
- Release Notes
- Alerts
- Cloud-Native
website: https://ratatosk.io/
---
