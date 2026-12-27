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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for session replay, analytics, and AI-powered insights
  name: Sequential API
  slug: sequential-api
- baseURL: https://api.usesequential.com
  baseurl_source: declared
  description: Sequential API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Sequential API
  slug: usesequential-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/usesequential-com/rules/usesequential-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usesequential-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usesequential-com/json-ld/usesequential-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usesequential-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usesequential-com/vocabulary/usesequential-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usesequential-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usesequential-com/data-model/usesequential-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usesequential-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/usesequential-com/cli/usesequential-com-cli.yml
  title: ''
  type: CLI
  url: cli/usesequential-com-cli.yml
- group: design
  href: https://artifacts.apis.io/usesequential-com/conformance/usesequential-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usesequential-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usesequential-com/llms/usesequential-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usesequential-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/usesequential-com/well-known/usesequential-com-usesequential-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usesequential-com-usesequential-security.txt
- group: auth
  href: https://artifacts.apis.io/usesequential-com/well-known/usesequential-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usesequential-com-security.txt
- group: agent
  href: https://artifacts.apis.io/usesequential-com/well-known/usesequential-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usesequential-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usesequential-com/hosts/usesequential-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usesequential-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usesequential-com/vendors/usesequential-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usesequential-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/usesequential-com/packages/usesequential-com-packages.yml
  title: ''
  type: SDKs
  url: packages/usesequential-com-packages.yml
- group: build
  href: https://artifacts.apis.io/usesequential-com/packages/usesequential-com-packages.yml
  title: ''
  type: Packages
  url: packages/usesequential-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usesequential.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.usesequential.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.usesequential.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usesequential.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.usesequential.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.usesequential.com/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usesequential
- group: auth
  href: https://artifacts.apis.io/usesequential-com/security/usesequential-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usesequential-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usesequential-com/security/usesequential-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usesequential-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usesequential.com/
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are JavaScript‑rendered single‑page app, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://www.usesequential.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Sequential provides session replay and analytics powered by AI agents to help teams understand user problems on websites and apps. Their platform records user interactions, masks sensitive data, and surfaces actionable insights, allowing developers to quickly diagnose and fix issues. Sequential integrates with AI coding agents like Claude Code or Cursor to suggest automated fixes, and offers features such as heatmaps, product analytics, and a CLI for deeper analysis. The service includes privacy-focused replay masking, secure data handling, and a hosted preview with up to 5,000 sessions per month for free.
image: https://www.usesequential.com/og-2026-10.png
json_schemas:
- name: PostApiAgentProvisionRequest
  property_count: 2
  slug: usesequential-com-post-api-agent-provision-request
jsonld:
- class_count: 1
  name: Usesequential Com Context
  property_count: 2
  slug: usesequential-com-context
layout: provider
modified: '2026-11-27'
name: Sequential
nav: Providers
network: true
overview: 'Sequential is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Session Replay, Analytics, AI Integration, and Privacy.


  The Sequential catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sequential''s developer surface includes CLI, support, documentation, getting-started guide, and 20 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Sequential API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: usesequential-com-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 28.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.29
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 31.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sequential Domain Security
  slug: usesequential-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sequential Vulnerability Disclosure
  slug: usesequential-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: usesequential-com
tags:
- Company
- Session Replay
- Analytics
- AI Integration
- Privacy
website: https://usesequential.com/
---
