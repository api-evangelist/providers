---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/diigo/authentication/diigo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/diigo-authentication.yml
- group: other
  href: https://artifacts.apis.io/diigo/hosts/diigo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/diigo-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.diigo.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.diigo.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.diigo.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.diigo.com/press
- group: company
  title: ''
  type: Blog
  url: http://blog.diigo.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.diigo.com/educator-accounts/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.diigo.com/
- group: auth
  href: https://artifacts.apis.io/diigo/security/diigo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diigo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://diigo.com/
- group: commercial
  href: https://artifacts.apis.io/diigo/terms/diigo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/diigo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/diigo/privacy/diigo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/diigo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/diigo/eligibility/diigo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/diigo-eligibility.yml
coverage:
  checked: '2026-10-26'
  detail: Homepage returns a 200 but no machine‑readable API spec is published.
  evidence:
  - status: 403
    url: https://diigo.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: 'Diigo is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-26'
name: Diigo
nav: Providers
network: true
overview: 'Diigo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Diigo''s developer surface includes authentication, signup flow, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.7
  coverage:
    artifact_dirs: 13
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 28.6
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/diigo/diigo-2026-11-03T130727.png
security:
- kind: authentication
  name: Diigo Authentication
  slug: diigo-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Diigo Domain Security
  slug: diigo-domain-security
  summary_line: TLSv1.3
slug: diigo
tags:
- Company
website: https://diigo.com/
---
