---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/gravwell/plans/gravwell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gravwell-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gravwell/changelog/gravwell-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gravwell-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gravwell/authentication/gravwell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gravwell-authentication.yml
- group: agent
  href: https://artifacts.apis.io/gravwell/llms/gravwell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gravwell-llms.txt
- group: auth
  href: https://artifacts.apis.io/gravwell/well-known/gravwell-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gravwell-security-security.txt
- group: auth
  href: https://artifacts.apis.io/gravwell/well-known/gravwell-repo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gravwell-repo-security.txt
- group: auth
  href: https://artifacts.apis.io/gravwell/well-known/gravwell-ns1-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gravwell-ns1-security.txt
- group: auth
  href: https://artifacts.apis.io/gravwell/well-known/gravwell-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gravwell-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/gravwell/well-known/gravwell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gravwell-well-known.yml
- group: other
  href: https://artifacts.apis.io/gravwell/hosts/gravwell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gravwell-hosts.yml
- group: other
  href: https://artifacts.apis.io/gravwell/vendors/gravwell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gravwell-vendors.yml
- group: build
  href: https://artifacts.apis.io/gravwell/packages/gravwell-packages.yml
  title: ''
  type: SDKs
  url: packages/gravwell-packages.yml
- group: build
  href: https://artifacts.apis.io/gravwell/packages/gravwell-packages.yml
  title: ''
  type: Packages
  url: packages/gravwell-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gravwell.io/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.gravwell.io/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gravwell.io/changelog/list.html
- group: auth
  href: https://artifacts.apis.io/gravwell/security/gravwell-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gravwell-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gravwell/security/gravwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravwell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gravwell.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gravwell.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gravwell.io/api/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gravwell.io/quickstart/quickstart.html
- group: operate
  title: ''
  type: Support
  url: https://help.gravwell.io/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.gravwell.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gravwell
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gravwell.io/pricing
coverage:
  detail: Documentation is provided as static HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://docs.gravwell.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gravwell provides a security data platform that ingests, stores, and analyzes massive volumes of log and event data in real time. It offers both self‑hosted and cloud‑hosted deployments, enabling organizations to replace traditional SIEM solutions with a flexible, searchable data lake. The platform supports powerful query capabilities, visualizations, and integrations for threat detection, incident response, and compliance reporting.
layout: provider
modified: '2026-12-02'
name: Gravwell
nav: Providers
network: true
overview: 'Gravwell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Data Platform, SIEM Alternative, Log Management, and Real-Time Analytics.


  Gravwell''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 19 more developer resources.'
plans:
- name: Gravwell Plans Pricing
  plan_count: 3
  slug: gravwell-plans-pricing
random_paper: 28
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 27.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.38
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 64.3
    operational_transparency: 28.6
  previous_composite: 28.4
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gravwell/gravwell-2026-12-08T213148.png
security:
- kind: authentication
  name: Gravwell Authentication
  slug: gravwell-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gravwell Domain Security
  slug: gravwell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gravwell Vulnerability Disclosure
  slug: gravwell-vulnerability-disclosure
  summary_line: no policy recorded
slug: gravwell
tags:
- Security
- Data Platform
- SIEM Alternative
- Log Management
- Real-Time Analytics
website: https://www.gravwell.io/
---
