---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for Strive Worksheets. It lets an AI assistant create a printable, editable worksheet, quiz or test with an answer key from a description or pasted LaTeX, and revi
  name: Strive Worksheets MCP Server
  slug: strive-worksheets-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/strive-math/plans/strive-math-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strive-math-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/strive-math/authentication/strive-math-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strive-math-authentication.yml
- group: auth
  href: https://artifacts.apis.io/strive-math/scopes/strive-math-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/strive-math-scopes.yml
- group: design
  href: https://artifacts.apis.io/strive-math/conformance/strive-math-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strive-math-conformance.yml
- group: agent
  href: https://artifacts.apis.io/strive-math/llms/strive-math-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strive-math-llms.txt
- group: build
  href: https://artifacts.apis.io/strive-math/mcp/strive-math-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/strive-math-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/strive-math/well-known/strive-math-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strive-math-well-known.yml
- group: other
  href: https://artifacts.apis.io/strive-math/hosts/strive-math-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/strive-math-hosts.yml
- group: build
  href: https://artifacts.apis.io/strive-math/integrations/strive-math-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/strive-math-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/strive-math/vendors/strive-math-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/strive-math-vendors.yml
- group: build
  href: https://artifacts.apis.io/strive-math/packages/strive-math-packages.yml
  title: ''
  type: SDKs
  url: packages/strive-math-packages.yml
- group: build
  href: https://artifacts.apis.io/strive-math/packages/strive-math-packages.yml
  title: ''
  type: Packages
  url: packages/strive-math-packages.yml
- group: auth
  href: https://artifacts.apis.io/strive-math/security/strive-math-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strive-math-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.strivemath.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.strivemath.com/pdf/docs
- group: company
  title: ''
  type: Blog
  url: https://www.strivemath.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.strivemath.com/other/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.strivemath.com/pdf/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StriveMath
created: '2026-12-23'
description: Strive Math (Strive Education Pte. Limited, Singapore; Y Combinator S21) teaches math and coding to children and teenagers in live 1-on-1 online classes. It also runs Strive Worksheets, which creates printable, editable worksheets, quizzes and tests with answer keys from a chat, published as a remote MCP server for Claude (OAuth via a Strive account) and as an app in the ChatGPT app directory.
image: https://images.strivemath.com/images/social/og-default.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.strivemath.org over streamable HTTP requiring OAuth; 2 tools listed.
  name: Strive Worksheets MCP server
  slug: strive
modified: '2026-12-23'
name: Strive Math
nav: Providers
network: true
overview: 'Strive Math is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Mathematics, and Coding Education.


  Strive Math''s developer surface includes authentication, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Strive Math Plans Pricing
  plan_count: 1
  slug: strive-math-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Strive Math Rate Limits
  slug: strive-math-rate-limits
scopes:
- name: Strive Math Scopes
  scope_count: 3
  slug: strive-math-scopes
  summary_line: 3 scopes
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 18.4
      score: 32.4
      weight: 0.15
    base: 23.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.25
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Strive Math Authentication
  slug: strive-math-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Strive Math Domain Security
  slug: strive-math-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: strive-math
tags:
- Company
- Education
- EdTech
- Mathematics
- Coding Education
- MCP
- Worksheets
- Tutoring
website: https://www.strivemath.com/
---
