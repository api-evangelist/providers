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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference not publicly available; documentation pages are not machine‑readable.
  name: NexTool Solutions API
  slug: nextool-solutions-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nextoolsolutions-com/well-known/nextoolsolutions-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nextoolsolutions-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nextoolsolutions-com/hosts/nextoolsolutions-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextoolsolutions-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nextoolsolutions-com/vendors/nextoolsolutions-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nextoolsolutions-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.nextoolsolutions.com/painel/login
- group: auth
  href: https://artifacts.apis.io/nextoolsolutions-com/security/nextoolsolutions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextoolsolutions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nextoolsolutions.com/
- group: company
  title: ''
  type: Blog
  url: https://nextoolsolutions.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nextoolsolutions.com/en/politica-de-privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nextoolsolutions.com/en/termos-de-uso
coverage:
  checked: '2026-11-19'
  detail: Documentation pages exist but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 0
    url: https://api.nextoolsolutions.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NexTool Solutions provides IT governance, consulting, and GLPI plugin development services. Founded in 2025 and headquartered in São Paulo, Brazil, the company operates 100% remotely, offering solutions in infrastructure, cloud, automation, AI, data migration, and support. Their portfolio includes GLPI plugins, chatbot integrations, and compliance consulting, aiming to improve operational efficiency and reduce costs for clients.
image: https://nextoolsolutions.com/assets/img/hero-img.webp
layout: provider
modified: '2026-11-19'
name: NexTool Solutions
nav: Providers
network: true
overview: 'NexTool Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IT Governance, Consulting, GLPI Plugins, and Automation.


  NexTool Solutions'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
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
  previous_composite: 11.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NexTool Solutions Domain Security
  slug: nextoolsolutions-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nextoolsolutions-com
tags:
- Company
- IT Governance
- Consulting
- GLPI Plugins
- Automation
- Cloud
website: https://nextoolsolutions.com/
---
