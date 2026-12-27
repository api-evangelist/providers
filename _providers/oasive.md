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
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/oasive/plans/oasive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oasive-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/oasive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/oasive/llms/oasive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oasive-llms.txt
- group: other
  href: https://artifacts.apis.io/oasive/a2a/oasive-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/oasive-a2a.yml
- group: agent
  href: https://artifacts.apis.io/oasive/well-known/oasive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oasive-well-known.yml
- group: other
  href: https://artifacts.apis.io/oasive/hosts/oasive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oasive-hosts.yml
- group: other
  href: https://artifacts.apis.io/oasive/vendors/oasive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oasive-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://oasive.ai/security
- group: auth
  href: https://artifacts.apis.io/oasive/security/oasive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oasive-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oasive/security/oasive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oasive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oasive.ai
- group: start
  title: ''
  type: Login
  url: https://app.oasive.ai/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://oasive.ai/start-trial
- group: commercial
  title: ''
  type: Pricing
  url: https://oasive.ai/pricing.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oasive.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oasive.ai/terms
- group: company
  title: ''
  type: Blog
  url: https://oasive.ai/research
- group: company
  title: ''
  type: Newsroom
  url: https://oasive.ai/news
- group: operate
  title: ''
  type: Contact
  url: https://oasive.ai/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oasive
- group: company
  title: ''
  type: About
  url: https://oasive.ai/about
- group: other
  title: ''
  type: Subprocessors
  url: https://oasive.ai/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://oasive.ai/security
- group: other
  title: ''
  type: DataResidency
  url: https://oasive.ai/security
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://oasive.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://oasive.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: 'Oasive''s own llms.txt and agent card state it offers no public API or MCP server (public_api: false); its products are browser-only apps at app.oasive.ai and munis.oasive.ai whose API is called server-to-server, and the munis /api/graphql and /api/mcp paths answer 401 to every request, including the control.'
  evidence:
  - status: 200
    url: https://www.oasive.ai/llms.txt
  - status: 200
    url: https://oasive.ai/.well-known/agent.json
  - status: 200
    url: https://oasive.ai/security
  - status: 401
    url: https://munis.oasive.ai/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Oasive, Inc. (Delaware; backed by Y Combinator) builds browser-based research software for institutional fixed income investors, with three products: Oasive Municipal Credit Research (Oasive Munis, munis.oasive.ai) for news monitoring, board-meeting summaries, obligor pages and watchlists on municipal credits; Oasive Agency MBS Analytics for collateral and prepayment analysis, pool screening and relative value; and Oasive Macro & Rates Research for AI-written daily research and reports. Oasive states it does not offer a public API or MCP server; it publishes an llms.txt, Markdown twins of its pages, a legacy agent card, an Agentic Resource Discovery catalog and an Agent Skill for AI agents.'
image: https://oasive.ai/opengraph-image
layout: provider
modified: '2026-12-23'
name: Oasive
nav: Providers
network: true
overview: 'Oasive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fixed Income, Municipal Bonds, Mortgage-Backed Securities, and Financial Research.


  Oasive''s developer surface includes signup flow, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Oasive Plans Pricing
  plan_count: 3
  slug: oasive-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.87
      facet: regulatory
      mean: 20.6
      score: 39.7
      weight: 0.15
    base: 21.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 9.5
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 39.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oasive Domain Security
  slug: oasive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oasive Vulnerability Disclosure
  slug: oasive-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: oasive-product-guide
  slug: oasive-product-guide
  url: https://artifacts.apis.io/oasive/skills/oasive-product-guide.md
slug: oasive
tags:
- Company
- Fixed Income
- Municipal Bonds
- Mortgage-Backed Securities
- Financial Research
- Investment Research
- Artificial Intelligence
- Y Combinator
website: https://www.oasive.ai
---
