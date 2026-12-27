---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Velosimo Connect is the government integration platform behind Velosimo's connectors. Connector docs give tenant endpoints of the form https://connect.velosimo.io/app/{app name}/... that take an X-Ten
  name: Velosimo Connect
  slug: velosimo-connect
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/velosimo/changelog/velosimo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/velosimo-changelog.yml
- group: start
  href: https://artifacts.apis.io/velosimo/sandbox/velosimo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/velosimo-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/velosimo/authentication/velosimo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/velosimo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/velosimo/scopes/velosimo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/velosimo-scopes.yml
- group: design
  href: https://artifacts.apis.io/velosimo/lifecycle/velosimo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/velosimo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/velosimo/conformance/velosimo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/velosimo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/velosimo/well-known/velosimo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/velosimo-well-known.yml
- group: other
  href: https://artifacts.apis.io/velosimo/hosts/velosimo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/velosimo-hosts.yml
- group: build
  href: https://artifacts.apis.io/velosimo/integrations/velosimo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/velosimo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/velosimo/vendors/velosimo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/velosimo-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.velosimo.com/newsroom
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.velosimo.io/docs/platform/connectors/accela-elavon/setup
- group: auth
  href: https://artifacts.apis.io/velosimo/security/velosimo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/velosimo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.velosimo.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.velosimo.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.velosimo.io/developers/
- group: other
  title: ''
  type: Marketplace
  url: https://www.velosimo.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://www.velosimo.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.velosimo.com/support_ticket
- group: start
  title: ''
  type: Login
  url: https://admin.velosimo.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.velosimo.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/velosimo/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/velosimoinc
coverage:
  checked: '2026-12-24'
  detail: docs.velosimo.io (llms-full.txt, 60 pages) documents connector setup and the Velosimo MCP but publishes no OpenAPI, AsyncAPI, GraphQL or WSDL; its developer page lists the per-connector OpenAPI reference as "Coming soon", and connect.velosimo.io answers every unauthenticated path with a sign-in.
  evidence:
  - status: 200
    url: https://docs.velosimo.io/developers/
  - status: 200
    url: https://docs.velosimo.io/llms-full.txt
  - status: 302
    url: https://connect.velosimo.io/
  - status: 200
    url: https://connect.velosimo.io/.well-known/oauth-authorization-server
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Velosimo is a government integration company whose Velosimo Connect platform links the software that public agencies run, such as Accela, Tyler Technologies, Cityworks, OpenGov, Laserfiche, GovOS SeamlessDocs and Procore. It offers cloud-based no-code integration connectors through a connector marketplace, plus a low-code iPaaS for building integrations. It has also announced a developer platform, not yet launched, where builders use their own AI tools through the Velosimo MCP to create connectors.
image: https://www.velosimo.com/hubfs/velosimo-logo-small.png
layout: provider
modified: '2026-12-24'
name: Velosimo
nav: Providers
network: true
overview: 'Velosimo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, GovTech, Integration, and iPaaS.


  Velosimo''s developer surface includes changelog, sandbox, authentication, getting-started guide, documentation, engineering blog, support, and 16 more developer resources.'
plans:
- name: Velosimo Plans Pricing
  plan_count: 0
  slug: velosimo-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Velosimo Rate Limits
  slug: velosimo-rate-limits
scopes:
- name: Velosimo Scopes
  scope_count: 10
  slug: velosimo-scopes
  summary_line: 10 scopes
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 13.3
      score: 25.4
      weight: 0.15
    base: 25.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.63
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Velosimo Authentication
  slug: velosimo-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Velosimo Domain Security
  slug: velosimo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: velosimo
tags:
- Company
- Government
- GovTech
- Integration
- iPaaS
- No-Code
- Low-Code
- Connectors
website: https://www.velosimo.com
---
