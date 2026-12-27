---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'vFunction''s site says its MCP server and downloadable skills give Kiro, Claude Code and other AI coding tools the specifications, tests and guardrails for each domain, and that code generation can be '
  name: vFunction Platform MCP Server
  slug: vfunction-platform-mcp-server
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/vfunction/changelog/vfunction-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vfunction-changelog.yml
- group: design
  href: https://artifacts.apis.io/vfunction/conformance/vfunction-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vfunction-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vfunction/llms/vfunction-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vfunction-llms.txt
- group: auth
  href: https://artifacts.apis.io/vfunction/well-known/vfunction-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vfunction-portal-security.txt
- group: agent
  href: https://artifacts.apis.io/vfunction/well-known/vfunction-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vfunction-well-known.yml
- group: other
  href: https://artifacts.apis.io/vfunction/hosts/vfunction-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vfunction-hosts.yml
- group: build
  href: https://artifacts.apis.io/vfunction/integrations/vfunction-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vfunction-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vfunction/vendors/vfunction-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vfunction-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://vfunction.com/newsroom/
- group: docs
  title: ''
  type: Documentation
  url: https://vfunction.com/resource-center/guides/
- group: auth
  href: https://artifacts.apis.io/vfunction/security/vfunction-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vfunction-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vfunction.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://vfunction.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://vfunction.com/blog/
- group: start
  title: ''
  type: Login
  url: https://portal.vfunction.com/
- group: operate
  title: ''
  type: FAQ
  url: https://vfunction.com/resource-center/faq/
- group: operate
  title: ''
  type: Contact
  url: https://vfunction.com/contact/
- group: company
  title: ''
  type: About
  url: https://vfunction.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vfunction.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vfunction.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vfunction
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vfunction
- group: company
  title: ''
  type: Twitter
  url: https://x.com/v_function
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCsSCnDF8pzpM87JYAcxYRNQ
coverage:
  checked: '2026-12-24'
  detail: vFunction markets an MCP server, skills and an API for its modernization platform on vfunction.com/ai-driven-development and the 5.0 page, but publishes no API reference, MCP endpoint or contract; the product lives in the login-only portal.vfunction.com, where /mcp answers 401 and the spec paths answer 404.
  evidence:
  - status: 401
    url: https://portal.vfunction.com/mcp
  - status: 200
    url: https://portal.vfunction.com/
  - status: 404
    url: https://portal.vfunction.com/openapi.json
  - status: 200
    url: https://vfunction.com/ai-driven-development/
  - status: 200
    url: https://vfunction.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-12-24'
description: vFunction is an application modernization company whose AI-driven architectural observability platform analyzes large existing enterprise applications at runtime and with proprietary data science, giving AI coding tools the architectural context, specs and guardrails needed to refactor monoliths into modular, cloud-ready services, modernize .NET Framework applications, move VM apps to containers and reduce technical debt. It does not publish a public developer API or documentation portal on its website.
image: https://vfunction.com/wp-content/themes/vFunction/assets/images/favicon/apple-icon-touch.png?v=2
layout: provider
modified: '2026-12-24'
name: vFunction
nav: Providers
network: true
overview: 'vFunction is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Application Modernization, Software Architecture, Architectural Observability, and Technical Debt.


  vFunction''s developer surface includes changelog, documentation, pricing, engineering blog, FAQ, YouTube channel, and 18 more developer resources.'
plans:
- name: vFunction Plans Pricing
  plan_count: 0
  slug: vfunction-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: vFunction Rate Limits
  slug: vfunction-rate-limits
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 23.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.58
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 76.8
    operational_transparency: 28.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: vFunction Domain Security
  slug: vfunction-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vfunction
tags:
- Company
- Application Modernization
- Software Architecture
- Architectural Observability
- Technical Debt
- Cloud Migration
- Artificial Intelligence
website: https://vfunction.com/
---
