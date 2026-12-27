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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A catalog of Fortellis APIs across CRM, Drive, and other services.
  name: Fortellis API Directory
  slug: fortellis-api-directory
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fortellis-io/well-known/fortellis-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fortellis-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fortellis-io/hosts/fortellis-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fortellis-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/fortellis-io/vendors/fortellis-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fortellis-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fortellis.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fortellis.io/
- group: start
  title: ''
  type: SignUp
  url: https://fortellis.io/signup-confirmation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fortellis.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fortellis
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.fortellis.io/
- group: company
  title: ''
  type: Blog
  url: https://fortellis.io/blog/5-ws-fortellis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fortellis.io/docs/dealer-portal/connectcdk/dealer-portal-getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.fortellis.io/
- group: auth
  href: https://artifacts.apis.io/fortellis-io/security/fortellis-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortellis-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fortellis.io/
created: '2026-11-09'
description: Fortellis is an automotive commerce exchange platform that provides dealer apps and developer tools to the automotive industry. It enables developers to build solutions that connect, collaborate and innovate across dealers, manufacturers, and service providers, offering a secure platform, dynamic marketplace, and professional services to support integration and growth.
layout: provider
modified: '2026-11-09'
name: Fortellis
nav: Providers
network: true
overview: 'Fortellis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Marketplace, Developer Tools, and Platform.


  Fortellis'' developer surface includes signup flow, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 44.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fortellis-io/fortellis-io-2026-12-08T210521.png
security:
- kind: domain-security
  name: Fortellis Domain Security
  slug: fortellis-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fortellis-io
tags:
- Automotive
- Marketplace
- Developer Tools
- Platform
website: https://fortellis.io/
---
