---
access_model:
  confidence: high
  label: Paid
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://heycactus.ai/pricing
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Cactus MCP servers - a team endpoint (OAuth) for setting up and querying a product, and a public no-login endpoint per published help center for searching and reading its pages.
  name: Cactus API
  slug: cactus-api
artifact_total: 6
common:
- group: auth
  title: ''
  type: Compliance
  url: https://heycactus.ai/security
- group: agent
  href: https://artifacts.apis.io/heycactus-ai/mcp/heycactus-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heycactus-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/heycactus-ai/integrations/heycactus-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/heycactus-ai-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://heycactus.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/heycactus-ai/security/heycactus-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/heycactus-ai-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/heycactus-ai/plans/heycactus-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heycactus-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/heycactus-ai/conformance/heycactus-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heycactus-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heycactus-ai/llms/heycactus-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heycactus-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/heycactus-ai/a2a/heycactus-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/heycactus-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/heycactus-ai/well-known/heycactus-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heycactus-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/heycactus-ai/well-known/heycactus-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heycactus-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/heycactus-ai/hosts/heycactus-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/heycactus-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/heycactus-ai/vendors/heycactus-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/heycactus-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hey-cactus
- group: operate
  title: ''
  type: ChangeLog
  url: https://heycactus.ai/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://heycactus.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/heycactus-ai/security/heycactus-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heycactus-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heycactus-ai/security/heycactus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heycactus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heycactus.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://heycactus.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://heycactus.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heycactus.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heycactus.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://heycactus.ai/security
- group: company
  title: ''
  type: About
  url: https://heycactus.ai/about
- group: agent
  title: ''
  type: MCP
  url: https://heycactus.ai/mcp
- group: company
  title: ''
  type: Blog
  url: https://heycactus.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.heycactus.ai/
- group: operate
  title: ''
  type: Contact
  url: https://heycactus.ai/contact
created: '2026-11-11'
description: Writes and updates your help center from your code, and answers your customers and their agents. Cactus learns a product from its codebase, answers its customers live on its help site, in a messenger, in Slack and over MCP, and keeps its help site and changelog current with every release. Plans are priced by answers, never by seats, with a 14-day free Pro trial and no card needed.
image: https://heycactus.ai/images/share.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.heycactus.ai requiring OAuth.
  name: Cactus MCP servers
  slug: cactus-mcp-servers
modified: '2026-11-11'
name: Cactus
nav: Providers
network: true
overview: 'Cactus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Support, Help Center, Documentation, and Automation.


  Cactus'' developer surface includes getting-started guide, changelog, API reference, documentation, pricing, engineering blog, signup flow, and 22 more developer resources.'
plans:
- name: Cactus Plans Pricing
  plan_count: 2
  slug: heycactus-ai-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 29.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.38
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.0
  facets:
    access_clarity: 66.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heycactus-ai/heycactus-ai-2026-12-08T214515.png
security:
- kind: domain-security
  name: Cactus Domain Security
  slug: heycactus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Cactus Vulnerability Disclosure
  slug: heycactus-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cactus Trust Center
  slug: heycactus-ai-trust-center
  summary_line: SOC 2
slug: heycactus-ai
tags:
- Artificial Intelligence
- Support
- Help Center
- Documentation
- Automation
- Company
website: https://heycactus.ai/
---
