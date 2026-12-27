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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Doximity, Inc. (DOCS) IPO calendar with investment snapshot, thesis, valuation, and research analytics.
  name: IPO Calendar Docs
  slug: ipo-calendar-docs
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://iposignal.xyz/calendar/DOCS
- group: commercial
  href: https://artifacts.apis.io/iposignal-xyz/plans/iposignal-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iposignal-xyz-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/iposignal-xyz/llms/iposignal-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iposignal-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/iposignal-xyz/a2a/iposignal-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/iposignal-xyz-a2a.yml
- group: other
  href: https://artifacts.apis.io/iposignal-xyz/hosts/iposignal-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iposignal-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/iposignal-xyz/vendors/iposignal-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iposignal-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/iposignal-xyz/security/iposignal-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iposignal-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iposignal.xyz/
- group: commercial
  title: ''
  type: Pricing
  url: https://iposignal.xyz/pricing
- group: company
  title: ''
  type: Blog
  url: https://iposignal.xyz/blog
- group: operate
  title: ''
  type: Support
  url: https://iposignal.xyz/faq
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://iposignal.xyz/calendar/DOCS
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: IPOSignal provides an IPO calendar, analytics, and research, delivering SEC-sourced financials, factor research, and weekly digests. Their mission is to answer investor questions with contextual analysis, not just raw data, offering explanations, methodology, and evidence-backed insights. The platform includes a free weekly email, pricing plans, and API access for integration into AI tools and agents.
image: https://iposignal.xyz/opengraph-image?9e106438d2d2bbaa
layout: provider
modified: '2026-11-12'
name: IPOSignal
nav: Providers
network: true
overview: 'IPOSignal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Data, Analytics, IPO, and Research.


  IPOSignal''s developer surface includes documentation, pricing, engineering blog, support, and 7 more developer resources.'
plans:
- name: IPOSignal Plans Pricing
  plan_count: 2
  slug: iposignal-xyz-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 14.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iposignal-xyz/iposignal-xyz-2026-12-08T221223.png
security:
- kind: domain-security
  name: IPOSignal Domain Security
  slug: iposignal-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iposignal-xyz
tags:
- Finance
- Data
- Analytics
- IPO
- Research
website: https://iposignal.xyz/
---
