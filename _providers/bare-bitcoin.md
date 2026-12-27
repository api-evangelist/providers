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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.bb.no
  baseurl_source: declared
  description: API for interacting with Bare Bitcoin. Most endpoints require authentication. Create API keys [here](https://barebitcoin.no/innlogget/profil/nokler). Read about API authentication [here](https://bareb
  name: Bare Bitcoin API Developers API
  slug: bare-bitcoin-api-developers-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/bare-bitcoin/rules/bare-bitcoin-rules.yml
  title: ''
  type: Spectral
  url: rules/bare-bitcoin-rules.yml
- group: design
  href: https://artifacts.apis.io/bare-bitcoin/json-ld/bare-bitcoin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bare-bitcoin-context.jsonld
- group: design
  href: https://artifacts.apis.io/bare-bitcoin/vocabulary/bare-bitcoin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bare-bitcoin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bare-bitcoin/data-model/bare-bitcoin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bare-bitcoin-data-model.yml
- group: design
  href: https://artifacts.apis.io/bare-bitcoin/conventions/bare-bitcoin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bare-bitcoin-conventions.yml
- group: design
  href: https://artifacts.apis.io/bare-bitcoin/conventions/bare-bitcoin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bare-bitcoin-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bare-bitcoin/authentication/bare-bitcoin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bare-bitcoin-authentication.yml
- group: design
  href: https://artifacts.apis.io/bare-bitcoin/conformance/bare-bitcoin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bare-bitcoin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bare-bitcoin/llms/bare-bitcoin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bare-bitcoin-llms.txt
- group: auth
  href: https://artifacts.apis.io/bare-bitcoin/well-known/bare-bitcoin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bare-bitcoin-security.txt
- group: auth
  href: https://artifacts.apis.io/bare-bitcoin/well-known/bare-bitcoin-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bare-bitcoin-app-security.txt
- group: agent
  href: https://artifacts.apis.io/bare-bitcoin/well-known/bare-bitcoin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bare-bitcoin-well-known.yml
- group: other
  href: https://artifacts.apis.io/bare-bitcoin/hosts/bare-bitcoin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bare-bitcoin-hosts.yml
- group: other
  href: https://artifacts.apis.io/bare-bitcoin/vendors/bare-bitcoin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bare-bitcoin-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://barebitcoin.no/vilkar
- group: auth
  title: ''
  type: Security
  url: https://barebitcoin.no/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://barebitcoin.no/personvern
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/barebitcoin
- group: start
  title: ''
  type: GettingStarted
  url: https://barebitcoin.no/developers/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.barebitcoin.no/
- group: docs
  title: ''
  type: APIReference
  url: https://barebitcoin.no/developers
- group: auth
  href: https://artifacts.apis.io/bare-bitcoin/security/bare-bitcoin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bare-bitcoin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bare-bitcoin/security/bare-bitcoin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bare-bitcoin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://barebitcoin.no/
created: '2026-11-16'
description: Bare Bitcoin offers a simple platform for buying, selling, and holding Bitcoin in Norway. The service aims to make cryptocurrency accessible by providing an easy-to-use interface, clear pricing, and secure storage solutions for both beginners and experienced users. It emphasizes transparency, regulatory compliance, and customer support to foster trust in digital asset transactions.
image: https://barebitcoin.no/open-graph/barebitcoin.jpg
json_schemas:
- name: DepositDestinationsResponse
  property_count: 3
  slug: bare-bitcoin-deposit-destinations-response
- name: GetBitcoinWithdrawalResponse
  property_count: 8
  slug: bare-bitcoin-get-bitcoin-withdrawal-response
- name: GetLightningInvoiceResponse
  property_count: 7
  slug: bare-bitcoin-get-lightning-invoice-response
- name: NewLightningInvoiceRequest
  property_count: 6
  slug: bare-bitcoin-new-lightning-invoice-request
- name: SendBitcoinRequest
  property_count: 7
  slug: bare-bitcoin-send-bitcoin-request
- name: VolumeResponse
  property_count: 8
  slug: bare-bitcoin-volume-response
jsonld:
- class_count: 32
  name: Bare Bitcoin Context
  property_count: 98
  slug: bare-bitcoin-context
layout: provider
modified: '2026-11-16'
name: Bare Bitcoin
nav: Providers
network: true
overview: 'Bare Bitcoin publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: API Developers API. Tagged areas include Company, Cryptocurrency, Finance, Payments, and Norway.


  The Bare Bitcoin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bare Bitcoin''s developer surface includes authentication, getting-started guide, documentation, API reference, and 20 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Bare Bitcoin API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 2
  slug: bare-bitcoin-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 30.2
    discoverability: 83.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bare Bitcoin Authentication
  slug: bare-bitcoin-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Bare Bitcoin Domain Security
  slug: bare-bitcoin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bare Bitcoin Vulnerability Disclosure
  slug: bare-bitcoin-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bare-bitcoin
tags:
- Company
- Cryptocurrency
- Finance
- Payments
- Norway
website: https://barebitcoin.no/
---
