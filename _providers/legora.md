---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: 'Legora aOS is the company''s agentic operating system for legal work, connecting information, communication, and execution across Agent, Monitors, Lists, Legal Research, Tabular Review, Workflows, and '
  name: Legora aOS
  slug: legora-aos
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/legora/security/legora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://legora.com
- group: other
  title: ''
  type: Product
  url: https://legora.com/product
- group: other
  title: ''
  type: Customers
  url: https://legora.com/customers
- group: company
  title: ''
  type: Newsroom
  url: https://legora.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://legora.com/careers
- group: start
  title: ''
  type: BookDemo
  url: https://legora.com/book-a-demo
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.legora.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wearelegora/
- group: other
  title: ''
  type: X
  url: https://x.com/WeAreLegora
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@WeAreLegora
- group: company
  title: ''
  type: Blog
  url: https://legora.com/newsroom
- group: other
  href: https://artifacts.apis.io/legora/compliance/legora-compliance.yml
  title: ''
  type: Attestations
  url: compliance/legora-compliance.yml
created: '2026-05-24'
description: Legora is a Stockholm- and London-based legal AI company (formerly Leya) building a collaborative AI workspace for lawyers. The platform is centered on Legora aOS, an agentic operating system that connects information, communication, and the execution of legal work across Agent, Monitors, Lists, Legal Research, Tabular Review, Workflows, and the client-facing Portal, with Word and Outlook add-ins, an Editor, and a mobile app. Legora is sold to elite law firms and in-house legal teams via enterprise contracts; customers include Mannheimer Swartling, Goodwin Procter, Cleary Gottlieb, Linklaters, Bird & Bird, and HWL Ebsworth, with 400+ firms across 40+ countries. There is no public, self-serve developer API, SDK, or open-source release; integrations are arranged through enterprise sales and partnership engagements, and the platform runs on Azure OpenAI Service with SOC 2 Type II, ISO 27001, ISO 42001, GDPR, and HIPAA controls.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/legora.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.legora.com over HTTP.
  name: Legora MCP Server
  slug: legora
modified: '2026-05-24'
name: Legora
nav: Providers
network: true
overview: 'Legora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Legal Tech, Law Firms, Legal Research, and Collaborative AI.


  Legora''s developer surface includes YouTube channel, engineering blog, and 11 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.9
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/legora/legora-2026-06-20T184410.png
security:
- kind: domain-security
  name: Legora Domain Security
  slug: legora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: legora
tags:
- Artificial Intelligence
- Legal Tech
- Law Firms
- Legal Research
- Collaborative AI
- AI Agents
- Document Review
- Drafting
- Workflows
- Mergers and Acquisitions
- Litigation
- Enterprise
- Stockholm
website: https://legora.com
---
