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
- description: Provides information about TOAE Security services and offerings. Documentation is hosted at the company website but no machine‑readable spec is available.
  name: TOAE Security API
  slug: toae-security-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/toaesecurity/hosts/toaesecurity-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/toaesecurity-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://toaesecurity.com/media
- group: auth
  href: https://artifacts.apis.io/toaesecurity/security/toaesecurity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toaesecurity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.toaesecurity.com
- group: company
  title: ''
  type: Blog
  url: https://www.toaesecurity.com/blog.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.toaesecurity.com/terms.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.toaesecurity.com/privacy-policy.php
- group: operate
  title: ''
  type: Support
  url: https://www.toaesecurity.com/contact.php
coverage:
  checked: '2026-12-23'
  detail: OpenAPI spec URLs on the website return HTTP 403, no machine‑readable contract is available.
  evidence:
  - status: 403
    url: https://www.toaesecurity.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: TOAE Security is a global leader in cyber security solutions, offering services such as vulnerability assessment and penetration testing (VAPT), industry‑specific security for pharma, retail, and banking, as well as comprehensive web security monitoring. The company serves over 100 industry leaders worldwide, providing rapid support and advanced threat protection.
layout: provider
modified: '2026-12-23'
name: TOAE Security
nav: Providers
network: true
overview: 'TOAE Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, VAPT, Web Security, Global Leader, and Enterprise.


  TOAE Security''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.35
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  name: TOAE Security Domain Security
  slug: toaesecurity-domain-security
  summary_line: TLSv1.3 · DMARC
slug: toaesecurity
tags:
- Cybersecurity
- VAPT
- Web Security
- Global Leader
- Enterprise
website: https://www.toaesecurity.com
---
