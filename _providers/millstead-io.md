---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  href: https://artifacts.apis.io/millstead-io/plans/millstead-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/millstead-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/millstead-io/conformance/millstead-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/millstead-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/millstead-io/llms/millstead-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/millstead-io-llms.txt
- group: other
  href: https://artifacts.apis.io/millstead-io/hosts/millstead-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/millstead-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/millstead-io/vendors/millstead-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/millstead-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://millstead.io/help/getting-started
- group: auth
  href: https://artifacts.apis.io/millstead-io/security/millstead-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/millstead-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://millstead.io/
- group: company
  title: ''
  type: Blog
  url: https://millstead.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://millstead.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://millstead.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://millstead.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://millstead.io/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://millstead.io/help
coverage:
  checked: '2026-11-18'
  detail: API spec endpoints return 401 unauthenticated, no public OpenAPI document is available.
  evidence:
  - status: 401
    url: https://api.millstead.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Millstead is a platform that lets small businesses run their website, email list, bookings, and courses all in one place, powered by AI assistants like ChatGPT or Claude. Users can build sites, manage contacts, and export all data when they leave. The service offers free and paid plans, focusing on ownership of content and seamless integration without juggling multiple tools.
image: https://millstead.io/assets/share/home.png?v=8e71c5fd
layout: provider
modified: '2026-11-18'
name: Millstead
nav: Providers
network: true
overview: 'Millstead is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Small Business, No-Code, and Software-as-a-Service.


  Millstead''s developer surface includes getting-started guide, engineering blog, pricing, support, and 10 more developer resources.'
plans:
- name: Millstead Plans Pricing
  plan_count: 4
  slug: millstead-io-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 21.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Millstead Domain Security
  slug: millstead-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: millstead-io
tags:
- Company
- Artificial Intelligence
- Small Business
- No-Code
- Software-as-a-Service
- Automation
website: https://millstead.io/
---
