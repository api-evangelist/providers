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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/seelig-ai/llms/seelig-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seelig-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/seelig-ai/hosts/seelig-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seelig-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/seelig-ai/vendors/seelig-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seelig-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/seelig-ai/security/seelig-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seelig-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seelig.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.seelig.ai/de/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seelig.ai/de/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seelig.ai/de/nutzungsbedingungen
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.seelig.ai/api/mcp
  - status: 200
    url: https://seelig.ai/
  reason: no-developer-program
  state: none
created: '2026-11-23'
description: Seelig AI provides AI-driven process automation solutions for Swiss small and medium-sized enterprises. The company offers services such as website checks, SEO audits, KI‑Automatisierung, and custom AI agents to streamline repetitive workflows. Based in Wetzikon, ZH, Switzerland, Seelig AI emphasizes data privacy, offering opt‑out options and compliance with the Swiss‑U.S. Data Privacy Framework. Contact via hello@seelig.ai.
image: https://www.seelig.ai/de/opengraph-image?3b8ad3577c4b586e
layout: provider
modified: '2026-11-23'
name: Seelig AI
nav: Providers
network: true
overview: 'Seelig AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Swiss, Small Business, and Processes.


  Seelig AI''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seelig AI Domain Security
  slug: seelig-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seelig-ai
tags:
- Artificial Intelligence
- Automation
- Swiss
- Small Business
- Processes
website: https://seelig.ai/
---
