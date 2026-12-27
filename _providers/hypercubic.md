---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hopper, Hypercubic's desktop IDE for z/OS engineers, runs a local MCP server so AI tools on the same laptop (Claude Code, Codex, Pi or any MCP client) can use the same mainframe operations as the in-a
  name: Hopper MCP Server
  slug: hopper-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/hypercubic/plans/hypercubic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypercubic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hypercubic/changelog/hypercubic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hypercubic-changelog.yml
- group: design
  href: https://artifacts.apis.io/hypercubic/conventions/hypercubic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hypercubic-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hypercubic/authentication/hypercubic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hypercubic-authentication.yml
- group: design
  href: https://artifacts.apis.io/hypercubic/lifecycle/hypercubic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hypercubic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hypercubic/conformance/hypercubic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hypercubic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hypercubic/llms/hypercubic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypercubic-llms.txt
- group: other
  href: https://artifacts.apis.io/hypercubic/a2a/hypercubic-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hypercubic-a2a.yml
- group: auth
  href: https://artifacts.apis.io/hypercubic/well-known/hypercubic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypercubic-security.txt
- group: auth
  href: https://artifacts.apis.io/hypercubic/well-known/hypercubic-hypercubic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypercubic-hypercubic-security.txt
- group: agent
  href: https://artifacts.apis.io/hypercubic/well-known/hypercubic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hypercubic-well-known.yml
- group: other
  href: https://artifacts.apis.io/hypercubic/hosts/hypercubic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypercubic-hosts.yml
- group: build
  href: https://artifacts.apis.io/hypercubic/integrations/hypercubic-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hypercubic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hypercubic/vendors/hypercubic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypercubic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hypercubic/security/hypercubic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hypercubic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hypercubic/security/hypercubic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypercubic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hypercubic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hypercubic.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hypercubic.ai/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.hypercubic.ai/release-notes
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.hypercubic.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.hypercubic.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.hypercubic.ai/newsroom
- group: auth
  title: ''
  type: Security
  url: https://www.hypercubic.ai/security
- group: operate
  title: ''
  type: Contact
  url: https://www.hypercubic.ai/contact
- group: company
  title: ''
  type: About
  url: https://www.hypercubic.ai/company
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/hypercubic
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hypercubic.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hypercubic.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hypercubic-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/hypercubic_ai
coverage:
  checked: '2026-12-16'
  detail: Hypercubic's only programmable surface is Hopper's local-only MCP server (127.0.0.1), documented in prose at docs.hypercubic.ai/using-hopper/mcp without a tool list or schema; no OpenAPI, AsyncAPI, GraphQL, proto or WSDL is published on the docs or website hosts, and api.hypercubic.ai does not resolve.
  evidence:
  - status: 200
    url: https://docs.hypercubic.ai/using-hopper/mcp
  - status: 200
    url: https://docs.hypercubic.ai/llms-full.txt
  - status: 404
    url: https://docs.hypercubic.ai/openapi.json
  - status: 404
    url: https://www.hypercubic.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Hypercubic is an AI-native platform for enterprises and governments to operate and modernize mission-critical mainframe and COBOL systems. Its products include Hopper, an agentic desktop IDE for z/OS engineers that combines a TN3270 host session, dataset and job browsers, an editor, an incident watcher and an AI agent (with MCP support); HyperLoop for verification-driven code migration and re-architecture; HyperDocs for automated system discovery and source-grounded documentation; and HyperTwin for capturing and operationalizing institutional knowledge. Hypercubic is backed by Y Combinator.
image: https://www.hypercubic.ai/assets/og-image.webp
layout: provider
modified: '2026-12-16'
name: Hypercubic
nav: Providers
network: true
overview: 'Hypercubic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mainframe, COBOL, Modernization, and Artificial Intelligence.


  Hypercubic''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, and 26 more developer resources.'
plans:
- name: Hypercubic Plans Pricing
  plan_count: 1
  slug: hypercubic-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Hypercubic Rate Limits
  slug: hypercubic-rate-limits
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 26.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.4
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hypercubic Authentication
  slug: hypercubic-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hypercubic Domain Security
  slug: hypercubic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hypercubic Vulnerability Disclosure
  slug: hypercubic-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hypercubic
tags:
- Company
- Mainframe
- COBOL
- Modernization
- Artificial Intelligence
- AI Agents
- z/OS
- Developer Tools
- Legacy Systems
website: https://www.hypercubic.ai/
---
