---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Monerium Agentic Access
  operation_count: 35
  slug: monerium-agentic-access
  summary_line: 35 operations · 17 acting
api_count: 2
apis:
- baseURL: https://api.monerium.app
  baseurl_source: declared
  description: API for developers to integrate Monerium payments, wallets, and user onboarding functionalities.
  name: Monerium API
  slug: monerium-api
artifact_total: 20
asyncapis:
- description: ''
  name: Monerium Webhooks
  slug: monerium-webhooks
common:
- group: other
  href: https://artifacts.apis.io/monerium/capabilities/monerium-capability-edges.yml
  title: Monerium Business Capability Map
  type: CapabilityMap
  url: capabilities/monerium-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/monerium/changelog/monerium-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/monerium-changelog.yml
- group: start
  href: https://artifacts.apis.io/monerium/sandbox/monerium-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/monerium-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/monerium/authentication/monerium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monerium-authentication.yml
- group: design
  href: https://artifacts.apis.io/monerium/conformance/monerium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monerium-conformance.yml
- group: other
  href: https://artifacts.apis.io/monerium/hosts/monerium-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monerium-hosts.yml
- group: other
  href: https://artifacts.apis.io/monerium/vendors/monerium-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monerium-vendors.yml
- group: build
  href: https://artifacts.apis.io/monerium/packages/monerium-packages.yml
  title: ''
  type: Packages
  url: packages/monerium-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.monerium.com/
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@monerium/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monerium.com/policies/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://monerium.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://monerium.com/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/monerium/
- group: auth
  href: https://artifacts.apis.io/monerium/security/monerium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monerium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monerium.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.monerium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.monerium.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.monerium.com/api/
- group: company
  title: ''
  type: Blog
  url: https://monerium.com/blog/
- group: other
  href: https://artifacts.apis.io/monerium/privacy/monerium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monerium-privacy-policy.yml
created: '2026-10-27'
description: Monerium provides regulated digital money on blockchain, enabling businesses to issue e‑money, automate SEPA payments, and integrate fiat‑backed stablecoins into on‑chain applications. Their API lets developers create accounts, issue tokens, and manage transfers while complying with financial regulations.
image: https://monerium.com/images/monerium-social.jpg
json_schemas:
- name: CorporateDetails
  property_count: 13
  slug: monerium-corporate-details
- name: CorporateForm
  property_count: 7
  slug: monerium-corporate-form
- name: Order
  property_count: 12
  slug: monerium-order
- name: Payment
  property_count: 13
  slug: monerium-payment
- name: PersonalForm
  property_count: 14
  slug: monerium-personal-form
- name: SwapQuote
  property_count: 19
  slug: monerium-swap-quote
jsonld:
- class_count: 42
  name: Monerium Context
  property_count: 106
  slug: monerium-context
layout: provider
modified: '2026-10-27'
name: Monerium
nav: Providers
network: true
overview: 'Monerium publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API. Tagged areas include Fintech, Payments, Blockchain, Digital Currency, and Regulated Money.


  The Monerium catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Monerium''s developer surface includes changelog, sandbox, authentication, support, documentation, API reference, engineering blog, and 14 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Monerium API Rules
  rule_count: 17
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 5
  slug: monerium-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 19.5
      score: 13.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.94
  coverage:
    artifact_dirs: 33
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 58.9
    developer_ergonomics: 58.1
    discoverability: 69.6
    operational_transparency: 19.0
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/monerium/monerium-2026-11-03T135827.png
security:
- kind: authentication
  name: Monerium Authentication
  slug: monerium-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Monerium Domain Security
  slug: monerium-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 7
skills:
- name: auth-token
  slug: monerium-auth-token
  url: https://artifacts.apis.io/monerium/skills/monerium-auth-token.md
- name: auth
  slug: monerium-auth
  url: https://artifacts.apis.io/monerium/skills/monerium-auth.md
- name: create-profile
  slug: monerium-create-profile
  url: https://artifacts.apis.io/monerium/skills/monerium-create-profile.md
- name: create-subscription
  slug: monerium-create-subscription
  url: https://artifacts.apis.io/monerium/skills/monerium-create-subscription.md
- name: get-countries
  slug: monerium-get-countries
  url: https://artifacts.apis.io/monerium/skills/monerium-get-countries.md
- name: list-subscriptions
  slug: monerium-list-subscriptions
  url: https://artifacts.apis.io/monerium/skills/monerium-list-subscriptions.md
- name: welcome
  slug: monerium-welcome
  url: https://artifacts.apis.io/monerium/skills/monerium-welcome.md
slug: monerium
tags:
- Fintech
- Payments
- Blockchain
- Digital Currency
- Regulated Money
website: https://monerium.com/
---
