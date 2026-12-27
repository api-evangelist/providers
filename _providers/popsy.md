---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/popsy/plans/popsy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/popsy-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/popsy/hosts/popsy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/popsy-hosts.yml
- group: other
  href: https://artifacts.apis.io/popsy/vendors/popsy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/popsy-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://popsy.co
- group: auth
  href: https://artifacts.apis.io/popsy/security/popsy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/popsy-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://popsy.co/zasebnost
- group: commercial
  title: ''
  type: Pricing
  url: https://popsy.co/#cene
coverage:
  checked: '2026-12-23'
  detail: Popsy's YC-listed Reddit lead-generation product site popsy.ai now returns a Framer 'Site Not Found' 404, and the live brand site popsy.co is a Slovenian website-rebuild service with no API, docs, llms.txt, OpenAPI or agent card.
  evidence:
  - status: 404
    url: https://popsy.ai/
  - status: 200
    url: https://popsy.co/
  - status: 404
    url: https://popsy.co/openapi.json
  - status: 404
    url: https://popsy.co/llms.txt
  - status: 404
    url: https://popsy.co/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Popsy is a Ljubljana, Slovenia company founded by Miha Mlakar and backed by Y Combinator (Summer 2022 batch). Y Combinator lists it as an AI tool that finds sales leads on Reddit and sends them personalized direct messages, but that product site (popsy.ai) no longer resolves to a live page; the Popsy brand now operates at popsy.co as a Slovenian-language service that rebuilds small-business websites off Wix and hosts them on the customer's own domain for a one-time or monthly fee. Neither surface publishes a public API, SDK or developer program.
layout: provider
modified: '2026-12-23'
name: Popsy
nav: Providers
network: true
overview: 'Popsy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Lead Generation, Websites, and Software-as-a-Service.


  Popsy''s developer surface includes pricing and 6 more developer resources.'
plans:
- name: Popsy Plans Pricing
  plan_count: 3
  slug: popsy-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.44
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Popsy Domain Security
  slug: popsy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: popsy
tags:
- Company
- Marketing
- Lead Generation
- Websites
- Software-as-a-Service
- Slovenia
website: https://popsy.co
---
