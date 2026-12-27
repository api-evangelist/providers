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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bgis.com/security-policy
- group: auth
  href: https://artifacts.apis.io/bgis/well-known/bgis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bgis-security.txt
- group: auth
  href: https://artifacts.apis.io/bgis/well-known/bgis-bgis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bgis-bgis-security.txt
- group: agent
  href: https://artifacts.apis.io/bgis/well-known/bgis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bgis-well-known.yml
- group: other
  href: https://artifacts.apis.io/bgis/hosts/bgis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bgis-hosts.yml
- group: other
  href: https://artifacts.apis.io/bgis/vendors/bgis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bgis-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bgis.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bgis.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bgis/security/bgis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bgis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bgis/security/bgis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bgis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bgis.com
coverage:
  checked: '2026-12-10'
  detail: No public API documentation or machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 404
    url: https://api.bgis.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: BGIS is a technically led, integrated facilities management company that delivers innovative, in‑house services to clients' commercial real estate. It offers building maintenance, energy management, workplace solutions, and strategic consulting across North America, helping organizations optimize asset performance and sustainability. BGIS leverages digital platforms and data‑driven insights to improve operational efficiency and tenant experience.
image: https://www.bgis.com/assets/_1200x630_crop_center-center_82_none/BGIS-leading-through-innovation.png?mtime=1690487173
layout: provider
modified: '2026-12-10'
name: BGIS
nav: Providers
network: true
overview: BGIS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Facilities, Management, Real Estate, and Services.
random_paper: 21
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 10.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.55
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BGIS Domain Security
  slug: bgis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BGIS Vulnerability Disclosure
  slug: bgis-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bgis
tags:
- Company
- Facilities
- Management
- Real Estate
- Services
website: https://www.bgis.com
---
