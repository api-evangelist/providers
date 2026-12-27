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
    agent_skills: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BNex platform documentation provides API reference for WhatsApp Business integration, messaging, and MCP features.
  name: BNex API
  slug: bnex-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ziync-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ziync-com/llms/ziync-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ziync-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ziync-com/well-known/ziync-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ziync-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ziync-com/hosts/ziync-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ziync-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ziync.com/bnex/guides/whatsapp-shared-inbox-guide
- group: auth
  href: https://artifacts.apis.io/ziync-com/security/ziync-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ziync-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ziync.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ziync.com/bnex/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ziync.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ziync.com/terms
- group: company
  title: ''
  type: Blog
  url: https://ziync.com/blogs
coverage:
  checked: '2026-11-29'
  detail: Documentation pages are HTML rendered without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://ziync.com/bnex/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Ziync is a custom React and Next.js development agency based in Chennai, India. They offer web design, UI/UX, SEO, paid advertising, AI automation, digital strategy, and event management services. Their platform BNex provides tools and documentation for clients. The company focuses on high‑performance websites, MVPs, and enterprise web applications, leveraging modern JavaScript frameworks to deliver scalable digital solutions.
image: https://www.ziync.com/og-image.jpg
layout: provider
modified: '2026-11-29'
name: Ziync
nav: Providers
network: true
overview: 'Ziync is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Web Development, React, Next.js, AI Automation, and Digital Strategy.


  Ziync''s developer surface includes getting-started guide, documentation, engineering blog, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ziync Domain Security
  slug: ziync-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ziync-com
tags:
- Web Development
- React
- Next.js
- AI Automation
- Digital Strategy
website: https://ziync.com/
---
