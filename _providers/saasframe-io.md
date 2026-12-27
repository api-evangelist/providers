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
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/saasframe-io/plans/saasframe-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saasframe-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/saasframe-io/changelog/saasframe-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/saasframe-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/saasframe-io/security/saasframe-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/saasframe-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/saasframe-io/llms/saasframe-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saasframe-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/saasframe-io/mcp/saasframe-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/saasframe-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/saasframe-io/well-known/saasframe-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saasframe-io-security.txt
- group: auth
  href: https://artifacts.apis.io/saasframe-io/well-known/saasframe-io-saasframe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saasframe-io-saasframe-security.txt
- group: agent
  href: https://artifacts.apis.io/saasframe-io/well-known/saasframe-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saasframe-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/saasframe-io/hosts/saasframe-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/saasframe-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/saasframe-io/vendors/saasframe-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/saasframe-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/saasframe-io/security/saasframe-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/saasframe-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/saasframe-io/security/saasframe-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saasframe-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saasframe.io/
- group: company
  title: ''
  type: Blog
  url: https://www.saasframe.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.saasframe.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.saasframe.io/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.saasframe.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.saasframe.io/extension/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saasframe.io/terms
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.saasframe.io/changelog
- group: start
  title: ''
  type: Sandbox
  url: https://www.saasframe.io/categories/playground
- group: start
  title: ''
  type: SignUp
  url: https://www.saasframe.io/categories/sign-up-flow
- group: start
  title: ''
  type: Login
  url: https://www.saasframe.io/categories/login
coverage:
  checked: '2026-12-24'
  detail: Documentation is publicly accessible but provides no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.saasframe.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: SaaSFrame provides a low-code platform for building SaaS applications with integrated APIs, data pipelines, and deployment tools. The company focuses on rapid prototyping, scalability, and secure multi-tenant architecture, offering extensive documentation, pricing plans, and a developer portal. It serves startups and enterprises looking to accelerate product development while maintaining compliance and data protection standards.
image: https://www.saasframe.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.saasframe.io.
  name: SaaSFrame MCP Server
  slug: saasframe-io-mcp-yml
modified: '2026-12-24'
name: SaaSFrame
nav: Providers
network: true
overview: 'SaaSFrame is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Low-Code, and Platform.


  SaaSFrame''s developer surface includes changelog, engineering blog, documentation, getting-started guide, pricing, sandbox, signup flow, and 16 more developer resources.'
plans:
- name: SaaSFrame Plans Pricing
  plan_count: 3
  slug: saasframe-io-plans-pricing
random_paper: 8
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 27.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 60.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SaaSFrame Domain Security
  slug: saasframe-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: SaaSFrame Vulnerability Disclosure
  slug: saasframe-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: saasframe-io
tags:
- Company
- Software-as-a-Service
- Low-Code
- Platform
website: https://saasframe.io/
---
