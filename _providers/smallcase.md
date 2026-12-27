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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Smallcase Agentic Access
  operation_count: 46
  slug: smallcase-agentic-access
  summary_line: 46 operations · 18 acting
api_count: 9
apis:
- baseURL: https://api.unity.smallcase.com
  baseurl_source: declared
  description: The Backend API from Smallcase, for backend.
  name: Smallcase Backend API
  slug: smallcase-backend-api
- baseURL: https://gatewayapi.smallcase.com/v1
  baseurl_source: declared
  description: The Engine API from Smallcase, for engine.
  name: Smallcase Engine API
  slug: smallcase-engine-api
- baseURL: https://mf-api.smallcase.com/
  baseurl_source: declared
  description: The Gateway API from Smallcase, for gateway.
  name: Smallcase Gateway API
  slug: smallcase-gateway-api
- baseURL: https://gatewayapi.smallcase.com/gateway
  baseurl_source: declared
  description: The Transaction API from Smallcase, for transaction.
  name: Smallcase Transaction API
  slug: smallcase-transaction-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/smallcase/agentic-access/smallcase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smallcase-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/smallcase/rules/smallcase-rules.yml
  title: ''
  type: Spectral
  url: rules/smallcase-rules.yml
- group: agent
  href: https://artifacts.apis.io/smallcase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/smallcase/changelog/smallcase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/smallcase-changelog.yml
- group: auth
  href: https://artifacts.apis.io/smallcase/authentication/smallcase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smallcase-authentication.yml
- group: design
  href: https://artifacts.apis.io/smallcase/errors/smallcase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smallcase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smallcase/conformance/smallcase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smallcase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smallcase/llms/smallcase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smallcase-llms.txt
- group: agent
  href: https://artifacts.apis.io/smallcase/well-known/smallcase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smallcase-well-known.yml
- group: other
  href: https://artifacts.apis.io/smallcase/hosts/smallcase-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smallcase-hosts.yml
- group: other
  href: https://artifacts.apis.io/smallcase/vendors/smallcase-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/smallcase-vendors.yml
- group: build
  href: https://artifacts.apis.io/smallcase/packages/smallcase-packages.yml
  title: ''
  type: SDKs
  url: packages/smallcase-packages.yml
- group: build
  href: https://artifacts.apis.io/smallcase/packages/smallcase-packages.yml
  title: ''
  type: Packages
  url: packages/smallcase-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.smallcase.com/press/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.gateway.smallcase.com/page/notifications-setup-for-pending-user-actions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smallcase
- group: auth
  href: https://artifacts.apis.io/smallcase/security/smallcase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smallcase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smallcase.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.smallcase.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.smallcase.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.smallcase.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smallcase.com/meta/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smallcase.com/meta/privacy
created: '2026-12-21'
description: smallcase provides a platform for investors to build long‑term wealth through expert‑managed model portfolios that include stocks, exchange‑traded funds (ETFs), direct mutual funds and fixed deposits. Users can access these products via a mobile app that integrates with existing broker accounts and does not require separate demat accounts for mutual funds or deposits. The service is offered in partnership with Indian brokerages and fund houses and is regulated by SEBI and RBI.
image: https://assets.smallcase.com/smallcase/assets/images/brand.jpeg
layout: provider
modified: '2026-12-21'
name: Smallcase
nav: Providers
network: true
overview: 'Smallcase publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Backend API, Engine API, Gateway API, and 1 more. Tagged areas include Investment, Model Portfolios, Stocks, ETFs, and Mutual Funds.


  The Smallcase catalog on APIs.io includes 1 Spectral governance ruleset.


  Smallcase''s developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Smallcase Plans Pricing
  plan_count: 0
  slug: smallcase-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Smallcase API Rules
  rule_count: 45
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 12
  slug: smallcase-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.26
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 60.6
    developer_ergonomics: 52.9
    discoverability: 80.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Smallcase Authentication
  slug: smallcase-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Smallcase Domain Security
  slug: smallcase-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: smallcase-loan-summary
  slug: smallcase-loan-summary
  url: https://artifacts.apis.io/smallcase/skills/smallcase-loan-summary.md
slug: smallcase
tags:
- Investment
- Model Portfolios
- Stocks
- ETFs
- Mutual Funds
- Fixed Deposits
- Financial App
website: https://www.smallcase.com
---
