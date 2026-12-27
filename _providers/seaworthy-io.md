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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/seaworthy-io/security/seaworthy-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/seaworthy-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/seaworthy-io/llms/seaworthy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seaworthy-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/seaworthy-io/well-known/seaworthy-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/seaworthy-io-security.txt
- group: agent
  href: https://artifacts.apis.io/seaworthy-io/well-known/seaworthy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seaworthy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/seaworthy-io/hosts/seaworthy-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seaworthy-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/seaworthy-io/vendors/seaworthy-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seaworthy-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seaworthy.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seaworthy.io/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://seaworthy.io/team/toby-lason/
- group: auth
  href: https://artifacts.apis.io/seaworthy-io/security/seaworthy-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seaworthy-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seaworthy-io/security/seaworthy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seaworthy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seaworthy.io/
coverage:
  checked: '2026-11-24'
  detail: Seaworthy Insurance provides disability insurance brokerage services and does not expose a software API.
  evidence:
  - status: 200
    url: https://seaworthy.io/
  reason: not-a-software-company
  state: none
created: '2026-11-23'
description: Seaworthy Insurance is an independent disability insurance brokerage founded in 2011, serving clients across all 50 U.S. states. It matches high‑income professionals with own‑occupation disability coverage from major carriers, having placed over $5 billion in protection. The firm offers education, specialty guides, and personalized quotes, emphasizing transparent, carrier‑neutral advice.
image: https://seaworthy.io/og-image.png
layout: provider
modified: '2026-11-23'
name: Seaworthy Insurance
nav: Providers
network: true
overview: Seaworthy Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Disability, Brokerage, Financial Services, and United States.
random_paper: 19
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.51
      facet: regulatory
      mean: 16.6
      score: 26.7
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.94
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
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seaworthy Insurance Domain Security
  slug: seaworthy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Seaworthy Insurance Vulnerability Disclosure
  slug: seaworthy-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: seaworthy-io
tags:
- Insurance
- Disability
- Brokerage
- Financial Services
- United States
website: https://seaworthy.io/
---
