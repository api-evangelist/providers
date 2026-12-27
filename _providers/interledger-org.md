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
  band: agent-ready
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Interledger Foundation Agentic Access
  operation_count: 17
  slug: interledger-org-agentic-access
  summary_line: 17 operations · 9 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: GraphQL Admin API of Rafiki, Interledger's open-source Open Payments and ILP reference implementation, for account servicing entities to manage assets, peers, wallet addresses, liquidity and payments;
  name: Rafiki Backend Admin GraphQL API
  slug: rafiki-backend-admin
- description: GraphQL Admin API of the Rafiki authorization server for listing and revoking Open Payments grants; self-hosted by each operator, so no public base URL exists.
  name: Rafiki Auth Admin GraphQL API
  slug: rafiki-auth-admin
- baseURL: https://auth.interledger-test.dev
  baseurl_source: declared
  description: Grant operations
  name: Interledger Foundation Grant API
  slug: interledger-org-grant-api
- baseURL: https://ilp.interledger-test.dev
  baseurl_source: declared
  description: incoming payment operations
  name: Interledger Foundation Incoming Payment API
  slug: interledger-org-incoming-payment-api
- baseURL: https://ilp.interledger-test.dev
  baseurl_source: declared
  description: outgoing payment operations
  name: Interledger Foundation Outgoing Payment API
  slug: interledger-org-outgoing-payment-api
- baseURL: https://ilp.interledger-test.dev
  baseurl_source: declared
  description: quote operations
  name: Interledger Foundation Quote API
  slug: interledger-org-quote-api
- baseURL: https://auth.interledger-test.dev
  baseurl_source: declared
  description: Token operations
  name: Interledger Foundation Token API
  slug: interledger-org-token-api
- baseURL: https://ilp.interledger-test.dev/alice
  baseurl_source: declared
  description: wallet address operations
  name: Interledger Foundation Wallet Address API
  slug: interledger-org-wallet-address-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/interledger-org/agentic-access/interledger-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/interledger-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/interledger-org/rules/interledger-org-rules.yml
  title: ''
  type: Spectral
  url: rules/interledger-org-rules.yml
- group: design
  href: https://artifacts.apis.io/interledger-org/json-ld/interledger-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/interledger-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/interledger-org/vocabulary/interledger-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/interledger-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/interledger-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/interledger-org/data-model/interledger-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/interledger-org-data-model.yml
- group: operate
  href: https://artifacts.apis.io/interledger-org/changelog/interledger-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/interledger-org-changelog.yml
- group: design
  href: https://artifacts.apis.io/interledger-org/conventions/interledger-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/interledger-org-conventions.yml
- group: start
  href: https://artifacts.apis.io/interledger-org/sandbox/interledger-org-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/interledger-org-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/interledger-org/security/interledger-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/interledger-org-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/interledger-org/lifecycle/interledger-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/interledger-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/interledger-org/errors/interledger-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/interledger-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/interledger-org/conformance/interledger-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/interledger-org-conformance.yml
- group: other
  href: https://artifacts.apis.io/interledger-org/overlays/interledger-org-open-payments-auth-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/interledger-org-open-payments-auth-server-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/interledger-org/llms/interledger-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/interledger-org-llms.txt
- group: auth
  href: https://artifacts.apis.io/interledger-org/well-known/interledger-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/interledger-org-security.txt
- group: auth
  href: https://artifacts.apis.io/interledger-org/well-known/interledger-org-learn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/interledger-org-learn-security.txt
- group: agent
  href: https://artifacts.apis.io/interledger-org/well-known/interledger-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/interledger-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/interledger-org/hosts/interledger-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/interledger-org-hosts.yml
- group: build
  href: https://artifacts.apis.io/interledger-org/integrations/interledger-org-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/interledger-org-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/interledger-org/vendors/interledger-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/interledger-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/interledger-org/packages/interledger-org-packages.yml
  title: ''
  type: Packages
  url: packages/interledger-org-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://interledger.org/grant/innovation/sdk/
- group: auth
  href: https://artifacts.apis.io/interledger-org/authentication/interledger-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/interledger-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/interledger-org/security/interledger-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/interledger-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/interledger-org/security/interledger-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interledger-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://interledger.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://interledger.org/tech/dev-portal/
- group: docs
  title: ''
  type: Documentation
  url: https://openpayments.dev/
- group: company
  title: ''
  type: Blog
  url: https://interledger.org/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/interledger
- group: operate
  title: ''
  type: Support
  url: https://interledger.org/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://interledger.org/faq/
- group: operate
  title: ''
  type: Community
  url: https://community.interledger.org/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.interledger.org/
- group: start
  title: ''
  type: SignUp
  url: https://community.interledger.org/enter?state=new-user
- group: commercial
  title: ''
  type: TermsOfService
  url: https://interledger.org/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://interledger.org/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://interledger.org/about-us/
- group: other
  title: ''
  type: Leadership
  url: https://interledger.org/team/
- group: company
  title: ''
  type: Newsroom
  url: https://interledger.org/press/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/interledger-foundation/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@InterledgerFoundation
- group: other
  title: ''
  type: X
  url: https://x.com/interledger
created: '2026-12-24'
description: Interledger Foundation is a nonprofit that builds open payment infrastructure, funds innovators, and works to make financial systems interoperate for everyone. It stewards the Interledger Protocol (ILP), the Open Payments API standard for initiating and receiving payments between accounts at different providers, the Rafiki open-source reference implementation for account servicing entities, and the Web Monetization browser standard, and runs grant, fellowship and education programs alongside a developer portal, community forum and public GitHub organization.
image: https://interledger.org/img/og-foundation.png
json_schemas:
- name: access_token
  property_count: 4
  slug: interledger-org-access-token
- name: amount
  property_count: 3
  slug: interledger-org-amount
- name: continuation-request
  property_count: 1
  slug: interledger-org-continuation-request
- name: continue
  property_count: 3
  slug: interledger-org-continue
- name: grant-request
  property_count: 0
  slug: interledger-org-grant-request
- name: Incoming Payment
  property_count: 8
  slug: interledger-org-incoming-payment
- name: Incoming payment without an access token
  property_count: 8
  slug: interledger-org-incoming-payment-without-access-token
- name: interact-response
  property_count: 2
  slug: interledger-org-interact-response
- name: JSON Web Key Set document
  property_count: 1
  slug: interledger-org-json-web-key-set
- name: Outgoing Payment
  property_count: 10
  slug: interledger-org-outgoing-payment
- name: Outgoing Payment With Grant Spent Amounts
  property_count: 12
  slug: interledger-org-outgoing-payment-with-spent-amounts
- name: Quote
  property_count: 8
  slug: interledger-org-quote
- name: subject
  property_count: 1
  slug: interledger-org-subject
- name: Wallet Address
  property_count: 6
  slug: interledger-org-wallet-address
jsonld:
- class_count: 42
  name: Interledger Org Context
  property_count: 67
  slug: interledger-org-context
layout: provider
modified: '2026-12-24'
name: Interledger Foundation
nav: Providers
network: true
overview: 'Interledger Foundation publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Grant API, Incoming Payment API, Outgoing Payment API, and 5 more. Tagged areas include Company, Payments, Interledger, Open Payments, and Open Source.


  The Interledger Foundation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Interledger Foundation''s developer surface includes changelog, sandbox, authentication, documentation, engineering blog, support, FAQ, and 37 more developer resources.'
plans:
- name: Interledger Foundation Plans Pricing
  plan_count: 0
  slug: interledger-org-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Interledger Foundation Rate Limits
  slug: interledger-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Interledger Foundation API Rules
  rule_count: 60
  severity_counts:
    error: 49
    hint: 0
    info: 7
    warn: 4
  slug: interledger-org-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.22
  coverage:
    artifact_dirs: 30
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 76.4
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 42.9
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
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Interledger Foundation Authentication
  slug: interledger-org-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Interledger Foundation Domain Security
  slug: interledger-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Interledger Foundation Vulnerability Disclosure
  slug: interledger-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: manage-grants
  slug: interledger-org-manage-grants
  url: https://artifacts.apis.io/interledger-org/skills/interledger-org-manage-grants.md
- name: receive-payment
  slug: interledger-org-receive-payment
  url: https://artifacts.apis.io/interledger-org/skills/interledger-org-receive-payment.md
- name: send-payment
  slug: interledger-org-send-payment
  url: https://artifacts.apis.io/interledger-org/skills/interledger-org-send-payment.md
slug: interledger-org
tags:
- Company
- Payments
- Interledger
- Open Payments
- Open Source
- Non-Profit
- Interoperability
- Web Monetization
website: https://interledger.org
---
