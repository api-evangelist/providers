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
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/tangany-com/conformance/tangany-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tangany-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/tangany-com/hosts/tangany-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tangany-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tangany-com/vendors/tangany-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tangany-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.tangany.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://tangany.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tangany
- group: auth
  href: https://artifacts.apis.io/tangany-com/security/tangany-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tangany-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tangany.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tangany.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tangany.com/developers
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tangany.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tangany.com/legal-privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tangany.com/imprint
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://status.tangany.com/mcp
  - status: 200
    url: https://tangany.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Tangany is a Europe‑based regulated digital asset custodian offering secure custody, treasury, tokenisation, staking and stablecoin solutions for institutions, brokers, fintechs and corporations. The company provides a compliance‑focused platform that enables clients to store, manage and transfer crypto assets under the MiCA regulatory framework, with services spanning digital asset custody, smart‑contract custody, and related financial infrastructure.
image: https://www.datocms-assets.com/84319/1679579368-sharing-bannermain.png?auto=format&fit=max&w=1200
layout: provider
modified: '2026-11-22'
name: Tangany
nav: Providers
network: true
overview: 'Tangany is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Digital-Asset, Custody, and Regulated.


  Tangany''s developer surface includes support, engineering blog, documentation, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 17.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tangany Domain Security
  slug: tangany-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tangany-com
tags:
- Company
- Fintech
- Digital-Asset
- Custody
- Regulated
website: https://tangany.com
---
