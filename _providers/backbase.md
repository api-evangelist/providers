---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: BackBase Agentic Access
  operation_count: 26
  slug: backbase-agentic-access
  summary_line: 26 operations · 10 acting
api_count: 2
apis:
- baseURL: https://api.backbase.com
  baseurl_source: declared
  description: Payment approval API.
  name: BackBase Approve API
  slug: backbase-approve-api
- baseURL: https://api.backbase.com
  baseurl_source: declared
  description: The bbt API from BackBase — 1 operation(s) for bbt.
  name: BackBase Bbt API
  slug: backbase-bbt-api
- baseURL: https://api.backbase.com
  baseurl_source: declared
  description: The patch API from BackBase — 1 operation(s) for patch.
  name: BackBase Patch API
  slug: backbase-patch-api
- baseURL: https://api.backbase.com
  baseurl_source: declared
  description: Core payments API.
  name: BackBase Payment Orders API
  slug: backbase-payment-orders-api
- baseURL: https://api.backbase.com
  baseurl_source: declared
  description: The test API from BackBase — 4 operation(s) for test.
  name: BackBase Test API
  slug: backbase-test-api
- baseURL: https://api.backbase.com
  baseurl_source: declared
  description: Utility endpoints.
  name: BackBase Utility API
  slug: backbase-utility-api
- baseURL: https://api.backbase.com
  baseurl_source: declared
  description: Validation of a payment.
  name: BackBase Validate API
  slug: backbase-validate-api
- baseURL: https://api.backbase.com
  baseurl_source: declared
  description: The wallet API from BackBase — 2 operation(s) for wallet.
  name: BackBase Wallet API
  slug: backbase-wallet-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/backbase/capabilities/backbase-capability-edges.yml
  title: BackBase Business Capability Map
  type: CapabilityMap
  url: capabilities/backbase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/backbase/agentic-access/backbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/backbase-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/backbase/rules/backbase-rules.yml
  title: ''
  type: Spectral
  url: rules/backbase-rules.yml
- group: design
  href: https://artifacts.apis.io/backbase/json-ld/backbase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/backbase-context.jsonld
- group: design
  href: https://artifacts.apis.io/backbase/vocabulary/backbase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/backbase-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/backbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/backbase/data-model/backbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/backbase-data-model.yml
- group: design
  href: https://artifacts.apis.io/backbase/errors/backbase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/backbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/backbase/conformance/backbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/backbase-conformance.yml
- group: other
  href: https://artifacts.apis.io/backbase/overlays/backbase-payment-order-client-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/backbase-payment-order-client-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/backbase/llms/backbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backbase-llms.txt
- group: other
  href: https://artifacts.apis.io/backbase/hosts/backbase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backbase-hosts.yml
- group: other
  href: https://artifacts.apis.io/backbase/vendors/backbase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/backbase-vendors.yml
- group: build
  href: https://artifacts.apis.io/backbase/packages/backbase-packages.yml
  title: ''
  type: SDKs
  url: packages/backbase-packages.yml
- group: build
  href: https://artifacts.apis.io/backbase/packages/backbase-packages.yml
  title: ''
  type: Packages
  url: packages/backbase-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.backbase.com/about/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.backbase.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.backbase.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://www.backbase.com/insight/guides
- group: company
  title: ''
  type: Blog
  url: https://www.backbase.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.backbase.com/blog/agentic-onboarding-commercial-banking
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Backbase
- group: auth
  href: https://artifacts.apis.io/backbase/security/backbase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/backbase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/backbase/security/backbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backbase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.backbase.com
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/Backbase/backbase-openapi-tools/blob/6290a82f514c77c90e697555040df39820e15024/boat-quay/openapi-rules.yml
- group: other
  href: https://artifacts.apis.io/backbase/privacy/backbase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/backbase-privacy-policy.yml
created: '2026-09-27'
description: BackBase provides an AI-native Banking Operating System that enables banks to deliver digital experiences, integrate open banking, and accelerate product innovation. The platform offers modular components for customer engagement, core banking, risk management, and marketplace extensions, helping financial institutions modernize their services and improve operational efficiency.
image: https://cdn.prod.website-files.com/688b633d00cf5931b997219b/69e897c9dfa32eb11c5bb807_Open%20Graph.jpg
json_schemas:
- name: BbtBuild-infoGetGetResponseBody
  property_count: 1
  slug: backbase-bbt-build-info-get-get-response-body
- name: BulkPaymentOrdersApprovalPutResponse
  property_count: 5
  slug: backbase-bulk-payment-orders-approval-put-response
- name: CurrenciesGet
  property_count: 0
  slug: backbase-currencies-get
- name: DateQueryParamGetResponseBody
  property_count: 14
  slug: backbase-date-query-param-get-response-body
- name: PaymentCard
  property_count: 10
  slug: backbase-payment-card
- name: PaymentCardsPostResponseBody
  property_count: 1
  slug: backbase-payment-cards-post-response-body
- name: PaymentOrderGet
  property_count: 32
  slug: backbase-payment-order-get-response
- name: PaymentOrdersPostResponse
  property_count: 13
  slug: backbase-payment-orders-post-response
- name: InitiatePaymentOrder
  property_count: 10
  slug: backbase-payment-orders-post
- name: PaymentOrdersValidatePostResponse
  property_count: 17
  slug: backbase-payment-orders-validate-post-response
- name: InitiatePaymentOrder
  property_count: 10
  slug: backbase-payment-orders-validate-post
- name: RateGet
  property_count: 1
  slug: backbase-rate-get
- name: TestHeadersResponseBody
  property_count: 1
  slug: backbase-test-headers-response-body
- name: TestValuesGetResponseBody
  property_count: 2
  slug: backbase-test-values-get-response-body
jsonld:
- class_count: 71
  name: Backbase Context
  property_count: 138
  slug: backbase-context
layout: provider
modified: '2026-09-27'
name: BackBase
nav: Providers
network: true
overview: 'BackBase publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Approve API, Bbt API, Patch API, and 5 more. Tagged areas include Banking, Fintech, Digital Banking, API Platform, and AI-native.


  The BackBase catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  BackBase''s developer surface includes documentation, engineering blog, getting-started guide, and 24 more developer resources.'
random_paper: 12
rules:
- authorship: provider
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: BackBase — backbase openapi tools rules
  rule_count: 7
  severity_counts:
    error: 10
    hint: 0
    info: 0
    warn: 0
  slug: backbase-backbase-openapi-tools-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: BackBase API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: backbase-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 20.4
      score: 18.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.89
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 36.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/backbase/backbase-2026-10-11T101427.png
security:
- kind: domain-security
  name: BackBase Domain Security
  slug: backbase-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: BackBase Vulnerability Disclosure
  slug: backbase-vulnerability-disclosure
  summary_line: security.txt
skill_count: 1
skills:
- name: payment-orders
  slug: backbase-payment-orders
  url: https://artifacts.apis.io/backbase/skills/backbase-payment-orders.md
slug: backbase
tags:
- Banking
- Fintech
- Digital Banking
- API Platform
- AI-native
website: https://www.backbase.com
---
