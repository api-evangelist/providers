---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Spinwheel Agentic Access
  operation_count: 36
  slug: spinwheel-agentic-access
  summary_line: 36 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.spinwheel.io/v1
  baseurl_source: declared
  description: Add and manage user bank accounts.
  name: Spinwheel Bank Accounts API
  slug: spinwheel-bank-accounts-api
- baseURL: https://api.spinwheel.io/v1
  baseurl_source: declared
  description: Order and retrieve Equifax-backed debt profiles and credit reports.
  name: Spinwheel Credit Data API
  slug: spinwheel-credit-data-api
- baseURL: https://api.spinwheel.io/v1
  baseurl_source: declared
  description: Request, poll, and update liability data and refresh subscriptions.
  name: Spinwheel Liabilities API
  slug: spinwheel-liabilities-api
- baseURL: https://api.spinwheel.io/v1
  baseurl_source: declared
  description: Manage payment requests, payers, and transactions.
  name: Spinwheel Payments API
  slug: spinwheel-payments-api
- baseURL: https://api.spinwheel.io/v1
  baseurl_source: declared
  description: Constants and vehicle reference data.
  name: Spinwheel Reference API
  slug: spinwheel-reference-api
- baseURL: https://api.spinwheel.io/v1
  baseurl_source: declared
  description: Connect and manage users via SMS, KBA, phone, profile, or network token.
  name: Spinwheel Users API
  slug: spinwheel-users-api
- baseURL: https://api.spinwheel.io/v1
  baseurl_source: declared
  description: Register and manage webhook endpoints.
  name: Spinwheel Webhooks API
  slug: spinwheel-webhooks-api
artifact_total: 25
collections:
- collection_type: open
  name: Spinwheel Embedded Debt Solutions Bank Accounts API
  slug: open-spinwheel-bank-accounts-api
- collection_type: open
  name: Spinwheel Embedded Debt Solutions Bank Accounts Credit Data API
  slug: open-spinwheel-credit-data-api
- collection_type: open
  name: Spinwheel Embedded Debt Solutions Bank Accounts Liabilities API
  slug: open-spinwheel-liabilities-api
- collection_type: open
  name: Spinwheel Embedded Debt Solutions Bank Accounts Payments API
  slug: open-spinwheel-payments-api
- collection_type: open
  name: Spinwheel Embedded Debt Solutions Bank Accounts Reference API
  slug: open-spinwheel-reference-api
- collection_type: open
  name: Spinwheel Embedded Debt Solutions Bank Accounts Users API
  slug: open-spinwheel-users-api
- collection_type: open
  name: Spinwheel Embedded Debt Solutions Bank Accounts Webhooks API
  slug: open-spinwheel-webhooks-api
- collection_type: open
  name: Spinwheel Embedded Debt Solutions API
  slug: open-spinwheel
common:
- group: design
  href: https://artifacts.apis.io/spinwheel/rules/spinwheel-rules.yml
  title: ''
  type: Spectral
  url: rules/spinwheel-rules.yml
- group: design
  href: https://artifacts.apis.io/spinwheel/vocabulary/spinwheel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spinwheel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spinwheel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/spinwheel/changelog/spinwheel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spinwheel-changelog.yml
- group: design
  href: https://artifacts.apis.io/spinwheel/conformance/spinwheel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spinwheel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spinwheel/llms/spinwheel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spinwheel-llms.txt
- group: agent
  href: https://artifacts.apis.io/spinwheel/well-known/spinwheel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spinwheel-well-known.yml
- group: other
  href: https://artifacts.apis.io/spinwheel/hosts/spinwheel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spinwheel-hosts.yml
- group: build
  href: https://artifacts.apis.io/spinwheel/integrations/spinwheel-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spinwheel-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spinwheel/vendors/spinwheel-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spinwheel-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spinwheel.io/legal/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.spinwheel.io/auth/signIn
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.spinwheel.io/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spinwheel.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spinwheel.io/docs/getting-started/llms.txt
- group: other
  href: https://artifacts.apis.io/spinwheel/capabilities/spinwheel-capability-edges.yml
  title: Spinwheel Business Capability Map
  type: X-CapabilityMap
  url: capabilities/spinwheel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spinwheel/agentic-access/spinwheel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spinwheel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spinwheel/security/spinwheel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spinwheel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spinwheel/authentication/spinwheel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spinwheel-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.spinwheel.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spinwheel.io
- group: commercial
  href: https://artifacts.apis.io/spinwheel/plans/spinwheel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spinwheel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spinwheel/rate-limits/spinwheel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spinwheel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spinwheel/finops/spinwheel-finops.yml
  title: ''
  type: FinOps
  url: finops/spinwheel-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.spinwheel.io/blog
created: '2026-06-20'
description: Spinwheel is an embedded credit and debt data platform. Its REST API and drop-in modules connect a consumer (via SMS, KBA, phone, or network token), pull an Equifax-backed debt profile across credit cards, student, auto, home, and personal loans, refresh real-time liability balances and payoff quotes, and originate bank-account-funded payments - all surfaced to partners as user-scoped endpoints and webhook events.
finops:
- has_sources: true
  method: generated
  name: Spinwheel Finops
  primary_unit: ''
  service_category: Financial Services
  slug: spinwheel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spinwheel.png
layout: provider
modified: '2026-06-20'
name: Spinwheel
nav: Providers
network: true
overview: 'Spinwheel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bank Accounts API, Credit Data API, Liabilities API, and 4 more. Tagged areas include Fintech, Credit Data, Debt, Liabilities, and Payments.


  The Spinwheel catalog on APIs.io includes 1 Spectral governance ruleset.


  Spinwheel''s developer surface includes changelog, API reference, getting-started guide, authentication, documentation, engineering blog, and 19 more developer resources.'
plans:
- name: Spinwheel Plans Pricing
  plan_count: 2
  slug: spinwheel-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: Spinwheel Rate Limits
  slug: spinwheel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Spinwheel API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: spinwheel-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 19.5
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.0
  coverage:
    artifact_dirs: 27
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.6
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 49.2
    developer_ergonomics: 54.1
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 25.4
  provenance:
    agentic_access: derived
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
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spinwheel/spinwheel-2026-06-20T194318.png
security:
- kind: authentication
  name: Spinwheel Authentication
  slug: spinwheel-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spinwheel Domain Security
  slug: spinwheel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: spinwheel-connect-user-sms
  slug: spinwheel-connect-user-sms
  url: https://artifacts.apis.io/spinwheel/skills/spinwheel-connect-user-sms.md
- name: spinwheel-manage-bank-account
  slug: spinwheel-manage-bank-account
  url: https://artifacts.apis.io/spinwheel/skills/spinwheel-manage-bank-account.md
- name: spinwheel-request-liability-data
  slug: spinwheel-request-liability-data
  url: https://artifacts.apis.io/spinwheel/skills/spinwheel-request-liability-data.md
slug: spinwheel
tags:
- Fintech
- Credit Data
- Debt
- Liabilities
- Payments
- Embedded Finance
website: https://www.spinwheel.io
---
