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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: signal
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documented at https://lidless.dev/docs providing read‑only queries and control actions for various security and homelab tools.
  name: Lidless Docs API
  slug: lidless-docs-api
- description: Lidless Labs API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Lidless Labs API
  slug: lidless-dev-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/lidless-dev/rules/lidless-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/lidless-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/lidless-dev/json-ld/lidless-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lidless-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/lidless-dev/vocabulary/lidless-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lidless-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lidless-dev/data-model/lidless-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lidless-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/lidless-dev/cli/lidless-dev-cli.yml
  title: ''
  type: CLI
  url: cli/lidless-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/lidless-dev/conformance/lidless-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lidless-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lidless-dev/llms/lidless-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lidless-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/lidless-dev/hosts/lidless-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lidless-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/lidless-dev/vendors/lidless-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lidless-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/lidless-dev/packages/lidless-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/lidless-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/lidless-dev/packages/lidless-dev-packages.yml
  title: ''
  type: Packages
  url: packages/lidless-dev-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lidless-labs
- group: docs
  title: ''
  type: Documentation
  url: https://lidless.dev/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://lidless.dev/changelog/vervet
- group: company
  title: ''
  type: Blog
  url: https://lidless.dev/blog
- group: auth
  href: https://artifacts.apis.io/lidless-dev/security/lidless-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lidless-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lidless.dev/
coverage:
  checked: '2026-12-25'
  detail: Documentation at https://lidless.dev/docs is HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://lidless.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Lidless Labs is an open-source collective delivering a suite of MCP servers and tooling for security operations, network monitoring, and homelab automation. It provides integrations for platforms such as AdGuard Home, Wazuh, MISP, Suricata, TheHive, LibreNMS, Proxmox, and many others, enabling read‑only queries and controlled write actions via command‑line interfaces and agents. The project emphasizes community‑driven development, extensive documentation, and extensible tooling for modern SOC and DevOps workflows.
image: https://lidless.dev/og-card.png
json_schemas:
- name: GetApiV1ProjectsResponse
  property_count: 3
  slug: lidless-dev-get-api-v1-projects-response
- name: GetSourceControlStatusResponse
  property_count: 6
  slug: lidless-dev-get-source-control-status-response
- name: GetUsersResponse
  property_count: 3
  slug: lidless-dev-get-users-response
- name: PostCredentialsRequest
  property_count: 3
  slug: lidless-dev-post-credentials-request
- name: PostExecutionsIdRetryResponse
  property_count: 4
  slug: lidless-dev-post-executions-id-retry-response
- name: PostWorkflowsRequest
  property_count: 9
  slug: lidless-dev-post-workflows-request
jsonld:
- class_count: 30
  name: Lidless Dev Context
  property_count: 34
  slug: lidless-dev-context
layout: provider
modified: '2026-12-24'
name: Lidless Labs
nav: Providers
network: true
overview: 'Lidless Labs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Security, Homelab, and Automation.


  The Lidless Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lidless Labs'' developer surface includes CLI, documentation, changelog, engineering blog, and 13 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Lidless Labs API Rules
  rule_count: 38
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 4
  slug: lidless-dev-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 24.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.94
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lidless Labs Domain Security
  slug: lidless-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lidless-dev
tags:
- Company
- Open Source
- Security
- Homelab
- Automation
website: https://lidless.dev/
---
