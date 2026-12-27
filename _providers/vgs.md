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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Very Good Security Agentic Access
  operation_count: 15
  slug: vgs-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.sandbox.verygoodvault.com
  baseurl_source: declared
  description: Tokenization operations on the VGS Vault HTTP API.
  name: Very Good Security Aliases API
  slug: vgs-aliases-api
- baseURL: https://api.sandbox.verygoodvault.com
  baseurl_source: declared
  description: Organization resources on the VGS Accounts API.
  name: Very Good Security Organizations API
  slug: vgs-organizations-api
- baseURL: https://api.sandbox.verygoodvault.com
  baseurl_source: declared
  description: Inbound / outbound proxy route resources on the VGS Accounts API.
  name: Very Good Security Routes API
  slug: vgs-routes-api
- baseURL: https://api.sandbox.verygoodvault.com
  baseurl_source: declared
  description: Vault resources on the VGS Accounts API.
  name: Very Good Security Vaults API
  slug: vgs-vaults-api
artifact_total: 17
collections:
- collection_type: open
  name: Very Good Security (VGS) aliases API
  slug: open-vgs-aliases-api
- collection_type: open
  name: Very Good Security (VGS) aliases organizations API
  slug: open-vgs-organizations-api
- collection_type: open
  name: Very Good Security (VGS) aliases routes API
  slug: open-vgs-routes-api
- collection_type: open
  name: Very Good Security (VGS) aliases vaults API
  slug: open-vgs-vaults-api
- collection_type: open
  name: Very Good Security (VGS) API
  slug: open-vgs
common:
- group: company
  title: ''
  type: Blog
  url: https://www.verygoodsecurity.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.verygoodsecurity.com/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/vgs/agentic-access/vgs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vgs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vgs/security/vgs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vgs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vgs/security/vgs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vgs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vgs/authentication/vgs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vgs-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/verygoodsecurity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/verygoodsecurity
- group: company
  title: ''
  type: Website
  url: https://www.verygoodsecurity.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verygoodsecurity.com
- group: commercial
  href: https://artifacts.apis.io/vgs/plans/vgs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vgs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vgs/rate-limits/vgs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vgs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vgs/finops/vgs-finops.yml
  title: ''
  type: FinOps
  url: finops/vgs-finops.yml
created: '2026-06-20'
description: Very Good Security (VGS) is a data security and tokenization platform that lets companies collect, protect, and exchange sensitive data (cards, PII, bank accounts, credentials) without it touching their own systems, reducing PCI DSS and compliance scope. The platform exposes a Vault HTTP API for tokenization (aliases / redact / reveal), an Accounts management API for vaults, routes, and organizations, and a forward/reverse Proxy that aliases and de-aliases data in transit.
finops:
- has_sources: true
  method: generated
  name: Very Good Security Finops
  primary_unit: ''
  service_category: Security and Identity
  slug: vgs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vgs.png
layout: provider
modified: '2026-10-06'
name: Very Good Security
nav: Providers
network: true
overview: 'Very Good Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Aliases API, Organizations API, Routes API, and 1 more. Tagged areas include Security, Tokenization, Privacy, PCI Compliance, and Vault.


  The Very Good Security catalog on APIs.io includes 1 Spectral governance ruleset.


  Very Good Security''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Very Good Security Plans Pricing
  plan_count: 3
  slug: vgs-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 4
  name: Very Good Security Rate Limits
  slug: vgs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Very Good Security API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: vgs-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.38
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 58.1
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vgs/vgs-2026-06-20T201107.png
security:
- kind: authentication
  name: Very Good Security Authentication
  slug: vgs-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Very Good Security Domain Security
  slug: vgs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Very Good Security Trust Center
  slug: vgs-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: vgs
tags:
- Security
- Tokenization
- Privacy
- PCI Compliance
- Vault
website: https://www.verygoodsecurity.com
---
