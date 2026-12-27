---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Solve Intelligence's first-party remote Model Context Protocol server. A streamable-HTTP MCP endpoint, authorized with OAuth against the company's own authorization server, that exposes patent and non
  name: Solve MCP
  slug: solve-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/solve-intelligence/rate-limits/solve-intelligence-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solve-intelligence-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/solve-intelligence/security/solve-intelligence-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/solve-intelligence-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/solve-intelligence/security/solve-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solve-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.solveintelligence.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.solveintelligence.com/blog/post/solve-intelligence-mcp-server-now-available-in-claude-2
- group: company
  title: ''
  type: Blog
  url: https://www.solveintelligence.com/blog
- group: start
  title: ''
  type: Login
  url: https://copilot.solveintelligence.com/
- group: operate
  title: ''
  type: Support
  url: https://www.solveintelligence.com/book-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solveintelligence.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solveintelligence.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.solveintelligence.com/security
- group: auth
  href: https://artifacts.apis.io/solve-intelligence/conformance/solve-intelligence-conformance.yml
  title: ''
  type: Compliance
  url: conformance/solve-intelligence-conformance.yml
- group: design
  href: https://artifacts.apis.io/solve-intelligence/conformance/solve-intelligence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solve-intelligence-conformance.yml
- group: agent
  href: https://artifacts.apis.io/solve-intelligence/well-known/solve-intelligence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solve-intelligence-well-known.yml
- group: agent
  href: https://artifacts.apis.io/solve-intelligence/llms/solve-intelligence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solve-intelligence-llms.txt
- group: build
  href: https://artifacts.apis.io/solve-intelligence/packages/solve-intelligence-packages.yml
  title: ''
  type: Packages
  url: packages/solve-intelligence-packages.yml
- group: commercial
  href: https://artifacts.apis.io/solve-intelligence/plans/solve-intelligence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solve-intelligence-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/solve-intelligence/terms/solve-intelligence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solve-intelligence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solve-intelligence/privacy/solve-intelligence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solve-intelligence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solve-intelligence/compliance/solve-intelligence-compliance.yml
  title: ''
  type: Attestations
  url: compliance/solve-intelligence-compliance.yml
- group: other
  href: https://artifacts.apis.io/solve-intelligence/eligibility/solve-intelligence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solve-intelligence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/solve-intelligence/ai-preferences/solve-intelligence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/solve-intelligence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/solve-intelligence/data-license/solve-intelligence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/solve-intelligence-data-license.yml
created: '2026-08-28'
description: 'Solve Intelligence builds AI-native software for patent attorneys and intellectual property teams. Its Patent Copilot is an in-browser document editor, comparable to a word processor, with an AI assistant purpose-built for the patent lifecycle: application drafting, claim drafting, office action response and prosecution, invention harvesting and disclosure enhancement, claim and invalidity charting, prior-art and freedom-to-operate searching, infringement and validity analysis, standard-essential patent mapping, patent translation and proofreading. The company was founded by patent attorneys, AI researchers and software engineers, is used by hundreds of law firms and in-house IP teams across six continents, and has raised roughly $55M from Y Combinator, Microsoft, Thomson Reuters, 20VC, Operator Collective and Visionaries. Its public machine-readable surface is a first-party remote Model Context Protocol server, "Solve MCP", which brings global patent literature, non-patent
  literature, jurisdictional legal texts and case law, and SEP standard documentation into an agent session for subscribers.'
image: https://cdn.prod.website-files.com/6a3bc5ce3cbfe3ee9f91aa1c/6a8c37735149fe1094ae44a6_solveai-opengraph-2026-08.jpg
layout: provider
mcp_servers:
- description: Solve Intelligence publishes a first-party remote MCP server that exposes a slice of its Patent Copilot research surface to MCP clients. It is the only machine-callable API surface the company publish
  name: Solve MCP
  slug: solve-mcp
modified: '2026-08-28'
name: Solve Intelligence
nav: Providers
network: true
overview: 'Solve Intelligence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Intellectual Property, and Patents.


  Solve Intelligence''s developer surface includes documentation, engineering blog, support, and 20 more developer resources.'
plans:
- name: Solve Intelligence Plans Pricing
  plan_count: 0
  slug: solve-intelligence-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Solve Intelligence Rate Limits
  slug: solve-intelligence-rate-limits
scopes:
- name: Solve Intelligence Scopes
  scope_count: 2
  slug: solve-intelligence-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 15.1
      score: 36.6
      weight: 0.15
    base: 28.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.64
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 31.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solve-intelligence/solve-intelligence-2026-09-02T160137.png
security:
- kind: authentication
  name: Solve Intelligence Authentication
  slug: solve-intelligence-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Solve Intelligence Domain Security
  slug: solve-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Solve Intelligence Trust Center
  slug: solve-intelligence-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: solve-intelligence
tags:
- Company
- Legal
- Legal Tech
- Intellectual Property
- Patents
- Artificial Intelligence
- Document Generation
- Search
- MCP
- Agents
website: https://www.solveintelligence.com/
---
