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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/getsapiens-com/changelog/getsapiens-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getsapiens-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/getsapiens-com/conformance/getsapiens-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getsapiens-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getsapiens-com/well-known/getsapiens-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsapiens-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsapiens-com/hosts/getsapiens-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsapiens-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getsapiens-com/vendors/getsapiens-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getsapiens-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsapiens.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsapiens.com/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://getsapiens.com/auth/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://getsapiens.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://getsapiens.com/blog
- group: auth
  href: https://artifacts.apis.io/getsapiens-com/security/getsapiens-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsapiens-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsapiens.com/
coverage:
  checked: '2026-11-10'
  detail: The provider's documentation is served as rendered HTML pages without a machine‑readable OpenAPI or similar contract.
  evidence:
  - status: 200
    url: https://getsapiens.com/tools
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: 'getsapiens-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://getsapiens.com/api/og/site
layout: provider
modified: '2026-11-10'
name: Sapiens
nav: Providers
network: true
overview: 'Sapiens is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Sapiens'' developer surface includes changelog, engineering blog, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 13.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 30.4
    operational_transparency: 14.3
  previous_composite: 13.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getsapiens-com/getsapiens-com-2026-12-08T212159.png
security:
- kind: domain-security
  name: Sapiens Domain Security
  slug: getsapiens-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getsapiens-com
tags:
- Company
website: https://getsapiens.com/
---
