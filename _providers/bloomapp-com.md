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
  href: https://artifacts.apis.io/bloomapp-com/llms/bloomapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bloomapp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bloomapp-com/hosts/bloomapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomapp-com/vendors/bloomapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomapp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomapp-com/security/bloomapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bloomapp.com
- group: company
  title: ''
  type: About
  url: https://bloomapp.com/about
- group: company
  title: ''
  type: Blog
  url: https://bloomapp.com/blog-categories/blog
coverage:
  checked: '2026-12-11'
  detail: Bloom provides a consumer investing app but does not publish a public developer API.
  evidence:
  - status: 200
    url: https://bloomapp.com
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: Bloom offers zero-commission stock investing for young investors aged 13+ with built‑in parental controls, education modules, fractional trading, AI guide Bloomie, and a safe platform for teens to start building wealth early. The app provides real‑stock, ETF and crypto trading, over 10,000 investing lessons, and personalized portfolio creation.
image: https://cdn.prod.website-files.com/68f124c8b6613d51f70f0220/698cc99e4e15a0922e5e5135_bloominvest.png
layout: provider
modified: '2026-12-10'
name: Bloom
nav: Providers
network: true
overview: 'Bloom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Investing, Mobile App, and Teens.


  Bloom''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 18.4
      score: 4.4
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bloom Domain Security
  slug: bloomapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bloomapp-com
tags:
- Company
- Finance
- Investing
- Mobile App
- Teens
- Education
website: https://bloomapp.com
---
