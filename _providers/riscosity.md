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
- description: Riscosity provides an AI Data Firewall API documented on their website.
  name: Riscosity API
  slug: riscosity-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.riscosity.com/security
- group: design
  href: https://artifacts.apis.io/riscosity/conformance/riscosity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riscosity-conformance.yml
- group: other
  href: https://artifacts.apis.io/riscosity/hosts/riscosity-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/riscosity-hosts.yml
- group: other
  href: https://artifacts.apis.io/riscosity/vendors/riscosity-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/riscosity-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.riscosity.com/legal/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.riscosity.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.riscosity.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.riscosity.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/riscosity
- group: auth
  href: https://artifacts.apis.io/riscosity/security/riscosity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/riscosity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/riscosity/security/riscosity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riscosity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.riscosity.com/
coverage:
  checked: '2026-12-20'
  detail: Main website provides HTML docs but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.riscosity.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: Riscosity provides an AI Data Firewall that discovers, analyzes, and remediates data flowing to AI services, agents, and third‑party vendors. The platform offers no‑code, agent‑less protection, running in private cloud or data‑center environments, giving organizations real‑time visibility and control over AI data usage, vendor interactions, and compliance with privacy regulations.
layout: provider
modified: '2026-12-20'
name: Riscosity
nav: Providers
network: true
overview: 'Riscosity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data Firewall, Security, Privacy, and Cloud.


  Riscosity''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 15.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.13
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Riscosity Domain Security
  slug: riscosity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Riscosity Trust Center
  slug: riscosity-trust-center
  summary_line: SOC 2
slug: riscosity
tags:
- Artificial Intelligence
- Data Firewall
- Security
- Privacy
- Cloud
- Governance
website: https://www.riscosity.com/
---
