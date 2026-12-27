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
  href: https://artifacts.apis.io/vaxxas/hosts/vaxxas-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vaxxas-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.vaxxas.com/
- group: auth
  href: https://artifacts.apis.io/vaxxas/security/vaxxas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaxxas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vaxxas.com/
- group: company
  title: ''
  type: Blog
  url: https://www.vaxxas.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.vaxxas.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://www.vaxxas.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vaxxas/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/vaxxas
coverage:
  checked: '2026-12-24'
  detail: Vaxxas is a vaccine-patch (HD-MAP) biotech whose www.vaxxas.com site and its dev.vaxxas.com staging mirror (same home page title) carry no API, docs or spec, and contract probes on www, dev and api.vaxxas.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://www.vaxxas.com/
  - status: 200
    url: https://dev.vaxxas.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vaxxas is a Brisbane, Australia based biotechnology company (with a US entity, Vaxxas, Inc.) developing and commercialising the HD-MAP (high-density microarray patch), a needle-free vaccine delivery platform that applies thousands of microprojections to the skin to deliver vaccine to the immune-rich layer just below the surface. The platform has been clinically validated in Phase I trials and is manufactured at the company's TGA-licensed aseptic facility in Brisbane. Vaxxas publishes no public developer API or developer portal; its website covers its technology platform, partnering, news and careers.
image: https://www.vaxxas.com/rootpath/images/vaxxas-logo_556x113.png
layout: provider
modified: '2026-12-24'
name: Vaxxas
nav: Providers
network: true
overview: 'Vaxxas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Vaccines, Medical Devices, and Needle-Free Delivery.


  Vaxxas'' developer surface includes documentation, engineering blog, support, and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vaxxas Domain Security
  slug: vaxxas-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vaxxas
tags:
- Company
- Biotechnology
- Vaccines
- Medical Devices
- Needle-Free Delivery
- Healthcare
- Australia
website: https://www.vaxxas.com/
---
