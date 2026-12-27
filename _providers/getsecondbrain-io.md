---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
- description: Remote streamable-HTTP MCP server that lets a connected AI app search and read notes, follow links and tags, save, update, append to and link notes, move notes to the trash, and list and use the user'
  name: Second Brain MCP Server
  slug: second-brain-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/getsecondbrain-io/rate-limits/getsecondbrain-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getsecondbrain-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getsecondbrain-io/plans/getsecondbrain-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getsecondbrain-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/getsecondbrain-io/changelog/getsecondbrain-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getsecondbrain-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/getsecondbrain-io/conventions/getsecondbrain-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getsecondbrain-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/bhushan/getsecondbrain.io/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/getsecondbrain-io/security/getsecondbrain-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getsecondbrain-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getsecondbrain-io/authentication/getsecondbrain-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getsecondbrain-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getsecondbrain-io/scopes/getsecondbrain-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getsecondbrain-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/getsecondbrain-io/conformance/getsecondbrain-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getsecondbrain-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getsecondbrain-io/llms/getsecondbrain-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getsecondbrain-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/getsecondbrain-io/well-known/getsecondbrain-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsecondbrain-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsecondbrain-io/hosts/getsecondbrain-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getsecondbrain-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/getsecondbrain-io/integrations/getsecondbrain-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getsecondbrain-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getsecondbrain-io/vendors/getsecondbrain-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getsecondbrain-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getsecondbrain-io/security/getsecondbrain-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsecondbrain-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getsecondbrain.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.getsecondbrain.io/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/bhushan/getsecondbrain.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getsecondbrain.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getsecondbrain.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.getsecondbrain.io/privacy
created: '2026-12-25'
description: Second Brain is a hosted notes service that keeps a person's notes as one linked network of markdown notes which every AI app they connect can search, read and add to through a single remote MCP address. Claude, Claude Code, ChatGPT, Cursor, VS Code, Codex, Gemini CLI and any MCP client sign in with OAuth, pick a workspace and get read or read-and-write access; reusable skills are shared across apps. It is free during beta and open source under AGPL-3.0.
image: https://www.getsecondbrain.io/og/social.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.getsecondbrain.io over streamable HTTP requiring OAuth; 12 tools listed.
  name: Second Brain MCP Server
  slug: io-getsecondbrain-second-brain
modified: '2026-12-25'
name: Second Brain
nav: Providers
network: true
overview: 'Second Brain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Memory, Notes, and Knowledge Management.


  Second Brain''s developer surface includes changelog, authentication, signup flow, and 18 more developer resources.'
plans:
- name: Second Brain Plans Pricing
  plan_count: 1
  slug: getsecondbrain-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Second Brain Rate Limits
  slug: getsecondbrain-io-rate-limits
scopes:
- name: Second Brain Scopes
  scope_count: 3
  slug: getsecondbrain-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    base: 27.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.45
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Second Brain Authentication
  slug: getsecondbrain-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Second Brain Domain Security
  slug: getsecondbrain-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Second Brain Vulnerability Disclosure
  slug: getsecondbrain-io-vulnerability-disclosure
  summary_line: contact published
slug: getsecondbrain-io
tags:
- Company
- MCP
- AI Memory
- Notes
- Knowledge Management
- Open Source
website: https://www.getsecondbrain.io/
---
