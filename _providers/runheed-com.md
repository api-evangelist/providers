---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Runheed Agentic Access
  operation_count: 10
  slug: runheed-com-agentic-access
  summary_line: 10 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://runheed.com
  baseurl_source: declared
  description: The Ingest API from Runheed — 1 operation(s) for ingest.
  name: Runheed Ingest API
  slug: runheed-com-ingest-api
- baseURL: https://runheed.com
  baseurl_source: declared
  description: The Mcp API from Runheed — 8 operation(s) for mcp.
  name: Runheed MCP API
  slug: runheed-com-mcp-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/runheed-com/capabilities/runheed-com-capability-edges.yml
  title: Runheed Business Capability Map
  type: CapabilityMap
  url: capabilities/runheed-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/runheed-com/agentic-access/runheed-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runheed-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/runheed-com/plans/runheed-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runheed-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/runheed-com/rules/runheed-com-rules.yml
  title: ''
  type: Spectral
  url: rules/runheed-com-rules.yml
- group: design
  href: https://artifacts.apis.io/runheed-com/json-ld/runheed-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runheed-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/runheed-com/vocabulary/runheed-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runheed-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/runheed-com/data-model/runheed-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runheed-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/runheed-com/cli/runheed-com-cli.yml
  title: ''
  type: CLI
  url: cli/runheed-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/runheed-com/changelog/runheed-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/runheed-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://runheed.com/is-it-safe
- group: design
  href: https://artifacts.apis.io/runheed-com/errors/runheed-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runheed-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runheed-com/conformance/runheed-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runheed-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runheed-com/llms/runheed-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runheed-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/runheed-com/well-known/runheed-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runheed-com-security.txt
- group: agent
  href: https://artifacts.apis.io/runheed-com/well-known/runheed-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runheed-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/runheed-com/hosts/runheed-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runheed-com-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://runheed.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://runheed.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/runheed-com/authentication/runheed-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runheed-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runheed-com/security/runheed-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runheed-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/runheed-com/security/runheed-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runheed-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runheed.com/
- group: docs
  title: ''
  type: Documentation
  url: https://runheed.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://runheed.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runheed.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runheed.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://runheed.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getrunheed
- group: start
  title: ''
  type: SignUp
  url: https://runheed.com/login
created: '2026-11-22'
description: Runheed provides error‑tracking services for coding agents. It captures exceptions from applications, delivers stack traces to AI coding assistants like Claude or Cursor, and enables automatic bug fixing. With a 7‑day trial and $29/mo pricing, Runheed offers an SDK and MCP server so agents can read, resolve, and mark errors as handled, supporting frameworks such as Next.js, Express, FastAPI, Django, and more.
image: https://runheed.com/opengraph-image
json_schemas:
- name: ErrorGroup
  property_count: 8
  slug: runheed-com-error-group
- name: Event
  property_count: 15
  slug: runheed-com-event
jsonld:
- class_count: 4
  name: Runheed Com Context
  property_count: 30
  slug: runheed-com-context
layout: provider
modified: '2026-11-22'
name: Runheed
nav: Providers
network: true
overview: 'Runheed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Ingest API and MCP API. Tagged areas include Company, Error Tracking, AI Integration, SDK, and Pricing.


  The Runheed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Runheed''s developer surface includes CLI, changelog, API reference, authentication, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Runheed Plans Pricing
  plan_count: 3
  slug: runheed-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Runheed API Rules
  rule_count: 45
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 6
  slug: runheed-com-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 50.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.52
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.9
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Runheed Authentication
  slug: runheed-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Runheed Domain Security
  slug: runheed-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Runheed Vulnerability Disclosure
  slug: runheed-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: runheed-com
tags:
- Company
- Error Tracking
- AI Integration
- SDK
- Pricing
website: https://runheed.com/
---
