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
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/dreams-technology/security/dreams-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreams-technology-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dreams-technology/llms/dreams-technology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dreams-technology-llms.txt
- group: other
  href: https://artifacts.apis.io/dreams-technology/hosts/dreams-technology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dreams-technology-hosts.yml
- group: other
  href: https://artifacts.apis.io/dreams-technology/vendors/dreams-technology-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dreams-technology-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dreamstechnologies.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://dreamstechnologies.com/blog/
- group: company
  title: ''
  type: Website
  url: https://dreamstechnologies.com/
- group: other
  href: https://artifacts.apis.io/dreams-technology/privacy/dreams-technology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dreams-technology-privacy-policy.yml
coverage:
  checked: '2026-10-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract discovered on the provider’s site.
  evidence:
  - status: 200
    url: https://dreamstechnologies.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-15'
description: Dreams Technologies is a custom software development company operating in the UK and India, offering AI development, mobile app, SaaS platform, cloud & DevOps, digital transformation, and MVP services. They serve enterprise and startup clients across multiple regions, with a portfolio of products such as SmartHR, Doccure, Kanakku, TruelySell, DreamsPOS, and DreamsSchool. The company emphasizes end‑to‑end engineering, product development, and modernization for businesses.
image: https://dreamstechnologies.com/wp-content/uploads/2026/07/og-default.png
layout: provider
modified: '2026-10-15'
name: Dreams Technology
nav: Providers
network: true
overview: 'Dreams Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Artificial Intelligence, Cloud, Development, and Services.


  Dreams Technology''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.12
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.1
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
screenshot: https://apis.io/screenshots/dreams-technology/dreams-technology-2026-11-03T131032.png
security:
- kind: domain-security
  name: Dreams Technology Domain Security
  slug: dreams-technology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dreams-technology
tags:
- Software
- Artificial Intelligence
- Cloud
- Development
- Services
website: https://dreamstechnologies.com/
---
