---
access_model:
  confidence: high
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
  score: 26.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Public, read-only, unauthenticated remote MCP server (Streamable HTTP, JSON-RPC 2.0) whose tools answer questions about ZivTrack from its published pages: product overview, plans and prices, coaching '
  name: ZivTrack MCP Server
  slug: zivtrack-mcp-server
- description: Public, read-only A2A 1.0 agent over JSON-RPC (SendMessage, GetAgentCard) giving the same published answers about ZivTrack as the MCP server, synchronous with no tasks, streaming or push.
  name: ZivTrack A2A Agent
  slug: zivtrack-a2a-agent
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/zivtrack-com/plans/zivtrack-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zivtrack-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/zivtrack-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zivtrack-com/conventions/zivtrack-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zivtrack-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zivtrack-com/authentication/zivtrack-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zivtrack-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/zivtrack-com/conformance/zivtrack-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zivtrack-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zivtrack-com/llms/zivtrack-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zivtrack-com-llms.txt
- group: other
  href: https://artifacts.apis.io/zivtrack-com/a2a/zivtrack-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zivtrack-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zivtrack-com/mcp/zivtrack-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zivtrack-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zivtrack-com/well-known/zivtrack-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zivtrack-com-security.txt
- group: agent
  href: https://artifacts.apis.io/zivtrack-com/well-known/zivtrack-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zivtrack-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zivtrack-com/hosts/zivtrack-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zivtrack-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zivtrack-com/vendors/zivtrack-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zivtrack-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.zivtrack.com/register
- group: auth
  title: ''
  type: Security
  url: https://zivtrack.com/security
- group: auth
  href: https://artifacts.apis.io/zivtrack-com/security/zivtrack-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zivtrack-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zivtrack-com/security/zivtrack-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zivtrack-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zivtrack.com/
- group: company
  title: ''
  type: Blog
  url: https://zivtrack.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zivtrack.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zivtrack.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zivtrack.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://zivtrack.com/contact-us
- group: docs
  title: ''
  type: Documentation
  url: https://zivtrack.com/academy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://zivtrack.com/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://zivtrack.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://zivtrack.com/privacy-policy
created: '2026-12-24'
description: ZivTrack is a daily client check-in app for therapists, counselors and coaches, from SAGG LLC in Missoula, Montana. A practitioner writes a short daily check-in, called a Ziv, each client answers it on the iPhone or Android app, and the practitioner reviews the answers and trends before the next session. For agents, ZivTrack publishes a public, read-only, unauthenticated remote MCP server and an A2A agent that answer questions from its published pages (overview, pricing, coaching, FAQ, contact), plus llms.txt, an RFC 9727 API catalog and an Agent Skill. No public API to the practitioner application is documented.
image: https://zivtrack.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at zivtrack.com over streamable HTTP; 8 tools listed.
  name: ZivTrack MCP server
  slug: zivtrack
modified: '2026-12-24'
name: ZivTrack
nav: Providers
network: true
overview: 'ZivTrack is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Therapy, Coaching, and Client Check-Ins.


  ZivTrack''s developer surface includes authentication, signup flow, engineering blog, pricing, support, documentation, and 20 more developer resources.'
plans:
- name: ZivTrack Plans Pricing
  plan_count: 3
  slug: zivtrack-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: ZivTrack Rate Limits
  slug: zivtrack-com-rate-limits
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.27
      facet: regulatory
      mean: 12.1
      score: 33.9
      weight: 0.15
    base: 31.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.51
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ZivTrack Authentication
  slug: zivtrack-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ZivTrack Domain Security
  slug: zivtrack-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ZivTrack Vulnerability Disclosure
  slug: zivtrack-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: zivtrack-site
  slug: zivtrack-com-zivtrack-site
  url: https://artifacts.apis.io/zivtrack-com/skills/zivtrack-com-zivtrack-site.md
slug: zivtrack-com
tags:
- Company
- Mental Health
- Therapy
- Coaching
- Client Check-Ins
- Practice Management
- MCP
- A2A
- Agents
website: https://zivtrack.com/
---
