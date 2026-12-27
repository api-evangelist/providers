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
  href: https://artifacts.apis.io/thecoterie-co/llms/thecoterie-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thecoterie-co-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allocate.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allocate.co/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://allocate.co/news/allocate-deepens-executive-bench-with-cto-and-cfo-appointments
- group: start
  title: ''
  type: Login
  url: https://app.allocate.co/login
- group: other
  href: https://artifacts.apis.io/thecoterie-co/hosts/thecoterie-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thecoterie-co-hosts.yml
- group: auth
  href: https://artifacts.apis.io/thecoterie-co/security/thecoterie-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thecoterie-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thecoterie.co/
- group: company
  title: ''
  type: Blog
  url: https://blog.thecoterie.co/
- group: other
  title: Allocate
  type: Successor
  url: https://allocate.co/
coverage:
  checked: '2026-12-24'
  detail: www.thecoterie.co 301-redirects to allocate.co after Allocate's July 2025 acquisition of The Coterie's platform assets; the only Coterie-branded surface left is a Medium blog last posting in March 2024, with no API, docs, packages or GitHub org.
  evidence:
  - status: 200
    url: https://www.thecoterie.co/
  - status: 200
    url: https://blog.thecoterie.co/
  - status: 404
    url: https://registry.npmjs.org/thecoterie
  - status: 404
    url: https://api.github.com/orgs/thecoterie
  reason: defunct
  state: none
created: '2026-12-24'
description: The Coterie was a fintech wealth-management company for founders and individual investors, founded by Ethan Agarwal, Jeson Patel and Christopher Boies and backed by a16z and Gradient Ventures, that offered private fund management, subscription document automation, capital call and distribution workflows and performance reporting. In July 2025 Allocate acquired The Coterie's technology and platform assets; thecoterie.co now redirects to allocate.co and The Coterie no longer operates a public product or developer surface of its own.
image: https://cdn.prod.website-files.com/6965c31508fe8c27c86c2d75/69baf3ec0f336e603ee3c555_Allocate%20Mkt%20Open%20Graph.png
layout: provider
modified: '2026-12-24'
name: The Coterie
nav: Providers
network: true
overview: 'The Coterie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Fintech, Wealth Management, and Private Markets.


  The Coterie''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Coterie Domain Security
  slug: thecoterie-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thecoterie-co
tags:
- Company
- Defunct
- Fintech
- Wealth Management
- Private Markets
- Acquired
website: https://www.thecoterie.co/
---
