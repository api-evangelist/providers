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
- description: Developer portal for SiteZeus AI-driven site selection platform
  name: SiteZeus API
  slug: sitezeus-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/sitezeus/llms/sitezeus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitezeus-llms.txt
- group: auth
  href: https://artifacts.apis.io/sitezeus/well-known/sitezeus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sitezeus-security.txt
- group: auth
  href: https://artifacts.apis.io/sitezeus/well-known/sitezeus-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sitezeus-app-security.txt
- group: agent
  href: https://artifacts.apis.io/sitezeus/well-known/sitezeus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sitezeus-well-known.yml
- group: other
  href: https://artifacts.apis.io/sitezeus/hosts/sitezeus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sitezeus-hosts.yml
- group: other
  href: https://artifacts.apis.io/sitezeus/vendors/sitezeus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sitezeus-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sitezeus.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sitezeus.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.sitezeus.com/
- group: auth
  title: ''
  type: Security
  url: https://sitezeus.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sitezeus.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://info.sitezeus.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sitezeus.com/getting-started-in-next
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sitezeus.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SiteZeus
- group: auth
  href: https://artifacts.apis.io/sitezeus/security/sitezeus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sitezeus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sitezeus/security/sitezeus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitezeus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitezeus.com/
coverage:
  checked: '2026-12-21'
  detail: Developer portal provides documentation but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://developers.sitezeus.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: SiteZeus provides AI‑driven site selection for franchise and multi‑unit brands, helping businesses predict optimal new locations before the market shifts. Their platform leverages proprietary forecasting models trained on unit sales data to guide expansion decisions, reduce risk, and accelerate growth for retailers and service chains.
image: https://sitezeus.com/images/og/home-hero.webp
layout: provider
modified: '2026-12-21'
name: SiteZeus
nav: Providers
network: true
overview: 'SiteZeus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Site Selection, Franchise Software, Location Intelligence, Territory Management, and Construction Management.


  SiteZeus'' developer surface includes support, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 19.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SiteZeus Domain Security
  slug: sitezeus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SiteZeus Vulnerability Disclosure
  slug: sitezeus-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sitezeus
tags:
- Site Selection
- Franchise Software
- Location Intelligence
- Territory Management
- Construction Management
- CRM
- Data Exchange
website: https://sitezeus.com/
---
