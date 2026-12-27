---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/antares-labs/hosts/antares-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/antares-labs-hosts.yml
- group: auth
  href: https://artifacts.apis.io/antares-labs/security/antares-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antares-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://antareslabs.ai/
- group: operate
  title: ''
  type: Contact
  url: https://antareslabs.ai/contact/
coverage:
  checked: '2026-12-09'
  detail: antareslabs.ai is a two-page WordPress marketing site (homepage and contact form) that sells embedded real-estate AI through direct sales; it links no docs, API, SDK or pricing, api.antareslabs.ai and docs.antareslabs.ai do not resolve, and its only JSON surface is the stock WordPress/Elementor wp-json CMS API.
  evidence:
  - status: 200
    url: https://antareslabs.ai/
  - status: 200
    url: https://antareslabs.ai/sitemap.xml
  - status: 404
    url: https://antareslabs.ai/llms.txt
  - status: 404
    url: https://antareslabs.ai/openapi.json
  - status: 0
    url: https://api.antareslabs.ai/
  - status: 0
    url: https://docs.antareslabs.ai/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: 'Antares Labs builds enterprise AI for real estate owner-operators, described on its site as "the AI brain for real estate": AI that runs on an institution''s own data to drive deal discovery for multifamily developers, real-time market visibility for hospitality REITs, and tenant-churn prediction across asset types, with traceable recommendations and per-task model routing. The company was incubated inside Fifth Wall and launched in 2026 with a seed round; it publishes no public API, developer documentation or SDKs, and engagement is through direct contact.'
image: https://antareslabs.ai/wp-content/uploads/2026/07/chicago-illustration.jpg
layout: provider
modified: '2026-12-09'
name: Antares Labs
nav: Providers
network: true
overview: Antares Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Artificial Intelligence, PropTech, and Enterprise.
plans:
- name: Antares Labs Plans Pricing
  plan_count: 0
  slug: antares-labs-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Antares Labs Rate Limits
  slug: antares-labs-rate-limits
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Antares Labs Domain Security
  slug: antares-labs-domain-security
  summary_line: TLSv1.3
slug: antares-labs
tags:
- Company
- Real Estate
- Artificial Intelligence
- PropTech
- Enterprise
- Analytics
website: https://antareslabs.ai/
---
