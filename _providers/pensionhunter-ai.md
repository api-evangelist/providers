---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: PensionHunter Agentic Access
  operation_count: 11
  slug: pensionhunter-ai-agentic-access
  summary_line: 11 operations · 9 acting
api_count: 1
apis:
- baseURL: https://mcp.pensionhunter.ai
  baseurl_source: declared
  description: The Tools API from PensionHunter — 11 operation(s) for tools.
  name: PensionHunter Tools API
  slug: pensionhunter-ai-tools-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/pensionhunter-ai/agentic-access/pensionhunter-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pensionhunter-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pensionhunter-ai/plans/pensionhunter-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pensionhunter-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pensionhunter-ai/rules/pensionhunter-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pensionhunter-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/pensionhunter-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/pensionhunter-ai/security/pensionhunter-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pensionhunter-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/pensionhunter-ai/errors/pensionhunter-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pensionhunter-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pensionhunter-ai/conformance/pensionhunter-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pensionhunter-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pensionhunter-ai/llms/pensionhunter-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pensionhunter-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/pensionhunter-ai/mcp/pensionhunter-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pensionhunter-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pensionhunter-ai/mcp/pensionhunter-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pensionhunter-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pensionhunter-ai/well-known/pensionhunter-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pensionhunter-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/pensionhunter-ai/well-known/pensionhunter-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pensionhunter-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pensionhunter-ai/hosts/pensionhunter-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pensionhunter-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pensionhunter-ai/vendors/pensionhunter-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pensionhunter-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://pensionhunter.ai/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pensionhunter.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://pensionhunter.ai/help
- group: operate
  title: ''
  type: StatusPage
  url: https://pensionhunter.ai/status
- group: start
  title: ''
  type: SignUp
  url: https://pensionhunter.ai/register
- group: operate
  title: ''
  type: Roadmap
  url: https://pensionhunter.ai/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pensionhunter.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pensionhunter.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://pensionhunter.ai/press
- group: docs
  title: ''
  type: Documentation
  url: https://pensionhunter.ai/guides
- group: company
  title: ''
  type: Blog
  url: https://pensionhunter.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://pensionhunter.ai/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PensionHunter
- group: auth
  href: https://artifacts.apis.io/pensionhunter-ai/security/pensionhunter-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pensionhunter-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pensionhunter-ai/security/pensionhunter-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pensionhunter-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pensionhunter.ai/
created: '2026-11-20'
description: PensionHunter helps individuals who have worked abroad discover and claim lost pension benefits. The free online check identifies which countries may hold a pension and provides official routes to verify each. PensionHunter offers a full refund if no material pension is found, emphasizing a no‑risk service for expatriates seeking their retirement funds.
image: https://pensionhunter.ai/og-image-v42.png?v=42
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pensionhunter.ai.
  name: PensionHunter MCP Server
  slug: pensionhunter-ai-mcp-yml
modified: '2026-11-20'
name: PensionHunter
nav: Providers
network: true
overview: 'PensionHunter publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Tools API. Tagged areas include Finance, Pensions, Expatriates, Retirement, and Software-as-a-Service.


  The PensionHunter catalog on APIs.io includes 1 Spectral governance ruleset.


  PensionHunter''s developer surface includes support, signup flow, pricing, documentation, engineering blog, API reference, and 24 more developer resources.'
plans:
- name: PensionHunter Plans Pricing
  plan_count: 3
  slug: pensionhunter-ai-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: PensionHunter API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: pensionhunter-ai-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.66
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 25.0
    discoverability: 86.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PensionHunter Domain Security
  slug: pensionhunter-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PensionHunter Vulnerability Disclosure
  slug: pensionhunter-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: pensionhunter-ai-get-pension-report
  slug: pensionhunter-ai-get-pension-report
  url: https://artifacts.apis.io/pensionhunter-ai/skills/pensionhunter-ai-get-pension-report.md
slug: pensionhunter-ai
tags:
- Finance
- Pensions
- Expatriates
- Retirement
- Software-as-a-Service
website: https://pensionhunter.ai/
---
