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
  href: https://artifacts.apis.io/poolcarecalculators-com/llms/poolcarecalculators-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poolcarecalculators-com-llms.txt
- group: other
  href: https://artifacts.apis.io/poolcarecalculators-com/hosts/poolcarecalculators-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/poolcarecalculators-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/poolcarecalculators-com/vendors/poolcarecalculators-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/poolcarecalculators-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://poolcarecalculators.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://poolcarecalculators.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://poolcarecalculators.com/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://poolcarecalculators.com/reference/
- group: auth
  href: https://artifacts.apis.io/poolcarecalculators-com/security/poolcarecalculators-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poolcarecalculators-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://poolcarecalculators.com/
coverage:
  checked: '2026-11-21'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://poolcarecalculators.com/reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Pool Care Calculators provides free, independent pool chemistry and maintenance calculators for backyard pool owners. The site offers tools to compute salt, chlorine, pH, alkalinity, stabilizer, volume, pump size, heating cost, and shock dosing based on user‑provided test readings. Each calculator shows the result, the underlying formula, source notes, and retest plan, helping users dose chemicals accurately without vendor bias.
image: https://poolcarecalculators.com/assets/og.webp
layout: provider
modified: '2026-11-21'
name: Pool Care Calculators
nav: Providers
network: true
overview: 'Pool Care Calculators is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pool, Calculators, Chemistry, and Tools.


  Pool Care Calculators'' developer surface includes support, API reference, and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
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
security:
- kind: domain-security
  name: Pool Care Calculators Domain Security
  slug: poolcarecalculators-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: poolcarecalculators-com
tags:
- Company
- Pool
- Calculators
- Chemistry
- Tools
website: https://poolcarecalculators.com/
---
