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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: Formance Agentic Access
  operation_count: 95
  slug: formance-agentic-access
  summary_line: 95 operations · 45 acting
api_count: 1
apis:
- baseURL: https://{organization}.{environment}.formance.cloud/api/ledger
  baseurl_source: declared
  description: OAuth2 / OIDC authorization server, clients, and users.
  name: Formance Auth API
  slug: formance-auth-api
- baseURL: https://{organization}.{environment}.formance.cloud/api/ledger
  baseurl_source: declared
  description: Programmable double-entry ledger (v2).
  name: Formance Ledger API
  slug: formance-ledger-api
- baseURL: https://{organization}.{environment}.formance.cloud/api/ledger
  baseurl_source: declared
  description: Flows workflows, instances, and triggers (v2).
  name: Formance Orchestration API
  slug: formance-orchestration-api
- baseURL: https://{organization}.{environment}.formance.cloud/api/ledger
  baseurl_source: declared
  description: Unified payments connectivity, connectors, and transfers.
  name: Formance Payments API
  slug: formance-payments-api
- baseURL: https://{organization}.{environment}.formance.cloud/api/ledger
  baseurl_source: declared
  description: Reconciliation policies and runs.
  name: Formance Reconciliation API
  slug: formance-reconciliation-api
- baseURL: https://{organization}.{environment}.formance.cloud/api/ledger
  baseurl_source: declared
  description: Cross-module search.
  name: Formance Search API
  slug: formance-search-api
- baseURL: https://{organization}.{environment}.formance.cloud/api/ledger
  baseurl_source: declared
  description: White-label wallets, balances, and holds.
  name: Formance Wallets API
  slug: formance-wallets-api
- baseURL: https://{organization}.{environment}.formance.cloud/api/ledger
  baseurl_source: declared
  description: Webhook subscription configuration.
  name: Formance Webhooks API
  slug: formance-webhooks-api
artifact_total: 26
collections:
- collection_type: open
  name: Formance Platform Auth API
  slug: open-formance-auth-api
- collection_type: open
  name: Formance Platform Auth Ledger API
  slug: open-formance-ledger-api
- collection_type: open
  name: Formance Platform Auth Orchestration API
  slug: open-formance-orchestration-api
- collection_type: open
  name: Formance Platform Auth Payments API
  slug: open-formance-payments-api
- collection_type: open
  name: Formance Platform Auth Reconciliation API
  slug: open-formance-reconciliation-api
- collection_type: open
  name: Formance Platform Auth Search API
  slug: open-formance-search-api
- collection_type: open
  name: Formance Platform Auth Wallets API
  slug: open-formance-wallets-api
- collection_type: open
  name: Formance Platform Auth Webhooks API
  slug: open-formance-webhooks-api
- collection_type: open
  name: Formance Platform API
  slug: open-formance
common:
- group: other
  href: https://artifacts.apis.io/formance/capabilities/formance-capability-edges.yml
  title: Formance Business Capability Map
  type: CapabilityMap
  url: capabilities/formance-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/formance/agentic-access/formance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/formance/security/formance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/formance-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/formance/security/formance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/formance/authentication/formance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formance-authentication.yml
- group: auth
  href: https://artifacts.apis.io/formance/scopes/formance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/formance-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/formancehq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/formance
- group: company
  title: ''
  type: Website
  url: https://www.formance.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.formance.com
- group: commercial
  href: https://artifacts.apis.io/formance/plans/formance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formance-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/formance/rate-limits/formance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/formance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/formance/finops/formance-finops.yml
  title: ''
  type: FinOps
  url: finops/formance-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.formance.com/blog/rss.xml
created: '2026-07-01'
description: Formance builds open-source financial infrastructure for money movement. The platform pairs a programmable double-entry Ledger (with the Numscript DSL) with a unified Payments connectivity layer and Flows orchestration, plus Wallets, Reconciliation, Auth, and Webhooks. It is delivered as open-source components and as a managed multi-tenant Formance Cloud, exposing REST APIs secured with OAuth2 client-credentials Bearer tokens.
finops:
- has_sources: true
  method: generated
  name: Formance Finops
  primary_unit: ''
  service_category: Financial Infrastructure
  slug: formance-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/formance.png
layout: provider
modified: '2026-07-01'
name: Formance
nav: Providers
network: true
overview: 'Formance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Ledger API, Orchestration API, and 5 more. Tagged areas include Financial Infrastructure, Ledger, Double-Entry, Payments, and Orchestration.


  The Formance catalog on APIs.io includes 1 Spectral governance ruleset.


  Formance''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Formance Plans Pricing
  plan_count: 3
  slug: formance-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Formance Rate Limits
  slug: formance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Formance API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: formance-rules
scopes:
- name: Formance Scopes
  scope_count: 6
  slug: formance-scopes
  summary_line: 6 scopes · clientCredentials
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 19.5
      score: 26.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.4
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/formance/formance-2026-07-25T214946.png
security:
- kind: authentication
  name: Formance Authentication
  slug: formance-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Formance Domain Security
  slug: formance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Formance Vulnerability Disclosure
  slug: formance-vulnerability-disclosure
  summary_line: no policy recorded
slug: formance
tags:
- Financial Infrastructure
- Ledger
- Double-Entry
- Payments
- Orchestration
- Money Movement
- Open Source
- Fintech
website: https://www.formance.com
---
