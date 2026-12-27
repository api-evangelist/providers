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
    error_semantics: documented
    event_surface_described: verified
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
    pagination_ratio: partial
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 1
  name: Infinicept Agentic Access
  operation_count: 118
  slug: infinicept-agentic-access
  summary_line: 118 operations · 64 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Adjustments API from Infinicept, for adjustments.
  name: Infinicept Adjustments API
  slug: infinicept-adjustments-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Bank Account API from Infinicept, for bank account.
  name: Infinicept Bank Account API
  slug: infinicept-bank-account-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Chargebacks API from Infinicept, for chargebacks.
  name: Infinicept Chargebacks API
  slug: infinicept-chargebacks-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Close Reason API from Infinicept, for close reason.
  name: Infinicept Close Reason API
  slug: infinicept-close-reason-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Commands API from Infinicept, for commands.
  name: Infinicept Commands API
  slug: infinicept-commands-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Event Center API from Infinicept, for event center.
  name: Infinicept Event Center API
  slug: infinicept-event-center-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Funding Instructions API from Infinicept, for funding instructions.
  name: Infinicept Funding Instructions API
  slug: infinicept-funding-instructions-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Funding Return API from Infinicept, for funding return.
  name: Infinicept Funding Return API
  slug: infinicept-funding-return-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Hold Release Reason API from Infinicept, for hold release reason.
  name: Infinicept Hold Release Reason API
  slug: infinicept-hold-release-reason-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Merchant API from Infinicept, for merchant.
  name: Infinicept Merchant API
  slug: infinicept-merchant-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Pending Deposits API from Infinicept, for pending deposits.
  name: Infinicept Pending Deposits API
  slug: infinicept-pending-deposits-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Reports API from Infinicept, for reports.
  name: Infinicept Reports API
  slug: infinicept-reports-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Risk Exception API from Infinicept, for risk exception.
  name: Infinicept Risk Exception API
  slug: infinicept-risk-exception-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Transaction API from Infinicept, for transaction.
  name: Infinicept Transaction API
  slug: infinicept-transaction-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The User API from Infinicept, for user.
  name: Infinicept User API
  slug: infinicept-user-api
- baseURL: https://api.infinicept.com
  baseurl_source: declared
  description: The Webhooks API from Infinicept, for webhooks.
  name: Infinicept Webhooks API
  slug: infinicept-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Infinicept Webhooks
  slug: infinicept-webhooks
common:
- group: other
  href: https://artifacts.apis.io/infinicept/capabilities/infinicept-capability-edges.yml
  title: Infinicept Business Capability Map
  type: CapabilityMap
  url: capabilities/infinicept-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/infinicept/agentic-access/infinicept-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infinicept-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/infinicept/rules/infinicept-rules.yml
  title: ''
  type: Spectral
  url: rules/infinicept-rules.yml
- group: design
  href: https://artifacts.apis.io/infinicept/vocabulary/infinicept-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infinicept-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/infinicept/asyncapi/infinicept-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/infinicept-webhooks.yml
- group: design
  href: https://artifacts.apis.io/infinicept/data-model/infinicept-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infinicept-data-model.yml
- group: auth
  href: https://artifacts.apis.io/infinicept/authentication/infinicept-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infinicept-authentication.yml
- group: build
  href: https://artifacts.apis.io/infinicept/errors/infinicept-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/infinicept-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/infinicept/errors/infinicept-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infinicept-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infinicept/conformance/infinicept-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infinicept-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infinicept/llms/infinicept-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinicept-llms.txt
- group: agent
  href: https://artifacts.apis.io/infinicept/well-known/infinicept-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infinicept-well-known.yml
- group: other
  href: https://artifacts.apis.io/infinicept/hosts/infinicept-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infinicept-hosts.yml
- group: other
  href: https://artifacts.apis.io/infinicept/vendors/infinicept-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infinicept-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.infinicept.com/
- group: start
  title: ''
  type: Sandbox
  url: https://www.infinicept.com/category/sandbox/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.infinicept.com/changelog
- group: auth
  href: https://artifacts.apis.io/infinicept/security/infinicept-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinicept-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infinicept.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.infinicept.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.infinicept.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.infinicept.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.infinicept.com/docs/getting-started-with-infinicept
- group: company
  title: ''
  type: Blog
  url: https://www.infinicept.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infinicept.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infinicept.com/terms-and-conditions/
created: '2026-12-04'
description: Infinicept provides an embedded payments platform and advisory services for software companies, payment facilitators, and financial institutions. It offers white‑label payment solutions, compliance, underwriting, and API‑driven integration, enabling partners to launch, manage, and scale payment programs while retaining control over branding, pricing, and customer relationships.
image: https://www.infinicept.com/wp-content/uploads/2020/04/cropped-Infinicept-logo-social-media.png
layout: provider
modified: '2026-12-04'
name: Infinicept
nav: Providers
network: true
overview: 'Infinicept publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Adjustments API, Bank Account API, Chargebacks API, and 13 more. Tagged areas include Payments, Fintech, Embedded Payments, API Platform, and B2B.


  The Infinicept catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Infinicept''s developer surface includes authentication, sandbox, changelog, documentation, API reference, getting-started guide, engineering blog, and 19 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Infinicept API Rules
  rule_count: 24
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 3
  slug: infinicept-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 37.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.97
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 50.3
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/infinicept/infinicept-2026-12-08T220439.png
security:
- kind: authentication
  name: Infinicept Authentication
  slug: infinicept-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Infinicept Domain Security
  slug: infinicept-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: infinicept
tags:
- Payments
- Fintech
- Embedded Payments
- API Platform
- B2B
website: https://www.infinicept.com/
---
