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
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted, read-only Model Context Protocol server that lets Claude, claude.ai and ChatGPT query a Third Chair organization's detected commercial uses, cases, claims, evidence, outreach threads and docum
  name: Third Chair MCP Server
  slug: third-chair-mcp-server
artifact_total: 15
common:
- group: build
  href: https://artifacts.apis.io/third-chair/integrations/third-chair-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/third-chair-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/third-chair/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/third-chair/conventions/third-chair-conventions.yml
  title: ''
  type: Conventions
  url: conventions/third-chair-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.usethirdchair.com/
- group: auth
  href: https://artifacts.apis.io/third-chair/security/third-chair-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/third-chair-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/third-chair/security/third-chair-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/third-chair-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/third-chair/authentication/third-chair-authentication.yml
  title: ''
  type: Authentication
  url: authentication/third-chair-authentication.yml
- group: auth
  href: https://artifacts.apis.io/third-chair/scopes/third-chair-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/third-chair-scopes.yml
- group: design
  href: https://artifacts.apis.io/third-chair/conformance/third-chair-conformance.yml
  title: ''
  type: Conformance
  url: conformance/third-chair-conformance.yml
- group: agent
  href: https://artifacts.apis.io/third-chair/llms/third-chair-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/third-chair-llms.txt
- group: build
  href: https://artifacts.apis.io/third-chair/mcp/third-chair-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/third-chair-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/third-chair/mcp/third-chair-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/third-chair-mcp.yml
- group: auth
  href: https://artifacts.apis.io/third-chair/well-known/third-chair-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/third-chair-security.txt
- group: auth
  href: https://artifacts.apis.io/third-chair/well-known/third-chair-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/third-chair-app-security.txt
- group: agent
  href: https://artifacts.apis.io/third-chair/well-known/third-chair-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/third-chair-well-known.yml
- group: other
  href: https://artifacts.apis.io/third-chair/hosts/third-chair-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/third-chair-hosts.yml
- group: other
  href: https://artifacts.apis.io/third-chair/vendors/third-chair-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/third-chair-vendors.yml
- group: build
  href: https://artifacts.apis.io/third-chair/packages/third-chair-packages.yml
  title: ''
  type: SDKs
  url: packages/third-chair-packages.yml
- group: build
  href: https://artifacts.apis.io/third-chair/packages/third-chair-packages.yml
  title: ''
  type: Packages
  url: packages/third-chair-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.usethirdchair.com/
- group: auth
  href: https://artifacts.apis.io/third-chair/security/third-chair-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/third-chair-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/third-chair/security/third-chair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/third-chair-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usethirdchair.com
- group: docs
  title: ''
  type: Documentation
  url: https://usethirdchair.com/claude
- group: company
  title: ''
  type: Blog
  url: https://usethirdchair.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.usethirdchair.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usethirdchair.com/policies-and-terms/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usethirdchair.com/policies-and-terms/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usethirdchair/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://usethirdchair.com/policies-and-terms/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://usethirdchair.com/policies-and-terms/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://usethirdchair.com/policies-and-terms/privacy-policy
created: '2026-12-24'
description: Third Chair (Watchdog AI Inc. d.b.a. Third Chair, a Y Combinator company) helps music rights holders - record labels, music publishers, distributors, investment funds and artists - find unauthorized and commercial uses of their music across TikTok, Instagram, YouTube, Facebook and X, turn them into enforceable evidence, and choose to enforce, license or take down. It offers monitoring, enforcement, licensing and copyright registration, and a hosted read-only MCP server with a Claude plugin that lets Claude and ChatGPT query a customer's uses, cases, claims and evidence.
image: https://framerusercontent.com/images/YLMeaTNVt3vkD9gUUEGE4IKo.png
layout: provider
mcp_servers:
- description: Third Chair runs a hosted, read-only MCP server so Claude and ChatGPT can query a customer's Third Chair data (detected commercial uses of their music, cases, claims, evidence, outreach threads and do
  name: Third Chair MCP Server
  slug: third-chair
modified: '2026-12-24'
name: Third Chair
nav: Providers
network: true
overview: 'Third Chair is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music IP Monitoring, Copyright Enforcement, Licensing, Record Labels, and Music Publishers.


  Third Chair''s developer surface includes authentication, documentation, engineering blog, and 29 more developer resources.'
plans:
- name: Third Chair Plans Pricing
  plan_count: 0
  slug: third-chair-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Third Chair Rate Limits
  slug: third-chair-rate-limits
scopes:
- name: Third Chair Scopes
  scope_count: 5
  slug: third-chair-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.45
      facet: regulatory
      mean: 15.1
      score: 58.1
      weight: 0.15
    base: 27.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.89
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Third Chair Authentication
  slug: third-chair-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Third Chair Domain Security
  slug: third-chair-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Third Chair Vulnerability Disclosure
  slug: third-chair-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Third Chair Trust Center
  slug: third-chair-trust-center
  summary_line: SOC 2
skill_count: 6
skills:
- name: add-to-case
  slug: third-chair-add-to-case
  url: https://artifacts.apis.io/third-chair/skills/third-chair-add-to-case.md
- name: case-status
  slug: third-chair-case-status
  url: https://artifacts.apis.io/third-chair/skills/third-chair-case-status.md
- name: check-evidence
  slug: third-chair-check-evidence
  url: https://artifacts.apis.io/third-chair/skills/third-chair-check-evidence.md
- name: draft-email-response
  slug: third-chair-draft-email-response
  url: https://artifacts.apis.io/third-chair/skills/third-chair-draft-email-response.md
- name: email-schedule
  slug: third-chair-email-schedule
  url: https://artifacts.apis.io/third-chair/skills/third-chair-email-schedule.md
- name: find-commercial-uses
  slug: third-chair-find-commercial-uses
  url: https://artifacts.apis.io/third-chair/skills/third-chair-find-commercial-uses.md
slug: third-chair
tags:
- Music IP Monitoring
- Copyright Enforcement
- Licensing
- Record Labels
- Music Publishers
- Investment Funds
- Distributor
- Artists
website: https://usethirdchair.com
---
