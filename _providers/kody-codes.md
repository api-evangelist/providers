---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 172
  human_in_the_loop: 22
  name: Kody Agentic Access
  operation_count: 267
  slug: kody-codes-agentic-access
  summary_line: 267 operations · 172 acting · 22 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Account profile, usage, waiting items, export, and feedback.
  name: Kody Account API
  slug: kody-codes-account-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: 'Platform I/O for a local execute venue: CapabilityProxy hops (`kody:runtime` calls) and `POST /v1/local-execute/package-graph` (stamped `kody:@…` module download). Requires `org:execute` and a scoped '
  name: Kody Capability Proxy API
  slug: kody-codes-capability-proxy-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Public packages in the community catalog, and profile.
  name: Kody Community API
  slug: kody-codes-community-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Inboxes, messages, sender rules, destinations, and sending.
  name: Kody Email API
  slug: kody-codes-email-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Cloud sandbox execute. `POST /v1/execute` runs a module and returns the MCP execute envelope. Requires `org:execute` and a `kody_at_` token.
  name: Kody Execute API
  slug: kody-codes-execute-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Execution contexts (machines running `kody daemon`), their sharing, run history and audit, and your per-org fallback chain. Kody cloud, when present, is always the last chain entry. Behind the `execut
  name: Kody Execution Contexts API
  slug: kody-codes-execution-contexts-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Private workspace files, immutable revisions, and conflict-aware saves.
  name: Kody Files API
  slug: kody-codes-files-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Follow a package or plain repo by @handle/name.
  name: Kody Follows API
  slug: kody-codes-follows-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: OAuth integrations and OAuth apps.
  name: Kody Integrations API
  slug: kody-codes-integrations-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Package jobs and workflow runs.
  name: Kody Jobs API
  slug: kody-codes-jobs-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: User-added MCP servers.
  name: Kody MCP Servers API
  slug: kody-codes-mcp-servers-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Memories and the MCP server-instruction overlay.
  name: Kody Memories API
  slug: kody-codes-memories-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Saved packages, sharing, and subscriptions.
  name: Kody Packages API
  slug: kody-codes-packages-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: 'Profiles: scoped agent identities capped by you and every parent profile. Behind the `profiles` experiment: off answers 403 `feature_disabled`.'
  name: Kody Profiles API
  slug: kody-codes-profiles-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Repos and repo sessions (edit, check, commit, publish).
  name: Kody Repos API
  slug: kody-codes-repos-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Execution run history and triage.
  name: Kody Runs API
  slug: kody-codes-runs-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Unified Kody search.
  name: Kody Search API
  slug: kody-codes-search-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Secret metadata and writes. Secret values can be written but are never returned.
  name: Kody Secrets API
  slug: kody-codes-secrets-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Durable storage export and SQL query.
  name: Kody Storage API
  slug: kody-codes-storage-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Scoped, short-lived API tokens.
  name: Kody Tokens API
  slug: kody-codes-tokens-api
- baseURL: https://api.kody.codes
  baseurl_source: declared
  description: Package webhook URLs and deliveries.
  name: Kody Webhooks API
  slug: kody-codes-webhooks-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/kody-codes/capabilities/kody-codes-capability-edges.yml
  title: Kody Business Capability Map
  type: CapabilityMap
  url: capabilities/kody-codes-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kody-codes/agentic-access/kody-codes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kody-codes-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kody-codes/plans/kody-codes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kody-codes-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kody-codes/rules/kody-codes-rules.yml
  title: ''
  type: Spectral
  url: rules/kody-codes-rules.yml
- group: design
  href: https://artifacts.apis.io/kody-codes/json-ld/kody-codes-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kody-codes-context.jsonld
- group: design
  href: https://artifacts.apis.io/kody-codes/vocabulary/kody-codes-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kody-codes-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kody-codes/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kody-codes/data-model/kody-codes-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kody-codes-data-model.yml
- group: build
  href: https://artifacts.apis.io/kody-codes/cli/kody-codes-cli.yml
  title: ''
  type: CLI
  url: cli/kody-codes-cli.yml
- group: design
  href: https://artifacts.apis.io/kody-codes/conventions/kody-codes-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kody-codes-conventions.yml
- group: design
  href: https://artifacts.apis.io/kody-codes/conventions/kody-codes-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kody-codes-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://raw.githubusercontent.com/kody-hq/kody/main/SECURITY.md
- group: operate
  title: ''
  type: Deprecation
  url: https://kody.codes/docs/api-versioning.md
- group: design
  href: https://artifacts.apis.io/kody-codes/lifecycle/kody-codes-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kody-codes-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kody-codes/errors/kody-codes-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kody-codes-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kody-codes/conformance/kody-codes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kody-codes-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kody-codes/llms/kody-codes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kody-codes-llms.txt
- group: auth
  href: https://artifacts.apis.io/kody-codes/well-known/kody-codes-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kody-codes-security.txt
- group: agent
  href: https://artifacts.apis.io/kody-codes/well-known/kody-codes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kody-codes-well-known.yml
- group: other
  href: https://artifacts.apis.io/kody-codes/hosts/kody-codes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kody-codes-hosts.yml
- group: other
  href: https://artifacts.apis.io/kody-codes/vendors/kody-codes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kody-codes-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://kody.codes/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kody.codes/
- group: start
  title: ''
  type: Login
  url: https://kody.codes/login
- group: start
  title: ''
  type: GettingStarted
  url: https://kody.codes/docs/onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.kody.codes/
- group: auth
  href: https://artifacts.apis.io/kody-codes/authentication/kody-codes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kody-codes-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kody-codes/security/kody-codes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kody-codes-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kody-codes/security/kody-codes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kody-codes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kody.codes/
- group: docs
  title: ''
  type: Documentation
  url: https://kody.codes/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://kody.codes/pricing
- group: company
  title: ''
  type: Blog
  url: https://kody.codes/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kody.codes/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kody.codes/terms
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kody.codes/.well-known/agent-skills/index.json
created: '2026-11-13'
description: Kody provides a cloud platform for team‑based AI agents, offering features such as memory, package management, triggers, credential handling, and app integration. The service enables teams to build, connect, and orchestrate agents that can access tools like Figma, Discord, and various LLMs, while keeping credentials secure and workflows streamlined. It targets developers and businesses looking to embed intelligent agents into their products and workflows, emphasizing privacy, extensibility, and collaborative AI.
image: https://kody.codes/og/home.png?v=3
jsonld:
- class_count: 1
  name: Kody Codes Context
  property_count: 1
  slug: kody-codes-context
layout: provider
modified: '2026-11-13'
name: Kody
nav: Providers
network: true
overview: 'Kody publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Account API, Capability Proxy API, Community API, and 18 more. Tagged areas include Artificial Intelligence, Cloud, Platform, Agents, and Collaboration.


  The Kody catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kody''s developer surface includes CLI, support, getting-started guide, API reference, authentication, documentation, pricing, and 29 more developer resources.'
plans:
- name: Kody Plans Pricing
  plan_count: 2
  slug: kody-codes-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Kody API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 9
  slug: kody-codes-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 52.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.52
  coverage:
    artifact_dirs: 27
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 59.8
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/kody-codes/kody-codes-2026-12-08T223223.png
security:
- kind: authentication
  name: Kody Authentication
  slug: kody-codes-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kody Domain Security
  slug: kody-codes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kody Vulnerability Disclosure
  slug: kody-codes-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: kody-codes-export-account-data
  slug: kody-codes-export-account-data
  url: https://artifacts.apis.io/kody-codes/skills/kody-codes-export-account-data.md
- name: kody-codes-integration-device-setup
  slug: kody-codes-integration-device-setup
  url: https://artifacts.apis.io/kody-codes/skills/kody-codes-integration-device-setup.md
- name: kody-codes-run-job-immediately
  slug: kody-codes-run-job-immediately
  url: https://artifacts.apis.io/kody-codes/skills/kody-codes-run-job-immediately.md
- name: kody-codes-triage-error-runs
  slug: kody-codes-triage-error-runs
  url: https://artifacts.apis.io/kody-codes/skills/kody-codes-triage-error-runs.md
slug: kody-codes
tags:
- Artificial Intelligence
- Cloud
- Platform
- Agents
- Collaboration
- Company
website: https://kody.codes/
---
