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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Blueberry provides AI‑driven marketing platform APIs; documentation is at the developer site.
  name: Blueberry API
  slug: blueberry-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/blueberry/llms/blueberry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blueberry-llms.txt
- group: other
  href: https://artifacts.apis.io/blueberry/hosts/blueberry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blueberry-hosts.yml
- group: other
  href: https://artifacts.apis.io/blueberry/vendors/blueberry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blueberry-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blueberry.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blueberry.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://blueberry.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BlueberrySocial
- group: auth
  href: https://artifacts.apis.io/blueberry/security/blueberry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blueberry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blueberry.ai/
coverage:
  checked: '2026-12-11'
  detail: The developer documentation is served as a JavaScript‑rendered SPA, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://blueberry.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Blueberry is an AI‑driven marketing platform that helps fast‑growing B2C brands convert social media traffic into revenue. Using autonomous agents, Blueberry automates personalized direct‑message outreach, comment moderation, and first‑party data capture across Instagram, TikTok, and other channels. The service promises rapid setup—often live within 30 minutes—without requiring engineering resources, and claims measurable lift in ROAS and high opt‑in rates for email and SMS. Based in San Francisco, the company positions itself as the 1:1 agentic marketer for brands seeking conversational commerce and social commerce revenue attribution.
image: https://blueberry.ai/og-image-2026-06-16.jpg
layout: provider
modified: '2026-12-10'
name: Blueberry
nav: Providers
network: true
overview: 'Blueberry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Artificial Intelligence, Social Commerce, Consumer, and Automation.


  Blueberry''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 10.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blueberry Domain Security
  slug: blueberry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blueberry
tags:
- Marketing
- Artificial Intelligence
- Social Commerce
- Consumer
- Automation
website: https://blueberry.ai/
---
