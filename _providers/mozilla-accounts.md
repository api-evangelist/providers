---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Mozilla's unified authentication and user profile service.
  name: Firefox Accounts API
  slug: firefox-accounts-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/mozilla-accounts/authentication/mozilla-accounts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mozilla-accounts-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mozilla-accounts/scopes/mozilla-accounts-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mozilla-accounts-scopes.yml
- group: design
  href: https://artifacts.apis.io/mozilla-accounts/conformance/mozilla-accounts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mozilla-accounts-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mozilla-accounts/well-known/mozilla-accounts-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mozilla-accounts-www-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.mozilla.org/en-US/security/bug-bounty/
- group: agent
  href: https://artifacts.apis.io/mozilla-accounts/well-known/mozilla-accounts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mozilla-accounts-well-known.yml
- group: other
  href: https://artifacts.apis.io/mozilla-accounts/hosts/mozilla-accounts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mozilla-accounts-hosts.yml
- group: other
  href: https://artifacts.apis.io/mozilla-accounts/vendors/mozilla-accounts-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mozilla-accounts-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mozilla-accounts/security/mozilla-accounts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mozilla-accounts-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mozilla-accounts/security/mozilla-accounts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mozilla-accounts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://accounts.firefox.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/mozilla/fxa
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/mozilla/fxa/tree/main/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/mozilla/fxa#readme
- group: operate
  title: ''
  type: Support
  url: https://support.mozilla.org/en-US/products/firefox/accounts
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://accounts.firefox.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Mozilla Accounts (formerly Firefox Accounts) is Mozilla’s unified authentication and user profile service that powers Firefox Sync, Pocket, and other Mozilla products. It provides secure sign‑in, account recovery, and profile management via a set of public APIs. The service is open‑source, with its code hosted on GitHub, and its documentation is available in the repository and on Mozilla’s developer site.
layout: provider
modified: '2026-10-27'
name: Mozilla accounts
nav: Providers
network: true
overview: 'Mozilla accounts is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Authentication, Identity, Mozilla, and Open Source.


  Mozilla accounts'' developer surface includes authentication, documentation, getting-started guide, support, and 11 more developer resources.'
random_paper: 29
scopes:
- name: Mozilla accounts Scopes
  scope_count: 16
  slug: mozilla-accounts-scopes
  summary_line: 16 scopes
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    base: 19.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.1
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 22.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mozilla-accounts/mozilla-accounts-2026-11-03T135859.png
security:
- kind: authentication
  name: Mozilla accounts Authentication
  slug: mozilla-accounts-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mozilla accounts Domain Security
  slug: mozilla-accounts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mozilla accounts Vulnerability Disclosure
  slug: mozilla-accounts-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mozilla-accounts
tags:
- Company
- Authentication
- Identity
- Mozilla
- Open Source
website: https://accounts.firefox.com/
---
