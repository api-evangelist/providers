---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Flow Engineering exposes a GraphQL API for programmatic access to the Systems Graph (requirements, design artifacts, test cases, and integrations). The single GraphQL endpoint is served from api.flowe
  name: Flow GraphQL API
  slug: flow-graphql-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://flowengineering.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.flowengineering.com/sign-in
- group: start
  title: ''
  type: Login
  url: https://app.flowengineering.com/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://flowengineering.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://flowengineering.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowengineering.com/privacy-and-cookie-policy
- group: build
  title: ''
  type: Integrations
  url: https://flowengineering.com/integrations
- group: auth
  title: ''
  type: Compliance
  url: https://flowengineering.com/security
- group: agent
  href: https://artifacts.apis.io/flow-engineering/well-known/flow-engineering-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flow-engineering-well-known.yml
- group: auth
  href: https://artifacts.apis.io/flow-engineering/authentication/flow-engineering-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flow-engineering-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flow-engineering/scopes/flow-engineering-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flow-engineering-scopes.yml
- group: design
  href: https://artifacts.apis.io/flow-engineering/conformance/flow-engineering-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flow-engineering-conformance.yml
- group: auth
  href: https://artifacts.apis.io/flow-engineering/security/flow-engineering-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flow-engineering-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flow-engineering/security/flow-engineering-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flow-engineering-domain-security.yml
- group: design
  href: https://artifacts.apis.io/flow-engineering/conventions/flow-engineering-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flow-engineering-conventions.yml
- group: agent
  href: https://artifacts.apis.io/flow-engineering/llms/flow-engineering-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flow-engineering-llms.txt
- group: other
  href: https://artifacts.apis.io/flow-engineering/privacy/flow-engineering-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flow-engineering-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flow-engineering/compliance/flow-engineering-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flow-engineering-compliance.yml
created: '2026-07-17'
description: Flow Engineering builds a requirements-management and AI-agent platform for hardware engineering teams. Its Systems Graph connects requirements, CAD, simulation, code, and test into a single system of record, and its AI agents continuously run impact analysis, check test coverage, verify compliance, and track mass, cost, and power budgets as designs change. Flow integrates with CAD, PLM, simulation, and developer tools (Onshape, GitHub, GitLab, Jira, Linear, Confluence, and more) and is used by hardware teams at companies such as Rivian, Joby, Skydio, and Isar Aerospace. The platform is backed by a GraphQL API at api.flowengineering.com secured with AWS Cognito OAuth2/OIDC, with API access included on paid plans. Flow Engineering is a portfolio company of EQT Ventures.
image: https://images.ctfassets.net/c2mtbunjxyfe/2QGR6p0asAXpvpfMUqWciO/0f4467ec22711446d218284b2aa4a5e3/open-graph.png
layout: provider
modified: '2026-07-19'
name: Flow Engineering
nav: Providers
network: true
overview: 'Flow Engineering is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software Development, Hardware Engineering, Requirements Management, and Systems Engineering.


  Flow Engineering''s developer surface includes signup flow, pricing, engineering blog, authentication, and 14 more developer resources.'
random_paper: 8
scopes:
- name: Flow Engineering Scopes
  scope_count: 4
  slug: flow-engineering-scopes
  summary_line: 4 scopes · authorizationCode/implicit
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 23.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 6.3
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 25.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flow-engineering/flow-engineering-2026-07-25T214832.png
security:
- kind: authentication
  name: Flow Engineering Authentication
  slug: flow-engineering-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Flow Engineering Domain Security
  slug: flow-engineering-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Flow Engineering Trust Center
  slug: flow-engineering-trust-center
  summary_line: SOC 2 Type II, NIST 800-171, ITAR / EAR aligned, GDPR
slug: flow-engineering
tags:
- Company
- Software Development
- Hardware Engineering
- Requirements Management
- Systems Engineering
- MBSE
- AI Agents
- CAD
- PLM
- GraphQL
website: https://flowengineering.com/
---
