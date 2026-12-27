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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pantalytics offers AI‑enhanced Odoo implementation services but does not expose a public API documented online.
  name: Pantalytics API
  slug: pantalytics-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pantalytics-com/llms/pantalytics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pantalytics-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pantalytics-com/well-known/pantalytics-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pantalytics-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pantalytics-com/hosts/pantalytics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pantalytics-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pantalytics.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pantalytics.com/privacy
- group: start
  title: ''
  type: Login
  url: https://mcp.pantalytics.com/admin/login
- group: company
  title: ''
  type: Blog
  url: https://www.pantalytics.com/blog
- group: auth
  href: https://artifacts.apis.io/pantalytics-com/security/pantalytics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pantalytics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pantalytics.com/
coverage:
  checked: '2026-11-20'
  detail: Pantalytics provides AI‑enhanced Odoo services but has no public developer API or documentation.
  evidence:
  - status: 0
    url: https://api.pantalytics.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-20'
description: Pantalytics provides Odoo implementation services enhanced with AI capabilities, offering a comprehensive platform for businesses to adopt and customize Odoo ERP solutions. Their offerings include AI-driven Odoo migration, smart Odoo apps, governance tools, and industry-specific solutions across manufacturing, e‑commerce, professional services, and defense cyber‑security. The company emphasizes European‑hosted deployments, a 4‑step implementation approach, and integration of large language models like Claude, ChatGPT, and Cursor to augment Odoo functionality.
image: https://www.pantalytics.com/og-default.png
layout: provider
modified: '2026-11-20'
name: Pantalytics
nav: Providers
network: true
overview: 'Pantalytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Odoo, ERP, and Services.


  Pantalytics'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 12.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 11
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
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: derived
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
  name: Pantalytics Domain Security
  slug: pantalytics-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pantalytics-com
tags:
- Company
- Artificial Intelligence
- Odoo
- ERP
- Services
website: https://pantalytics.com/
---
