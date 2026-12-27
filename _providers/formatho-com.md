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
    agent_card: flavored
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Formatho API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Formatho API
  slug: formatho-com-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/formatho-com/rules/formatho-com-rules.yml
  title: ''
  type: Spectral
  url: rules/formatho-com-rules.yml
- group: design
  href: https://artifacts.apis.io/formatho-com/json-ld/formatho-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formatho-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/formatho-com/vocabulary/formatho-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formatho-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/formatho-com/data-model/formatho-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formatho-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://formatho.com/security
- group: design
  href: https://artifacts.apis.io/formatho-com/conformance/formatho-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formatho-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formatho-com/llms/formatho-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formatho-com-llms.txt
- group: other
  href: https://artifacts.apis.io/formatho-com/a2a/formatho-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/formatho-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/formatho-com/well-known/formatho-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/formatho-com-security.txt
- group: agent
  href: https://artifacts.apis.io/formatho-com/well-known/formatho-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formatho-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/formatho-com/hosts/formatho-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formatho-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/formatho-com/vendors/formatho-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formatho-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formatho.com/terms
- group: auth
  title: ''
  type: Security
  url: https://formatho.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formatho.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/formatho
- group: auth
  href: https://artifacts.apis.io/formatho-com/security/formatho-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/formatho-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/formatho-com/security/formatho-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/formatho-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/formatho-com/security/formatho-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formatho-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formatho.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://formatho.com/tools
- group: docs
  title: ''
  type: Documentation
  url: https://formatho.com/about
- group: company
  title: ''
  type: Blog
  url: https://formatho.com/blogs
coverage:
  checked: '2026-11-08'
  detail: Developer portal pages are rendered with JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://formatho.com/category/developer
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Formatho provides private infrastructure for AI agents, offering a suite of developer tools that run locally in the browser to ensure privacy and zero data egress. Their premise is that agents should not be data liabilities, so they deliver tools like passkey address derivation, DKMS visualizer, TLS checking, and prompt injection testing, all executed client‑side. The platform extends to on‑premise MCP servers for controlled, audited access, emphasizing privacy‑first design for AI workloads.
image: https://formatho.com/logo.png?v=2
json_schemas:
- name: PostPromptRequest
  property_count: 1
  slug: formatho-com-post-prompt-request
- name: PostV1ChatCompletionsRequest
  property_count: 3
  slug: formatho-com-post-v1-chat-completions-request
- name: PostV1ChatCompletionsResponse
  property_count: 3
  slug: formatho-com-post-v1-chat-completions-response
- name: PostV1JsonFormatRequest
  property_count: 2
  slug: formatho-com-post-v1-json-format-request
jsonld:
- class_count: 4
  name: Formatho Com Context
  property_count: 6
  slug: formatho-com-context
layout: provider
modified: '2026-11-08'
name: Formatho
nav: Providers
network: true
overview: 'Formatho is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Privacy, Developer Tools, Infrastructure, and Agents.


  The Formatho catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Formatho''s developer surface includes documentation, engineering blog, and 21 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Formatho API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: formatho-com-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    base: 29.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.76
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 22.4
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
  provenance:
    conformance: first-party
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
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formatho-com/formatho-com-2026-12-08T210453.png
security:
- kind: domain-security
  name: Formatho Domain Security
  slug: formatho-com-domain-security
  summary_line: no transport/DNS hardening detected
- kind: vulnerability-disclosure
  name: Formatho Vulnerability Disclosure
  slug: formatho-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Formatho Trust Center
  slug: formatho-com-trust-center
  summary_line: SOC 2
slug: formatho-com
tags:
- Artificial Intelligence
- Privacy
- Developer Tools
- Infrastructure
- Agents
website: https://formatho.com/
---
