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
- description: Developer portal for Virohan Institute of Health Management Sciences offering API documentation for educational and healthcare program data.
  name: Virohan API
  slug: virohan-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/virohaninstituteofhealthmanagementsciences/well-known/virohaninstituteofhealthmanagementsciences-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/virohaninstituteofhealthmanagementsciences-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.virohan.com/bug-bounty
- group: auth
  href: https://artifacts.apis.io/virohaninstituteofhealthmanagementsciences/well-known/virohaninstituteofhealthmanagementsciences-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/virohaninstituteofhealthmanagementsciences-www-security.txt
- group: auth
  href: https://artifacts.apis.io/virohaninstituteofhealthmanagementsciences/well-known/virohaninstituteofhealthmanagementsciences-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/virohaninstituteofhealthmanagementsciences-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/virohaninstituteofhealthmanagementsciences/well-known/virohaninstituteofhealthmanagementsciences-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/virohaninstituteofhealthmanagementsciences-well-known.yml
- group: other
  href: https://artifacts.apis.io/virohaninstituteofhealthmanagementsciences/hosts/virohaninstituteofhealthmanagementsciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/virohaninstituteofhealthmanagementsciences-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.virohan.com:443/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virohan.com:443/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.virohan.com:443/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.virohan.com/
- group: auth
  href: https://artifacts.apis.io/virohaninstituteofhealthmanagementsciences/security/virohaninstituteofhealthmanagementsciences-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/virohaninstituteofhealthmanagementsciences-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/virohaninstituteofhealthmanagementsciences/security/virohaninstituteofhealthmanagementsciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virohaninstituteofhealthmanagementsciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://virohan.com
coverage:
  checked: '2026-12-25'
  detail: Developer portal provides documentation but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 403
    url: https://api.virohan.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Virohan Institute of Health Management Sciences (Virohan) is an industry partner to higher education institutions, delivering world‑class healthcare and management education programs. It collaborates with universities across India to offer undergraduate and postgraduate degrees in physiotherapy, radiology, medical laboratory technology, operation theatre technology, optometry and related allied health fields. Virohan connects students with over 2,000 healthcare employers, providing career guidance, job placement and industry‑focused training to prepare graduates for successful careers in the health sector.
image: https://www.virohan.com/assets/images/virohan-logo.png
layout: provider
modified: '2026-12-24'
name: Virohan Institute of Health Management Sciences
nav: Providers
network: true
overview: 'Virohan Institute of Health Management Sciences is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Healthcare, Training, and University Partnerships.


  Virohan Institute of Health Management Sciences'' developer surface includes engineering blog, documentation, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 18.4
      score: 19.6
      weight: 0.15
    base: 13.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.93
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
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 9.5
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Virohan Institute of Health Management Sciences Domain Security
  slug: virohaninstituteofhealthmanagementsciences-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Virohan Institute of Health Management Sciences Vulnerability Disclosure
  slug: virohaninstituteofhealthmanagementsciences-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: virohaninstituteofhealthmanagementsciences
tags:
- Company
- Education
- Healthcare
- Training
- University Partnerships
website: https://virohan.com
---
