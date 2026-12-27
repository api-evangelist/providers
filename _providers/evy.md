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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/evy/security/evy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/evy-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/evy/well-known/evy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evy-well-known.yml
- group: other
  href: https://artifacts.apis.io/evy/hosts/evy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evy-hosts.yml
- group: other
  href: https://artifacts.apis.io/evy/vendors/evy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evy.eu/en/legal-notice
- group: operate
  title: ''
  type: StatusPage
  url: https://status.evy.eu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evy.eu/en/privacy-policy
- group: auth
  href: https://artifacts.apis.io/evy/security/evy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/evy/security/evy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evy.eu
- group: other
  href: https://artifacts.apis.io/evy/privacy/evy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evy-privacy-policy.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.evy.eu/mcp
  - status: 200
    url: https://evy.eu
  reason: partner-login
  state: gated
created: '2026-10-23'
description: Evy provides product protection solutions. Unlock new revenue streams and captivate your customers with Evy by your side.
layout: provider
modified: '2026-10-23'
name: Evy
nav: Providers
network: true
overview: Evy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Product Protection, Fintech, Software-as-a-Service, Security, and Insurance.
random_paper: 20
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.36
      facet: regulatory
      mean: 16.6
      score: 25.7
      weight: 0.15
    base: 11.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Evy Domain Security
  slug: evy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Evy Vulnerability Disclosure
  slug: evy-vulnerability-disclosure
  summary_line: no policy recorded
slug: evy
tags:
- Product Protection
- Fintech
- Software-as-a-Service
- Security
- Insurance
website: https://evy.eu
---
