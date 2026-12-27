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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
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
  score: 30.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://partner.upgrade.com/api/flexpay
  baseurl_source: declared
  description: Marketing Offers API
  name: Upgrade Marketing Offers API
  slug: upgrade-marketing-offers-api
- baseURL: https://partner.upgrade.com/api/flexpay
  baseurl_source: declared
  description: Checkout Orders API
  name: Upgrade Orders API
  slug: upgrade-orders-api
- baseURL: https://partner.upgrade.com/api/flexpay
  baseurl_source: declared
  description: Transactions API (Direct Settle disbursement)
  name: Upgrade Transactions API
  slug: upgrade-transactions-api
artifact_total: 14
collections:
- collection_type: open
  name: Flex Pay API (Upgrade) Marketing Offers API
  slug: open-upgrade-marketing-offers-api
- collection_type: open
  name: Flex Pay API (Upgrade) Marketing Offers Orders API
  slug: open-upgrade-orders-api
- collection_type: open
  name: Flex Pay API (Upgrade) Marketing Offers Transactions API
  slug: open-upgrade-transactions-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/upgrade/overview
- group: other
  href: https://artifacts.apis.io/upgrade/capabilities/upgrade-capability-edges.yml
  title: Upgrade Business Capability Map
  type: CapabilityMap
  url: capabilities/upgrade-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/upgrade/overlays/upgrade-flexpay-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/upgrade-flexpay-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/upgrade/security/upgrade-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/upgrade-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.upgrade.com/
- group: auth
  href: https://artifacts.apis.io/upgrade/security/upgrade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upgrade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.upgrade.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.uplift.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uplift.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.uplift.com/apidocs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.uplift.com/docs/how-to-use-this-guide
- group: operate
  title: ''
  type: Support
  url: https://www.upgrade.com/help/
- group: auth
  href: https://artifacts.apis.io/upgrade/authentication/upgrade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upgrade-authentication.yml
- group: agent
  href: https://artifacts.apis.io/upgrade/llms/upgrade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upgrade-llms.txt
- group: start
  href: https://artifacts.apis.io/upgrade/sandbox/upgrade-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/upgrade-sandbox.yml
- group: design
  href: https://artifacts.apis.io/upgrade/errors/upgrade-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/upgrade-error-codes.yml
- group: design
  href: https://artifacts.apis.io/upgrade/conventions/upgrade-conventions.yml
  title: ''
  type: Conventions
  url: conventions/upgrade-conventions.yml
- group: design
  href: https://artifacts.apis.io/upgrade/conventions/upgrade-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/upgrade-conventions.yml
- group: design
  href: https://artifacts.apis.io/upgrade/conformance/upgrade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upgrade-conformance.yml
- group: design
  href: https://artifacts.apis.io/upgrade/components/upgrade-components.yml
  title: ''
  type: Components
  url: components/upgrade-components.yml
- group: design
  href: https://artifacts.apis.io/upgrade/data-model/upgrade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upgrade-data-model.yml
- group: agent
  href: https://artifacts.apis.io/upgrade/mcp/upgrade-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/upgrade-mcp.yml
- group: agent
  href: https://artifacts.apis.io/upgrade/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/upgrade/security/upgrade-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upgrade-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.upgrade.com/security/
- group: build
  href: https://artifacts.apis.io/upgrade/packages/upgrade-packages.yml
  title: ''
  type: Packages
  url: packages/upgrade-packages.yml
- group: build
  href: https://artifacts.apis.io/upgrade/packages/upgrade-packages.yml
  title: ''
  type: SDKs
  url: packages/upgrade-packages.yml
- group: design
  href: https://artifacts.apis.io/upgrade/lifecycle/upgrade-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/upgrade-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upgrade.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upgrade.com/funnel/borrower-documents/TERMS_OF_USE
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upgrade.com/funnel/borrower-documents/PRIVACY_POLICY?productType=PERSONAL_LOAN
- group: start
  title: ''
  type: Login
  url: https://www.upgrade.com/portal/
- group: commercial
  href: https://artifacts.apis.io/upgrade/terms/upgrade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upgrade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upgrade/privacy/upgrade-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upgrade-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upgrade/eligibility/upgrade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/upgrade-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/upgrade/ai-preferences/upgrade-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/upgrade-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/upgrade/data-license/upgrade-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/upgrade-data-license.yml
created: '2026-07-17'
description: 'Upgrade is a San Francisco-based consumer fintech offering personal loans, the Upgrade Card, Rewards Checking, savings accounts, and Flex Pay — the buy now, pay later platform formerly known as Uplift, serving travel and retail merchants in the US and Canada. Upgrade is a financial technology company, not a bank; products are offered through bank partners. Its developer surface is the Flex Pay partner platform: OAuth 2.0-secured Marketing Offers, Checkout Orders, and Transactions REST APIs, an embeddable up.js checkout with the up-from-pricing web component, and iOS/Android SDKs, documented at docs.uplift.com.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upgrade.png
layout: provider
modified: '2026-07-21'
name: Upgrade
nav: Providers
network: true
overview: 'Upgrade is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Marketing Offers API, Orders API, and Transactions API. Tagged areas include Company, Fintech, Lending, Buy Now Pay Later, and Payments.


  The Upgrade catalog on APIs.io includes 1 Spectral governance ruleset.


  Upgrade''s developer surface includes documentation, API reference, getting-started guide, support, authentication, sandbox, and 31 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Upgrade API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: upgrade-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.27
      facet: regulatory
      mean: 19.5
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.45
  coverage:
    artifact_dirs: 32
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 16.0
    developer_ergonomics: 70.3
    discoverability: 78.6
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 45.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/upgrade/upgrade-2026-08-17T082636.png
security:
- kind: authentication
  name: Upgrade Authentication
  slug: upgrade-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Upgrade Domain Security
  slug: upgrade-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Upgrade Vulnerability Disclosure
  slug: upgrade-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Upgrade Trust Center
  slug: upgrade-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Create, confirm, and get paid for a Flex Pay order
  slug: upgrade-checkout-order-and-payout
  url: https://artifacts.apis.io/upgrade/skills/upgrade-checkout-order-and-payout.md
- name: Direct Settle transactions (authorize, capture, void, refund)
  slug: upgrade-direct-settle-transactions
  url: https://artifacts.apis.io/upgrade/skills/upgrade-direct-settle-transactions.md
- name: Show Flex Pay monthly pricing with the Marketing Offers API
  slug: upgrade-marketing-offers
  url: https://artifacts.apis.io/upgrade/skills/upgrade-marketing-offers.md
slug: upgrade
tags:
- Company
- Fintech
- Lending
- Buy Now Pay Later
- Payments
- Credit Cards
- Banking
- Travel
website: https://www.upgrade.com
---
