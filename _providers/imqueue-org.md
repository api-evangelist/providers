---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for @imqueue services
  name: Imqueue API
  slug: imqueue-api
- description: '@imqueue API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: '@imqueue API'
  slug: imqueue-org-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/imqueue-org/rate-limits/imqueue-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/imqueue-org-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/imqueue-org/rules/imqueue-org-rules.yml
  title: ''
  type: Spectral
  url: rules/imqueue-org-rules.yml
- group: design
  href: https://artifacts.apis.io/imqueue-org/vocabulary/imqueue-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imqueue-org-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/imqueue-org/cli/imqueue-org-cli.yml
  title: ''
  type: CLI
  url: cli/imqueue-org-cli.yml
- group: design
  href: https://artifacts.apis.io/imqueue-org/conformance/imqueue-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imqueue-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/imqueue-org/llms/imqueue-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imqueue-org-llms.txt
- group: auth
  href: https://artifacts.apis.io/imqueue-org/well-known/imqueue-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/imqueue-org-security.txt
- group: auth
  href: https://artifacts.apis.io/imqueue-org/well-known/imqueue-org-imqueue-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/imqueue-org-imqueue-security.txt
- group: agent
  href: https://artifacts.apis.io/imqueue-org/well-known/imqueue-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imqueue-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/imqueue-org/hosts/imqueue-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imqueue-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/imqueue-org/vendors/imqueue-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imqueue-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/imqueue-org/packages/imqueue-org-packages.yml
  title: ''
  type: SDKs
  url: packages/imqueue-org-packages.yml
- group: build
  href: https://artifacts.apis.io/imqueue-org/packages/imqueue-org-packages.yml
  title: ''
  type: Packages
  url: packages/imqueue-org-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imqueue.org/terms/
- group: operate
  title: ''
  type: Support
  url: https://imqueue.org/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://imqueue.org/status/
- group: auth
  title: ''
  type: Security
  url: https://imqueue.org/mcp/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imqueue.org/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/imqueue
- group: start
  title: ''
  type: GettingStarted
  url: https://imqueue.org/get-started/
- group: docs
  title: ''
  type: Documentation
  url: https://imqueue.org/docs/
- group: company
  title: ''
  type: Blog
  url: https://imqueue.org/blog/
- group: auth
  href: https://artifacts.apis.io/imqueue-org/security/imqueue-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/imqueue-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/imqueue-org/security/imqueue-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imqueue-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imqueue.org/
coverage:
  checked: '2026-11-12'
  detail: API documentation is public HTML but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://imqueue.org/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: '@imqueue provides RPC over a message queue for service‑oriented Node.js and TypeScript back‑ends. Its self‑describing services generate typed clients automatically, eliminating boilerplate. The platform enables developers to talk to services as if they were local functions, leveraging a message‑queue transport layer for scalable, decoupled architectures.'
image: https://imqueue.org/images/og-org.png
layout: provider
modified: '2026-11-12'
name: '@imqueue'
nav: Providers
network: true
overview: '@imqueue is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Messaging, TypeScript, Node.js, RPC, and Queues.


  The @imqueue catalog on APIs.io includes 1 Spectral governance ruleset.


  @imqueue''s developer surface includes CLI, support, getting-started guide, documentation, engineering blog, and 20 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 2
  name: '@imqueue Rate Limits'
  slug: imqueue-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: '@imqueue API Rules'
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: imqueue-org-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    base: 31.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.44
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 32.4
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
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imqueue-org/imqueue-org-2026-12-08T220229.png
security:
- kind: domain-security
  name: '@imqueue Domain Security'
  slug: imqueue-org-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: '@imqueue Vulnerability Disclosure'
  slug: imqueue-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: imqueue-org
tags:
- Messaging
- TypeScript
- Node.js
- RPC
- Queues
website: https://imqueue.org/
---
