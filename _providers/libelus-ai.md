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
- group: other
  href: https://artifacts.apis.io/libelus-ai/hosts/libelus-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/libelus-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/libelus-ai/vendors/libelus-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/libelus-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/libelus-ai/security/libelus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/libelus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://libelus.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://libelus.ai/ajuda
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.libelus.ai
- group: docs
  title: ''
  type: APIReference
  url: https://app.libelus.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://libelus.ai/ajuda
- group: operate
  title: ''
  type: Support
  url: https://libelus.ai/ajuda
- group: company
  title: ''
  type: Blog
  url: https://blog.libelus.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://libelus.ai/privacidade
created: '2026-11-15'
description: Libelus AI provides AI-powered legal assistance for Brazilian law firms and attorneys, offering automated jurisprudence search, draft generation, client management, and integration with tools like WhatsApp, Claude, and ChatGPT. The platform helps streamline the creation and review of legal documents, monitor case progress, and improve workflow efficiency while keeping lawyers in control of final decisions.
image: https://libelus.ai/android-chrome-512x512.png
layout: provider
modified: '2026-11-15'
name: Libelus AI
nav: Providers
network: true
overview: 'Libelus AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Brazil, Law Firm Tools, and Document Automation.


  Libelus AI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 6 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 15.1
      score: 3.4
      weight: 0.15
    base: 12.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.35
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/libelus-ai/libelus-ai-2026-12-08T224547.png
security:
- kind: domain-security
  name: Libelus AI Domain Security
  slug: libelus-ai-domain-security
  summary_line: TLSv1.3
slug: libelus-ai
tags:
- Legal Tech
- Artificial Intelligence
- Brazil
- Law Firm Tools
- Document Automation
website: https://libelus.ai/
---
