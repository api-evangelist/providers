---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to HostingBrain market intelligence data and pricing information.
  name: HostingBrain API
  slug: hostingbrain-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/hostingbrain-ai/plans/hostingbrain-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hostingbrain-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hostingbrain-ai/llms/hostingbrain-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hostingbrain-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/hostingbrain-ai/well-known/hostingbrain-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hostingbrain-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/hostingbrain-ai/well-known/hostingbrain-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hostingbrain-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hostingbrain-ai/hosts/hostingbrain-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hostingbrain-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hostingbrain-ai/vendors/hostingbrain-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hostingbrain-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hostingbrain.ai/tos
- group: auth
  title: ''
  type: Security
  url: https://hostingbrain.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hostingbrain.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://hostingbrain.ai/changelog
- group: auth
  href: https://artifacts.apis.io/hostingbrain-ai/security/hostingbrain-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hostingbrain-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hostingbrain-ai/security/hostingbrain-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hostingbrain-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hostingbrain.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://hostingbrain.ai/data-methodology
- group: commercial
  title: ''
  type: Pricing
  url: https://hostingbrain.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://hostingbrain.ai/briefs/
- group: company
  title: ''
  type: Blog
  url: https://hostingbrain.ai/briefs/
- group: operate
  title: ''
  type: Support
  url: https://hostingbrain.ai/contact
coverage:
  checked: '2026-11-11'
  detail: Developer reference pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://hostingbrain.ai/get-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HostingBrain provides European hosting market intelligence, offering data on brand ownership, pricing, and market concentration. Founded in 2025 as an internal research project, it now delivers independent, sourced, and dated answers about the hosting industry, with a focus on transparency and methodological rigor. The platform includes briefs, data methodology, and pricing information to help stakeholders understand market dynamics.
image: https://hostingbrain.ai/briefs/cards/home.png
layout: provider
modified: '2026-11-11'
name: HostingBrain
nav: Providers
network: true
overview: 'HostingBrain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, Market Intelligence, European, Data, and Research.


  HostingBrain''s developer surface includes changelog, documentation, pricing, getting-started guide, engineering blog, support, and 12 more developer resources.'
plans:
- name: HostingBrain Plans Pricing
  plan_count: 5
  slug: hostingbrain-ai-plans-pricing
random_paper: 15
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 26.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.91
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hostingbrain-ai/hostingbrain-ai-2026-12-08T215059.png
security:
- kind: domain-security
  name: HostingBrain Domain Security
  slug: hostingbrain-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: HostingBrain Vulnerability Disclosure
  slug: hostingbrain-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hostingbrain-ai
tags:
- Hosting
- Market Intelligence
- European
- Data
- Research
website: https://hostingbrain.ai/
---
