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
api_count: 1
apis:
- description: Provides access to Kitman Labs sports data integration API as described on the platform page.
  name: Kitman Labs Sports Data Integration API
  slug: kitman-labs-sports-data-integration-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/kitman-labs/conformance/kitman-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kitman-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kitman-labs/well-known/kitman-labs-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kitman-labs-help-security.txt
- group: agent
  href: https://artifacts.apis.io/kitman-labs/well-known/kitman-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kitman-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/kitman-labs/hosts/kitman-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kitman-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/kitman-labs/vendors/kitman-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kitman-labs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kitmanlabs.com/terms-of-service/
- group: company
  title: ''
  type: Newsroom
  url: https://www.kitmanlabs.com/news/
- group: start
  title: ''
  type: Login
  url: https://www.kitmanlabs.com/platform/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KitmanLabs
- group: auth
  href: https://artifacts.apis.io/kitman-labs/security/kitman-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kitman-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kitmanlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kitmanlabs.com/platform/
- group: docs
  title: ''
  type: APIReference
  url: https://www.kitmanlabs.com/platform/sports-data-integration-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kitmanlabs.com/why-us/
- group: operate
  title: ''
  type: Support
  url: https://www.kitmanlabs.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.kitmanlabs.com/performance-intelligence-news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kitmanlabs.com/privacy-policy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.kitmanlabs.com/graphql
  - status: 403
    url: https://help.kitmanlabs.com/mcp
  - status: 200
    url: https://www.kitmanlabs.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-12-05'
description: Kitman Labs provides a performance intelligence platform for sports organizations, delivering data integration, analytics, and workflow tools to optimize athlete health, coaching decisions, and operational efficiency. Their solutions include the iP Intelligence Platform, sports data integration API, concussion management, and custom analytics, serving leagues, teams, and governing bodies worldwide.
image: https://www.kitmanlabs.com/wp-content/uploads/2023/06/OG_Home.jpg
layout: provider
modified: '2026-12-05'
name: Kitman Labs
nav: Providers
network: true
overview: 'Kitman Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Analytics, Data Integration, and Athlete Health.


  Kitman Labs'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 12.1
      score: 19.6
      weight: 0.15
    base: 23.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.65
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kitman-labs/kitman-labs-2026-12-08T222917.png
security:
- kind: domain-security
  name: Kitman Labs Domain Security
  slug: kitman-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kitman-labs
tags:
- Company
- Sports
- Analytics
- Data Integration
- Athlete Health
website: https://www.kitmanlabs.com/
---
