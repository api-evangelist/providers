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
  href: https://artifacts.apis.io/gaiia/llms/gaiia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gaiia-llms.txt
- group: other
  href: https://artifacts.apis.io/gaiia/hosts/gaiia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gaiia-hosts.yml
- group: other
  href: https://artifacts.apis.io/gaiia/vendors/gaiia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gaiia-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.gaiia.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gaiia.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.gaiia.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gaiia.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gaiia.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://gaiia.com/newsroom/our-open-api-is-live
- group: docs
  title: ''
  type: Documentation
  url: https://app.gaiia.com/docs
- group: company
  title: ''
  type: Blog
  url: https://gaiia.com/blog
- group: auth
  href: https://artifacts.apis.io/gaiia/security/gaiia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gaiia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gaiia.com
coverage:
  checked: '2026-12-02'
  detail: Provider's developer documentation is rendered via JavaScript and no machine‑readable spec (OpenAPI/GraphQL SDL) is publicly available.
  evidence:
  - status: 200
    url: https://app.gaiia.com/docs/overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: gaiia provides OSS and BSS software for Internet Service Providers and telecom operators, offering AI‑driven billing, revenue management, customer portals, inventory, network monitoring, and workforce scheduling. The platform aims to replace legacy OSS/BSS with a modern, integrated system that improves operational efficiency and customer experience.
image: https://cdn.prod.website-files.com/685d8548ff18f67e0ca8eebe/68afbbbe7c62ffde595b221c_landingpage_og.png
layout: provider
modified: '2026-12-02'
name: Gaiia
nav: Providers
network: true
overview: 'Gaiia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include ISP, Telecommunications, OSS, BSS, and Billing.


  Gaiia''s developer surface includes support, documentation, engineering blog, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.4
      score: 13.2
      weight: 0.15
    base: 13.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gaiia/gaiia-2026-12-08T211243.png
security:
- kind: domain-security
  name: Gaiia Domain Security
  slug: gaiia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gaiia
tags:
- ISP
- Telecommunications
- OSS
- BSS
- Billing
- Customer Portal
website: https://gaiia.com
---
