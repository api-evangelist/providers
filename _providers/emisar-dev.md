---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: quarter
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://packs.acme.internal
  baseurl_source: declared
  description: 'emisar API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: emisar API
  slug: emisar-dev-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/emisar-dev/plans/emisar-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emisar-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/emisar-dev/rules/emisar-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/emisar-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/emisar-dev/json-ld/emisar-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emisar-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/emisar-dev/vocabulary/emisar-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emisar-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/emisar-dev/data-model/emisar-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emisar-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/emisar-dev/cli/emisar-dev-cli.yml
  title: ''
  type: CLI
  url: cli/emisar-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/emisar-dev/changelog/emisar-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emisar-dev-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://emisar.dev/trust
- group: operate
  href: https://artifacts.apis.io/emisar-dev/lifecycle/emisar-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/emisar-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/emisar-dev/lifecycle/emisar-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emisar-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/emisar-dev/conformance/emisar-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emisar-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emisar-dev/llms/emisar-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emisar-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/emisar-dev/well-known/emisar-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emisar-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/emisar-dev/well-known/emisar-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emisar-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/emisar-dev/hosts/emisar-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emisar-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emisar.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://emisar.dev/support
- group: auth
  title: ''
  type: Security
  url: https://emisar.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emisar.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://emisar.dev/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://emisar.dev/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://emisar.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://emisar.dev/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/emisar-dev/security/emisar-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/emisar-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/emisar-dev/security/emisar-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/emisar-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/emisar-dev/security/emisar-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emisar-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emisar.dev/
coverage:
  checked: '2026-11-06'
  detail: Documentation is served as HTML with heavy JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://emisar.dev/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: Emisar provides infrastructure access for AI agents through a Managed Control Plane (MCP). It enables agents to inspect logs, query metrics, and perform actions like restarts or deployments under policy controls, approvals, and audit trails. The platform offers free tiers for up to three runners and integrates with popular AI tools such as Claude, ChatGPT, and others. Emisar focuses on secure, policy‑driven automation for production environments, delivering trust, policy gates, and searchable audit logs.
image: https://emisar.dev/images/og/emisar-og.webp
json_schemas:
- name: PostApiMcpRpcRequest
  property_count: 3
  slug: emisar-dev-post-api-mcp-rpc-request
jsonld:
- class_count: 1
  name: Emisar Dev Context
  property_count: 3
  slug: emisar-dev-context
layout: provider
modified: '2026-11-06'
name: emisar
nav: Providers
network: true
overview: 'emisar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Infrastructure, Automation, Policy, and Security.


  The emisar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  emisar''s developer surface includes CLI, changelog, support, pricing, documentation, getting-started guide, and 21 more developer resources.'
plans:
- name: emisar Plans Pricing
  plan_count: 4
  slug: emisar-dev-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: emisar API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: emisar-dev-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.17
      facet: regulatory
      mean: 15.1
      score: 36.2
      weight: 0.15
    base: 39.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 20.3
    developer_ergonomics: 34.9
    discoverability: 83.9
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.0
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
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: emisar Domain Security
  slug: emisar-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: emisar Vulnerability Disclosure
  slug: emisar-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: emisar Trust Center
  slug: emisar-dev-trust-center
  summary_line: GDPR
slug: emisar-dev
tags:
- Artificial Intelligence
- Infrastructure
- Automation
- Policy
- Security
website: https://emisar.dev/
---
