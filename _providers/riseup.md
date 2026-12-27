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
api_count: 1
apis:
- description: Riseup provides secure communication services; API documentation is not publicly machine‑readable.
  name: Riseup API
  slug: riseup-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/riseup/hosts/riseup-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/riseup-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.riseup.net/en/about-us/policy/tos
- group: auth
  href: https://artifacts.apis.io/riseup/security/riseup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riseup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.riseup.net/
- group: company
  title: ''
  type: AboutUs
  url: https://www.riseup.net/en/about-us
- group: docs
  title: ''
  type: Documentation
  url: https://www.riseup.net/en
- group: operate
  title: ''
  type: Support
  url: https://support.riseup.net/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.riseup.net/en/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 403
    url: https://support.riseup.net/mcp
  - status: 200
    url: https://www.riseup.net/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-12-20'
description: Riseup is a collective of activists providing secure communication services such as encrypted email, VPN, and mailing lists. Founded in 1999, Riseup supports social movements worldwide by offering privacy‑focused tools and resisting surveillance. Their services are run on volunteer‑maintained infrastructure, emphasizing anonymity, security, and open‑source principles.
image: https://riseup.net/about-us/images/riseup.net-inline.svg
layout: provider
modified: '2026-12-20'
name: Riseup
nav: Providers
network: true
overview: 'Riseup is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Activism, Privacy, Secure Communication, Open Source, and Non-Profit.


  Riseup''s developer surface includes documentation, support, and 6 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Riseup Domain Security
  slug: riseup-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: riseup
tags:
- Activism
- Privacy
- Secure Communication
- Open Source
- Non-Profit
website: https://www.riseup.net/
---
