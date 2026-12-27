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
    agent_card: flavored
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/jpyc-service-com/llms/jpyc-service-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jpyc-service-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jpyc-service-com/a2a/jpyc-service-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jpyc-service-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/jpyc-service-com/well-known/jpyc-service-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jpyc-service-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jpyc-service-com/hosts/jpyc-service-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jpyc-service-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jpyc-service-com/vendors/jpyc-service-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jpyc-service-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ec.jpyc-service.com/terms
- group: operate
  title: ''
  type: Support
  url: https://ec.jpyc-service.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ec.jpyc-service.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.jpyc-service.com
- group: company
  title: ''
  type: Blog
  url: https://ec.jpyc-service.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.jpyc-service.com/
- group: auth
  href: https://artifacts.apis.io/jpyc-service-com/security/jpyc-service-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jpyc-service-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jpyc-service.com/
coverage:
  checked: '2026-11-13'
  detail: Documentation pages exist but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://dev.jpyc-service.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: JPYC株式会社 operates JPYC EC Platform, a Japanese yen‑stablecoin powered e‑commerce marketplace that connects creators and buyers with low‑fee, gas‑less checkout. The service, launched in 2026, supports multiple blockchains, offers 1% merchant fees, and provides transparent on‑chain transaction records. It aims to maximize creators’ earnings while minimizing costs for shoppers.
image: https://ec.jpyc-service.com/ogp.png
layout: provider
modified: '2026-11-13'
name: JPYC株式会社
nav: Providers
network: true
overview: 'JPYC株式会社 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include ECプラットフォーム.


  JPYC株式会社''s developer surface includes support, engineering blog, documentation, and 10 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.34
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jpyc-service-com/jpyc-service-com-2026-12-08T222043.png
security:
- kind: domain-security
  name: JPYC株式会社 Domain Security
  slug: jpyc-service-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jpyc-service-com
tags:
- ECプラットフォーム
website: https://jpyc-service.com/
---
