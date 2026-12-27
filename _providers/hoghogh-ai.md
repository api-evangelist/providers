---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Legal AI Assistant REST API for the Chistara platform.
  name: Chistara API
  slug: chistara-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/hoghogh-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hoghogh-ai/llms/hoghogh-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hoghogh-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/hoghogh-ai/mcp/hoghogh-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hoghogh-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hoghogh-ai/well-known/hoghogh-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hoghogh-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/hoghogh-ai/well-known/hoghogh-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hoghogh-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hoghogh-ai/hosts/hoghogh-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hoghogh-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hoghogh-ai/vendors/hoghogh-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hoghogh-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://hoghogh.ai/academy/support
- group: auth
  title: ''
  type: Security
  url: https://hoghogh.ai/security
- group: commercial
  title: ''
  type: Pricing
  url: https://hoghogh.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://hoghogh.ai/academy/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://hoghogh.ai/guides
- group: company
  title: ''
  type: Blog
  url: https://hoghogh.ai/blog
- group: auth
  href: https://artifacts.apis.io/hoghogh-ai/security/hoghogh-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hoghogh-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hoghogh-ai/security/hoghogh-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoghogh-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hoghogh.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hoghogh.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hoghogh.ai/terms
- group: operate
  title: ''
  type: Contact
  url: https://hoghogh.ai/contact
coverage:
  checked: '2026-11-11'
  detail: Provider site serves a JavaScript shell and the fetched OpenAPI spec appears unrelated, so no owned contract was found.
  evidence:
  - status: 200
    url: https://hoghogh.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: چیستارا (hoghogh.ai) is an Iranian AI-powered legal assistance platform that provides free, automated answers to legal questions based on Iranian law. Users can ask about contracts, inheritance, marriage, and other civil matters, receiving responses citing specific legal articles. The service operates without registration, offering calculators, document drafting assistance, and a searchable database of statutes and case law. It aims to increase public access to legal information through conversational AI.
image: https://hoghogh.ai/og-chistara-v2.png
layout: provider
mcp_servers:
- description: Remote MCP server at hoghogh.ai.
  name: چیستارا MCP Server
  slug: hoghogh-ai-mcp-yml
modified: '2026-11-11'
name: چیستارا
nav: Providers
network: true
overview: 'چیستارا is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Artificial Intelligence, Iran, and Legal Aid.


  چیستارا''s developer surface includes support, pricing, getting-started guide, documentation, engineering blog, and 14 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 20.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 76.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - iran
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hoghogh-ai/hoghogh-ai-2026-12-08T214831.png
security:
- kind: domain-security
  name: چیستارا Domain Security
  slug: hoghogh-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: چیستارا Vulnerability Disclosure
  slug: hoghogh-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hoghogh-ai
tags:
- Company
- Legal Tech
- Artificial Intelligence
- Iran
- Legal Aid
website: https://hoghogh.ai/
---
