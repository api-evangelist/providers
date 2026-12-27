---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.walleot.com
  baseurl_source: declared
  description: Walleot payments REST API for creating payment sessions that return a hosted checkout URL on pay.walleot.com and checking their payment status, as documented publicly. Contract generated from the docu
  name: Walleot API
  slug: walleot-com-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/walleot-com/rules/walleot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/walleot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/walleot-com/json-ld/walleot-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/walleot-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/walleot-com/vocabulary/walleot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/walleot-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/walleot-com/data-model/walleot-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/walleot-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/walleot-com/changelog/walleot-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/walleot-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/walleot-com/conventions/walleot-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/walleot-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/walleot-com/sandbox/walleot-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/walleot-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/walleot-com/authentication/walleot-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/walleot-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/walleot-com/errors/walleot-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/walleot-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/walleot-com/conformance/walleot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/walleot-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/walleot-com/hosts/walleot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/walleot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/walleot-com/vendors/walleot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/walleot-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/walleot-com/packages/walleot-com-packages.yml
  title: ''
  type: SDKs
  url: packages/walleot-com-packages.yml
- group: build
  href: https://artifacts.apis.io/walleot-com/packages/walleot-com-packages.yml
  title: ''
  type: Packages
  url: packages/walleot-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/walleot-com/security/walleot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walleot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://walleot.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://walleot.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.walleot.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.walleot.com/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.walleot.com/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/walleot
- group: commercial
  title: ''
  type: TermsOfService
  url: https://walleot.com/docs/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://walleot.com/docs/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.walleot.com/changelog
created: '2026-12-09'
description: 'Walleot, from Blust, Inc., is a virtual spending card for AI agents: users fund a dedicated balance with spending limits and approvals, and developers charge for MCP tools per call or by subscription. Its REST API creates payment sessions that return a checkout link and reports their status, and Python and TypeScript SDKs add pricing to MCP servers.'
image: https://walleot.com/images/card.jpg
json_schemas:
- name: GetV1SessionsSess123Response
  property_count: 1
  slug: walleot-com-get-v1-sessions-sess123-response
- name: PostV1SessionsRequest
  property_count: 3
  slug: walleot-com-post-v1-sessions-request
- name: PostV1SessionsResponse
  property_count: 2
  slug: walleot-com-post-v1-sessions-response
jsonld:
- class_count: 3
  name: Walleot Com Context
  property_count: 6
  slug: walleot-com-context
layout: provider
modified: '2026-12-09'
name: Walleot
nav: Providers
network: true
overview: 'Walleot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, AI Agents, MCP, and Agentic Commerce.


  The Walleot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Walleot''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 18 more developer resources.'
plans:
- name: Walleot Plans Pricing
  plan_count: 0
  slug: walleot-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Walleot Rate Limits
  slug: walleot-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Walleot API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: walleot-com-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 19.5
      score: 18.6
      weight: 0.15
    base: 33.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.52
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 62.8
    discoverability: 66.1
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
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Walleot Authentication
  slug: walleot-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Walleot Domain Security
  slug: walleot-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: walleot-com
tags:
- Company
- Payments
- AI Agents
- MCP
- Agentic Commerce
- Micropayments
website: https://walleot.com
---
