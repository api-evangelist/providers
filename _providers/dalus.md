---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Dalus MCP Connector gives Claude, ChatGPT and other AI assistants direct access to a Dalus systems-engineering model (requirements, architecture, interfaces) within the signed-in user''s workspace '
  name: Dalus MCP Connector
  slug: dalus-mcp-connector
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/dalus/changelog/dalus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dalus-changelog.yml
- group: design
  href: https://artifacts.apis.io/dalus/conventions/dalus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dalus-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://dalus.io/security
- group: auth
  href: https://artifacts.apis.io/dalus/authentication/dalus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dalus-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dalus/scopes/dalus-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dalus-scopes.yml
- group: operate
  href: https://artifacts.apis.io/dalus/lifecycle/dalus-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dalus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dalus/lifecycle/dalus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dalus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dalus/conformance/dalus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dalus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dalus/well-known/dalus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dalus-well-known.yml
- group: other
  href: https://artifacts.apis.io/dalus/hosts/dalus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dalus-hosts.yml
- group: build
  href: https://artifacts.apis.io/dalus/integrations/dalus-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dalus-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dalus/vendors/dalus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dalus-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://dalus.io
- group: start
  title: ''
  type: GettingStarted
  url: https://dalus.io/docs/get-started/overview
- group: docs
  title: ''
  type: Guides
  url: https://dalus.io/resources
- group: company
  title: ''
  type: Blog
  url: https://dalus.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://dalus.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dalus.io/
- group: start
  title: ''
  type: Login
  url: https://app.dalus.io/
- group: operate
  title: ''
  type: Support
  url: https://dalus.io/contact
- group: company
  title: ''
  type: About
  url: https://dalus.io/about
- group: build
  title: ''
  type: Integrations
  url: https://dalus.io/features/integrations
- group: auth
  title: ''
  type: Security
  url: https://dalus.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dalus.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dalus.io/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/dalus_io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dalus-tech
- group: auth
  href: https://artifacts.apis.io/dalus/security/dalus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dalus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dalus/security/dalus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dalus-domain-security.yml
coverage:
  checked: '2026-12-17'
  detail: Dalus publishes no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contract; its product docs at dalus.io/docs 307-redirect to an early-access code page and the only machine surface, the MCP connector at app.dalus.io/api/mcp, answers 401 behind OAuth (scopes mcp:read/mcp:write).
  evidence:
  - status: 307
    url: https://dalus.io/docs/get-started/overview
  - status: 401
    url: https://app.dalus.io/api/mcp
  - status: 404
    url: https://dalus.io/openapi.json
  - status: 404
    url: https://dalus.io/llms.txt
  - status: 200
    url: https://dalus.io/features/connector
  reason: customer-only-docs
  state: gated
created: '2026-12-15'
description: Dalus (Dalus Inc.) is an AI-native model-based systems engineering (MBSE) platform that unifies requirements management, system architecture, analysis and verification, test cases, system safety and hazard analysis, and mission planning in one web application, with an AI copilot, a connector and integrations. It serves hardware engineering teams in aerospace, defense, robotics, automotive, energy and IoT devices. The company is backed by Y Combinator. Its product documentation is in early access behind an access code.
image: https://dalus.io/og/dalus-share-v1.png
layout: provider
modified: '2026-12-17'
name: Dalus
nav: Providers
network: true
overview: 'Dalus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Model-Based Systems Engineering, MBSE, Systems Engineering, and Requirements Management.


  Dalus'' developer surface includes changelog, authentication, getting-started guide, engineering blog, support, and 24 more developer resources.'
plans:
- name: Dalus Plans Pricing
  plan_count: 0
  slug: dalus-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Dalus Rate Limits
  slug: dalus-rate-limits
scopes:
- name: Dalus Scopes
  scope_count: 6
  slug: dalus-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    base: 30.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.8
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dalus Authentication
  slug: dalus-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dalus Domain Security
  slug: dalus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Dalus Trust Center
  slug: dalus-trust-center
  summary_line: SOC 2, GDPR
slug: dalus
tags:
- Company
- Model-Based Systems Engineering
- MBSE
- Systems Engineering
- Requirements Management
- Aerospace
- Defense
- Artificial Intelligence
website: https://dalus.io
---
