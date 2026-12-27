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
  - sandbox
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Spring in Africa Agentic Access
  operation_count: 30
  slug: spring-in-africa-agentic-access
  summary_line: 30 operations · 22 acting
api_count: 2
apis:
- baseURL: https://api.wallets.africa
  baseurl_source: declared
  description: The Airtime API API from Spring in Africa, for airtime api.
  name: Spring in Africa Airtime API
  slug: spring-in-africa-airtime-api-api
- baseURL: https://api.wallets.africa
  baseurl_source: declared
  description: You can create up to three virtual naira and physical naira cards using this Api, perform transactions such as card funding, card withdrawal, card deactivation and re-activation. To create an unlimite
  name: Spring in Africa Cards API
  slug: spring-in-africa-cards-api-api
- baseURL: https://api.wallets.africa
  baseurl_source: declared
  description: The Payouts API API from Spring in Africa, for payouts api.
  name: Spring in Africa Payouts API
  slug: spring-in-africa-payouts-api-api
- baseURL: https://api.wallets.africa
  baseurl_source: declared
  description: The Self API from Spring in Africa, for self.
  name: Spring in Africa Self API
  slug: spring-in-africa-self-api
- baseURL: https://api.wallets.africa
  baseurl_source: declared
  description: The Wallets API API from Spring in Africa, for wallets api.
  name: Spring in Africa Wallets API
  slug: spring-in-africa-wallets-api-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/spring-in-africa/agentic-access/spring-in-africa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spring-in-africa-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/spring-in-africa/rules/spring-in-africa-rules.yml
  title: ''
  type: Spectral
  url: rules/spring-in-africa-rules.yml
- group: design
  href: https://artifacts.apis.io/spring-in-africa/vocabulary/spring-in-africa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spring-in-africa-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spring-in-africa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spring-in-africa/conventions/spring-in-africa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spring-in-africa-conventions.yml
- group: start
  href: https://artifacts.apis.io/spring-in-africa/sandbox/spring-in-africa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spring-in-africa-sandbox.yml
- group: design
  href: https://artifacts.apis.io/spring-in-africa/lifecycle/spring-in-africa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spring-in-africa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spring-in-africa/errors/spring-in-africa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spring-in-africa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spring-in-africa/conformance/spring-in-africa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spring-in-africa-conformance.yml
- group: other
  href: https://artifacts.apis.io/spring-in-africa/overlays/spring-in-africa-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spring-in-africa-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spring-in-africa/hosts/spring-in-africa-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spring-in-africa-hosts.yml
- group: other
  href: https://artifacts.apis.io/spring-in-africa/vendors/spring-in-africa-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spring-in-africa-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spring-in-africa/authentication/spring-in-africa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spring-in-africa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spring-in-africa/security/spring-in-africa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spring-in-africa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.springinafrica.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.springinafrica.com/articles.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/springinafrica
- group: company
  title: ''
  type: Twitter
  url: https://x.com/thespringafrica
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/thespringafrica
created: '2026-12-23'
description: Spring in Africa (formerly Wallets Africa; legal entity Wallets Africa Inc.) is a Y Combinator-backed African fintech company offering a digital wallet that combines fiat and digital-asset payments. Users can receive money from anyone with just a username, create custom payment links that accept bank transfers or cryptocurrency, view on-chain ether transactions in USD, and buy airtime from their fiat balance. It also runs a Spring for Businesses offering. No public developer API documentation was found on its sites.
image: https://www.springinafrica.com/content/wallet2/images/favicon.png
layout: provider
modified: '2026-12-23'
name: Spring in Africa
nav: Providers
network: true
overview: 'Spring in Africa publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Airtime API, Cards API, Payouts API, and 2 more. Tagged areas include Company, Fintech, Digital Wallet, Payments, and Africa.


  The Spring in Africa catalog on APIs.io includes 1 Spectral governance ruleset.


  Spring in Africa''s developer surface includes sandbox, authentication, and 17 more developer resources.'
plans:
- name: Spring in Africa Plans Pricing
  plan_count: 0
  slug: spring-in-africa-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Spring in Africa Rate Limits
  slug: spring-in-africa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Spring in Africa API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: spring-in-africa-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.04
  coverage:
    artifact_dirs: 23
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 51.1
    developer_ergonomics: 33.8
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Spring in Africa Authentication
  slug: spring-in-africa-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spring in Africa Domain Security
  slug: spring-in-africa-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: bank-payout
  slug: spring-in-africa-bank-payout
  url: https://artifacts.apis.io/spring-in-africa/skills/spring-in-africa-bank-payout.md
- name: issue-and-manage-a-card
  slug: spring-in-africa-issue-and-manage-a-card
  url: https://artifacts.apis.io/spring-in-africa/skills/spring-in-africa-issue-and-manage-a-card.md
- name: provision-and-fund-a-wallet
  slug: spring-in-africa-provision-and-fund-a-wallet
  url: https://artifacts.apis.io/spring-in-africa/skills/spring-in-africa-provision-and-fund-a-wallet.md
- name: purchase-airtime
  slug: spring-in-africa-purchase-airtime
  url: https://artifacts.apis.io/spring-in-africa/skills/spring-in-africa-purchase-airtime.md
slug: spring-in-africa
tags:
- Company
- Fintech
- Digital Wallet
- Payments
- Africa
- Cryptocurrency
- Digital Assets
website: https://www.springinafrica.com/
---
