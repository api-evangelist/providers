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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference not publicly documented
  name: Its Us API
  slug: its-us-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/itsus/llms/itsus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itsus-llms.txt
- group: other
  href: https://artifacts.apis.io/itsus/hosts/itsus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itsus-hosts.yml
- group: other
  href: https://artifacts.apis.io/itsus/vendors/itsus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itsus-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.itsus.nl/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.itsus.nl/privacyverklaring
- group: auth
  href: https://artifacts.apis.io/itsus/security/itsus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itsus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itsus.nl/
- group: other
  href: https://artifacts.apis.io/itsus/privacy/itsus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/itsus-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://itsus.nl/mcp
  - status: 403
    url: https://www.itsus.nl/mcp
  - status: 200
    url: https://itsus.nl/
  reason: no-developer-program
  state: none
created: '2026-10-17'
description: It's Us is a Dutch automation company based in Amsterdam offering business solutions built on Exact software and its own SaaS platforms Coretix and Roger. They provide integration, information, and business process automation services to enterprises, emphasizing bridging the impossible and delivering custom dashboards, reports, and data exchange across applications. Their ISO 9001, ISO 2701 certifications underline a commitment to security and quality.
image: https://static.wixstatic.com/media/c80541_38188c2b1c5544bf9ca2a0a78a7b4451~mv2.jpg/v1/fill/w_2500,h_1694,al_c/c80541_38188c2b1c5544bf9ca2a0a78a7b4451~mv2.jpg
layout: provider
modified: '2026-10-17'
name: It's Us
nav: Providers
network: true
overview: 'It''s Us is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, Integration, Software-as-a-Service, and Netherlands.


  It''s Us'' developer surface includes support and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 8.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/itsus/itsus-2026-11-03T134104.png
security:
- kind: domain-security
  name: It's Us Domain Security
  slug: itsus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: itsus
tags:
- Automation
- Integration
- Software-as-a-Service
- Netherlands
website: https://itsus.nl/
---
