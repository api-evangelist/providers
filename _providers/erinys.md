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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/erinys/security/erinys-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/erinys-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/erinys/well-known/erinys-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/erinys-security.txt
- group: agent
  href: https://artifacts.apis.io/erinys/well-known/erinys-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/erinys-well-known.yml
- group: other
  href: https://artifacts.apis.io/erinys/hosts/erinys-hosts.yml
  title: ''
  type: Hosts
  url: hosts/erinys-hosts.yml
- group: other
  href: https://artifacts.apis.io/erinys/vendors/erinys-vendors.yml
  title: ''
  type: Vendors
  url: vendors/erinys-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://erinys.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://erinys.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://erinys.ai/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://erinys.ai/cookies
- group: operate
  title: ''
  type: Support
  url: mailto:founders@erinys.ai
- group: auth
  href: https://artifacts.apis.io/erinys/security/erinys-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/erinys-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/erinys/security/erinys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erinys-domain-security.yml
created: '2026-12-15'
description: Erinys launches and operates AI-native law firms for lawyers who want to build a practice of their own. It provides the software, staff, back office, working capital and growth infrastructure needed to open a turnkey firm, with lawyers keeping a Biglaw-scale income alongside equity partner ownership. Erinys builds its own technology for client acquisition, intake and onboarding, case development, legal workflow and firm operations, and deploys it inside the firms it runs. Backed by Y Combinator; no public API, developer portal or documentation is published on erinys.ai.
image: https://erinys.ai/favicon.ico
layout: provider
modified: '2026-12-15'
name: Erinys
nav: Providers
network: true
overview: 'Erinys is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Law Firms, Artificial Intelligence, and Legal Tech.


  Erinys'' developer surface includes support and 11 more developer resources.'
plans:
- name: Erinys Plans Pricing
  plan_count: 0
  slug: erinys-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Erinys Rate Limits
  slug: erinys-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 11.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.7
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Erinys Domain Security
  slug: erinys-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Erinys Vulnerability Disclosure
  slug: erinys-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: erinys
tags:
- Company
- Legal
- Law Firms
- Artificial Intelligence
- Legal Tech
- Y Combinator
website: https://erinys.ai
---
