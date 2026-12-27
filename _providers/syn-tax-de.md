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
  href: https://artifacts.apis.io/syn-tax-de/llms/syn-tax-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syn-tax-de-llms.txt
- group: other
  href: https://artifacts.apis.io/syn-tax-de/hosts/syn-tax-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syn-tax-de-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syn-tax.de/datenschutz
- group: start
  title: ''
  type: Login
  url: https://syn-tax.de/login
- group: company
  title: ''
  type: Blog
  url: https://syn-tax.de/blog/ki-in-datevasp-anbinden
- group: auth
  href: https://artifacts.apis.io/syn-tax-de/security/syn-tax-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syn-tax-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syn-tax.de/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://syn-tax.de/entwickler
- group: docs
  title: ''
  type: Documentation
  url: https://syn-tax.de/entwickler
- group: docs
  title: ''
  type: APIReference
  url: https://syn-tax.de/entwickler
coverage:
  checked: '2026-11-26'
  detail: The provider's website is a JavaScript‑rendered Next.js site with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://syn-tax.de/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: syn.tax is a German-based AI assistant platform for tax offices, integrating with DATEV and offering features such as automated deadline tracking, document management, and AI-driven client communication. The service provides customizable tariffs, integrates with popular tools like Microsoft 365, n8n, and various AI models, and hosts data within Germany to meet compliance requirements.
image: https://syn-tax.de/og/v2/startseite.jpg
layout: provider
modified: '2026-11-26'
name: syn.tax
nav: Providers
network: true
overview: 'syn.tax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tax, Artificial Intelligence, Automation, German, and Software-as-a-Service.


  syn.tax''s developer surface includes engineering blog, documentation, API reference, and 7 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 14.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: syn.tax Domain Security
  slug: syn-tax-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: syn-tax-de
tags:
- Tax
- Artificial Intelligence
- Automation
- German
- Software-as-a-Service
website: https://syn-tax.de/
---
