---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Gigaverse AI Agentic Access
  operation_count: 4
  slug: gigaverse-ai-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Public API for AI agents to discover Gigaverse and initiate retirement-account signups.
  name: Gigaverse Agent API
  slug: gigaverse-agent-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/gigaverse-ai/agentic-access/gigaverse-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gigaverse-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gigaverse-ai/plans/gigaverse-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gigaverse-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gigaverse-ai/rules/gigaverse-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gigaverse-ai-rules.yml
- group: start
  href: https://artifacts.apis.io/gigaverse-ai/sandbox/gigaverse-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gigaverse-ai-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://gigaverse.ai/security
- group: design
  href: https://artifacts.apis.io/gigaverse-ai/errors/gigaverse-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gigaverse-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gigaverse-ai/conformance/gigaverse-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gigaverse-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gigaverse-ai/llms/gigaverse-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gigaverse-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/gigaverse-ai/mcp/gigaverse-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gigaverse-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gigaverse-ai/well-known/gigaverse-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gigaverse-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gigaverse-ai/hosts/gigaverse-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gigaverse-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gigaverse-ai/vendors/gigaverse-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gigaverse-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gigaverse.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://gigaverse.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gigaverse.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://gigaverse.ai/press
- group: start
  title: ''
  type: Login
  url: https://web.gigaverse.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://gigaverse.ai/team/jc-harrington
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gigaverse.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://gigaverse.ai/developers/docs
- group: auth
  href: https://artifacts.apis.io/gigaverse-ai/security/gigaverse-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gigaverse-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gigaverse-ai/security/gigaverse-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gigaverse-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gigaverse-ai/security/gigaverse-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigaverse-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gigaverse.ai/
- group: company
  title: ''
  type: Blog
  url: https://gigaverse.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://gigaverse.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://gigaverse.ai/download
created: '2026-11-10'
description: Gigaverse AI provides tax and retirement solutions tailored for gig economy workers, offering a mobile app and web platform that automates quarterly tax calculations, retirement savings, and financial planning. The service targets drivers, freelancers, and independent contractors, supporting multiple languages and integrating with employer and platform partners. Users can sign up for free, access tools like mileage deduction calculators, and manage portable retirement accounts such as Solo 401(k) and SEP IRA, all without traditional W‑2 employment constraints.
image: https://gigaverse.ai/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at gigaverse.ai.
  name: Gigaverse AI MCP Server
  slug: gigaverse-ai-mcp-yml
modified: '2026-11-10'
name: Gigaverse AI
nav: Providers
network: true
overview: 'Gigaverse AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Gig Economy, Tax, Retirement, and Mobile App.


  The Gigaverse AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Gigaverse AI''s developer surface includes sandbox, API reference, engineering blog, pricing, getting-started guide, and 22 more developer resources.'
plans:
- name: Gigaverse AI Plans Pricing
  plan_count: 5
  slug: gigaverse-ai-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Gigaverse AI API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: gigaverse-ai-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 35.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.62
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 78.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gigaverse-ai/gigaverse-ai-2026-12-08T212336.png
security:
- kind: domain-security
  name: Gigaverse AI Domain Security
  slug: gigaverse-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gigaverse AI Vulnerability Disclosure
  slug: gigaverse-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Gigaverse AI Trust Center
  slug: gigaverse-ai-trust-center
  summary_line: SOC 2, GDPR
slug: gigaverse-ai
tags:
- Fintech
- Gig Economy
- Tax
- Retirement
- Mobile App
website: https://gigaverse.ai/
---
