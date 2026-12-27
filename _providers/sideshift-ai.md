---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    pagination_ratio: false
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: SideShift API Agentic Access
  operation_count: 19
  slug: sideshift-ai-agentic-access
  summary_line: 19 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://sideshift.ai/api/v2/
  baseurl_source: declared
  description: The Account API from SideShift API, for account.
  name: SideShift API Account API
  slug: sideshift-ai-account-api
- baseURL: https://sideshift.ai/api/v2/
  baseurl_source: declared
  description: The Coins API from SideShift API, for coins.
  name: SideShift API Coins API
  slug: sideshift-ai-coins-api
- baseURL: https://sideshift.ai/api/v2/
  baseurl_source: declared
  description: The Create Account API from SideShift API, for create account.
  name: SideShift API Create Account API
  slug: sideshift-ai-create-account-api
- baseURL: https://sideshift.ai/api/v2/
  baseurl_source: declared
  description: The Orders API from SideShift API, for orders.
  name: SideShift API Orders API
  slug: sideshift-ai-orders-api
- baseURL: https://sideshift.ai/api/v2/
  baseurl_source: declared
  description: The Pair API from SideShift API, for pair.
  name: SideShift API Pair API
  slug: sideshift-ai-pair-api
- baseURL: https://sideshift.ai/api/v2/
  baseurl_source: declared
  description: The Pairs API from SideShift API, for pairs.
  name: SideShift API Pairs API
  slug: sideshift-ai-pairs-api
- baseURL: https://sideshift.ai/api/v2/
  baseurl_source: declared
  description: The Permissions API from SideShift API, for permissions.
  name: SideShift API Permissions API
  slug: sideshift-ai-permissions-api
- baseURL: https://sideshift.ai/api/v2/
  baseurl_source: declared
  description: The Quotes API from SideShift API, for quotes.
  name: SideShift API Quotes API
  slug: sideshift-ai-quotes-api
- baseURL: https://sideshift.ai/api/v2/
  baseurl_source: declared
  description: The Recent Shifts API from SideShift API, for recent shifts.
  name: SideShift API Recent Shifts API
  slug: sideshift-ai-recent-shifts-api
- baseURL: https://sideshift.ai/api/v2/
  baseurl_source: declared
  description: The Shifts API from SideShift API, for shifts.
  name: SideShift API Shifts API
  slug: sideshift-ai-shifts-api
- baseURL: https://sideshift.ai/api/v2/
  baseurl_source: declared
  description: The Xai API from SideShift API, for xai.
  name: SideShift API Xai API
  slug: sideshift-ai-xai-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/sideshift-ai/capabilities/sideshift-ai-capability-edges.yml
  title: SideShift API Business Capability Map
  type: CapabilityMap
  url: capabilities/sideshift-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sideshift-ai/agentic-access/sideshift-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sideshift-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sideshift-ai/rate-limits/sideshift-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sideshift-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sideshift-ai/rules/sideshift-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sideshift-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sideshift-ai/json-ld/sideshift-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sideshift-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sideshift-ai/vocabulary/sideshift-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sideshift-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sideshift-ai/data-model/sideshift-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sideshift-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sideshift-ai/changelog/sideshift-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sideshift-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sideshift-ai/authentication/sideshift-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sideshift-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/sideshift-ai/errors/sideshift-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sideshift-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sideshift-ai/conformance/sideshift-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sideshift-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sideshift-ai/llms/sideshift-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sideshift-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/sideshift-ai/well-known/sideshift-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sideshift-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/sideshift-ai/well-known/sideshift-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sideshift-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sideshift-ai/hosts/sideshift-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sideshift-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sideshift-ai/vendors/sideshift-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sideshift-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/sideshift-ai/packages/sideshift-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/sideshift-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/sideshift-ai/packages/sideshift-ai-packages.yml
  title: ''
  type: Packages
  url: packages/sideshift-ai-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.sideshift.ai/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sideshift.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sideshift.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://sideshift.ai/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sideshift.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sideshift.ai/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sideshift
- group: auth
  href: https://artifacts.apis.io/sideshift-ai/security/sideshift-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sideshift-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sideshift.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sideshift.ai
created: '2026-12-08'
description: SideShift.ai provides a non-custodial crypto swap and payments platform that enables direct-to-wallet swaps of over 300 cryptocurrencies across 45+ networks. Users can integrate the API to programmatically request swaps, retrieve rates, and handle affiliate tracking via signed requests. The service, launched in 2019, emphasizes security, fast transaction settlement, and supports affiliate IDs for partner integrations.
image: https://sideshift.ai/meta/ogimage.jpg
json_schemas:
- name: AccountAuthKey
  property_count: 5
  slug: sideshift-ai-account-auth-key
- name: CreateAccountResponse
  property_count: 3
  slug: sideshift-ai-create-account-response
- name: createfixedshiftrequest
  property_count: 4
  slug: sideshift-ai-createfixedshiftrequest
- name: createvariableshiftrequest
  property_count: 7
  slug: sideshift-ai-createvariableshiftrequest
- name: requestquoterequest
  property_count: 7
  slug: sideshift-ai-requestquoterequest
- name: XAIstats
  property_count: 10
  slug: sideshift-ai-xaistats
jsonld:
- class_count: 25
  name: Sideshift Ai Context
  property_count: 58
  slug: sideshift-ai-context
layout: provider
modified: '2026-12-08'
name: SideShift API
nav: Providers
network: true
overview: 'SideShift API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Coins API, Create Account API, and 8 more. Tagged areas include Company, Cryptocurrency, Payments, and Non-custodial.


  The SideShift API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SideShift API''s developer surface includes changelog, authentication, support, API reference, documentation, and 23 more developer resources.'
random_paper: 10
rate_limits:
- limit_count: 3
  name: SideShift API Rate Limits
  slug: sideshift-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: SideShift API API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 4
  slug: sideshift-ai-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 19.5
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.77
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 60.9
    developer_ergonomics: 39.5
    discoverability: 76.8
    operational_transparency: 71.4
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SideShift API Authentication
  slug: sideshift-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SideShift API Domain Security
  slug: sideshift-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sideshift-ai
tags:
- Company
- Cryptocurrency
- Payments
- Non-custodial
website: https://sideshift.ai
---
