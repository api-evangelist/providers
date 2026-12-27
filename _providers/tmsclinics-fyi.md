---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/tmsclinics-fyi/rate-limits/tmsclinics-fyi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tmsclinics-fyi-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/tmsclinics-fyi/security/tmsclinics-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tmsclinics-fyi-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/tmsclinics-fyi/llms/tmsclinics-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tmsclinics-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/tmsclinics-fyi/a2a/tmsclinics-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tmsclinics-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/tmsclinics-fyi/well-known/tmsclinics-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tmsclinics-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/tmsclinics-fyi/well-known/tmsclinics-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tmsclinics-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/tmsclinics-fyi/hosts/tmsclinics-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tmsclinics-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/tmsclinics-fyi/vendors/tmsclinics-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tmsclinics-fyi-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://tmsclinics.fyi/support
- group: company
  title: ''
  type: Newsroom
  url: https://tmsclinics.fyi/news
- group: auth
  href: https://artifacts.apis.io/tmsclinics-fyi/security/tmsclinics-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tmsclinics-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tmsclinics-fyi/security/tmsclinics-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tmsclinics-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tmsclinics.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://tmsclinics.fyi/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tmsclinics.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tmsclinics.fyi/privacy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://tmsclinics.fyi/mcp
  - status: 200
    url: https://tmsclinics.fyi
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: TMSClinics provides a comparison platform for transcranial magnetic stimulation (TMS) clinics, helping users evaluate clinic locations, costs, and services. The site lists clinics across multiple regions such as London, Halifax, and Los Angeles, and offers guides on insurance coverage, choosing a clinic, and treatment protocols. It also includes an academy, store, and apps for clinicians and patients, aiming to facilitate informed decisions about TMS therapy.
image: https://tmsclinics.fyi/og
layout: provider
modified: '2026-11-16'
name: TMSClinics
nav: Providers
network: true
overview: 'TMSClinics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, TMS, Healthcare, Comparison, and Guides.


  TMSClinics'' developer surface includes support, documentation, and 14 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 1
  name: TMSClinics Rate Limits
  slug: tmsclinics-fyi-rate-limits
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 16.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TMSClinics Domain Security
  slug: tmsclinics-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TMSClinics Vulnerability Disclosure
  slug: tmsclinics-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tmsclinics-fyi
tags:
- Company
- TMS
- Healthcare
- Comparison
- Guides
website: https://tmsclinics.fyi
---
