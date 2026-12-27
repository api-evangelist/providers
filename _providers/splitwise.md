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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://secure.splitwise.com/api/v3.0
  baseurl_source: declared
  description: The comments API from Splitwise — 3 operation(s) for comments.
  name: Splitwise Comments API
  slug: splitwise-comments-api
- baseURL: https://secure.splitwise.com/api/v3.0
  baseurl_source: declared
  description: The expenses API from Splitwise — 6 operation(s) for expenses.
  name: Splitwise Expenses API
  slug: splitwise-expenses-api
- baseURL: https://secure.splitwise.com/api/v3.0
  baseurl_source: declared
  description: The friends API from Splitwise — 5 operation(s) for friends.
  name: Splitwise Friends API
  slug: splitwise-friends-api
- baseURL: https://secure.splitwise.com/api/v3.0
  baseurl_source: declared
  description: 'A Group represents a collection of users who share expenses together. For example, some users use a Group to aggregate expenses related to a home. Others use it to represent a trip. Expenses assigned '
  name: Splitwise Groups API
  slug: splitwise-groups-api
- baseURL: https://secure.splitwise.com/api/v3.0
  baseurl_source: declared
  description: The notifications API from Splitwise — 1 operation(s) for notifications.
  name: Splitwise Notifications API
  slug: splitwise-notifications-api
- baseURL: https://secure.splitwise.com/api/v3.0
  baseurl_source: declared
  conformant_ops: 2
  description: The other API from Splitwise — 2 operation(s) for other.
  name: Splitwise Other API
  slug: splitwise-other-api
- baseURL: https://secure.splitwise.com/api/v3.0
  baseurl_source: declared
  description: Resources to access and modify user information.
  name: Splitwise Users API
  slug: splitwise-users-api
artifact_total: 21
collections:
- collection_type: open
  name: Splitwise comments API
  slug: open-splitwise-comments-api
- collection_type: open
  name: Splitwise comments expenses API
  slug: open-splitwise-expenses-api
- collection_type: open
  name: Splitwise comments friends API
  slug: open-splitwise-friends-api
- collection_type: open
  name: Splitwise comments groups API
  slug: open-splitwise-groups-api
- collection_type: open
  name: Splitwise comments notifications API
  slug: open-splitwise-notifications-api
- collection_type: open
  name: Splitwise comments other API
  slug: open-splitwise-other-api
- collection_type: open
  name: Splitwise comments users API
  slug: open-splitwise-users-api
common:
- group: other
  href: https://artifacts.apis.io/splitwise/capabilities/splitwise-capability-edges.yml
  title: Splitwise Business Capability Map
  type: CapabilityMap
  url: capabilities/splitwise-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.splitwise.com/feed/
- group: other
  href: https://artifacts.apis.io/splitwise/overlays/splitwise-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splitwise-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/splitwise/authentication/splitwise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/splitwise-authentication.yml
- group: auth
  href: https://artifacts.apis.io/splitwise/scopes/splitwise-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/splitwise-scopes.yml
- group: design
  href: https://artifacts.apis.io/splitwise/conventions/splitwise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/splitwise-conventions.yml
- group: design
  href: https://artifacts.apis.io/splitwise/errors/splitwise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/splitwise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/splitwise/data-model/splitwise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/splitwise-data-model.yml
- group: design
  href: https://artifacts.apis.io/splitwise/conformance/splitwise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/splitwise-conformance.yml
- group: design
  href: https://artifacts.apis.io/splitwise/lifecycle/splitwise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/splitwise-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.splitwise.com/
- group: build
  href: https://artifacts.apis.io/splitwise/packages/splitwise-packages.yml
  title: ''
  type: Packages
  url: packages/splitwise-packages.yml
- group: agent
  href: https://artifacts.apis.io/splitwise/mcp/splitwise-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/splitwise-mcp.yml
- group: agent
  href: https://artifacts.apis.io/splitwise/llms/splitwise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/splitwise-llms.txt
- group: agent
  href: https://artifacts.apis.io/splitwise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/splitwise/well-known/splitwise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/splitwise-well-known.yml
- group: auth
  href: https://artifacts.apis.io/splitwise/well-known/splitwise-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/splitwise-security.txt
- group: auth
  href: https://artifacts.apis.io/splitwise/security/splitwise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/splitwise-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/splitwise/security/splitwise-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/splitwise-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/splitwise/security/splitwise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splitwise-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.splitwise.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.splitwise.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.splitwise.com/
- group: start
  title: ''
  type: SignUp
  url: https://secure.splitwise.com/apps
- group: company
  title: ''
  type: Blog
  url: https://blog.splitwise.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.splitwise.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.splitwise.com/privacy
- group: company
  title: ''
  type: Website
  url: https://www.splitwise.com
- group: commercial
  href: https://artifacts.apis.io/splitwise/terms/splitwise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/splitwise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/splitwise/privacy/splitwise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/splitwise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/splitwise/eligibility/splitwise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/splitwise-eligibility.yml
created: '2026-07-17'
description: Splitwise is an expense-sharing and bill-splitting service that helps roommates, travel groups, couples, and friends track shared costs and settle up fairly. Its public Self-Serve REST API (v3.0) lets third-party applications read and manage a user's groups, friends, expenses, comments, and notifications on that user's behalf, authenticating with OAuth 2.0 or a personal API key. Splitwise was added to the API Evangelist network from a venture-capital portfolio lead and has been enriched from its public developer documentation and OpenAPI specification.
image: https://www.splitwise.com/assets/press/logos/sw.svg
layout: provider
modified: '2026-10-06'
name: Splitwise
nav: Providers
network: true
overview: 'Splitwise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Comments API, Expenses API, Friends API, and 4 more. Tagged areas include Company, Consumer, Expense Management, Personal Finance, and Bill Splitting.


  The Splitwise catalog on APIs.io includes 1 Spectral governance ruleset.


  Splitwise''s developer surface includes authentication, documentation, API reference, signup flow, engineering blog, and 26 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Splitwise API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 1
  slug: splitwise-rules
scopes:
- name: Splitwise Scopes
  scope_count: 0
  slug: splitwise-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.74
      facet: regulatory
      mean: 19.5
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.07
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 43.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/splitwise/splitwise-2026-08-17T082029.png
security:
- kind: authentication
  name: Splitwise Authentication
  slug: splitwise-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Splitwise Domain Security
  slug: splitwise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Splitwise Vulnerability Disclosure
  slug: splitwise-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: splitwise-check-group-balances
  slug: splitwise-check-group-balances
  url: https://artifacts.apis.io/splitwise/skills/splitwise-check-group-balances.md
- name: splitwise-log-shared-expense
  slug: splitwise-log-shared-expense
  url: https://artifacts.apis.io/splitwise/skills/splitwise-log-shared-expense.md
slug: splitwise
tags:
- Company
- Consumer
- Expense Management
- Personal Finance
- Bill Splitting
- Payments
- REST API
- OAuth
- Authentication
website: https://www.splitwise.com
---
