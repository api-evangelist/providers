---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: rdapapi-io Agentic Access
  operation_count: 9
  slug: rdapapi-io-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- baseURL: https://rdapapi.io/api/v1
  baseurl_source: declared
  description: Look up an Autonomous System Number.
  name: rdapapi-io ASN API
  phrasing_intents:
  - id: lookupAsn
    intent: Look up an autonomous system number
    question: Who owns a given ASN and when was it last updated?
  phrasing_ops: 1
  slug: rdapapi-io-asn-api
- baseURL: https://rdapapi.io/api/v1
  baseurl_source: declared
  description: Look up one domain, or up to 10 in a single call with the bulk endpoint.
  name: rdapapi-io Domain API
  phrasing_intents:
  - id: lookupDomain
    intent: Look up a domain's registration data
    question: Who registered a given domain and when does it expire?
  - id: bulkDomainLookup
    intent: Look up registration data for several domains
    question: Can I look up up to ten domains in one request?
  phrasing_ops: 2
  slug: rdapapi-io-domain-api
- baseURL: https://rdapapi.io/api/v1
  baseurl_source: declared
  description: Look up a contact or organization by RDAP handle.
  name: rdapapi-io Entity API
  phrasing_intents:
  - id: lookupEntity
    intent: Look up an organization or contact by handle
    question: How do I find the organization behind an IP or domain handle?
  phrasing_ops: 1
  slug: rdapapi-io-entity-api
- baseURL: https://rdapapi.io/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Uptime checks.
  name: rdapapi-io Health API
  phrasing_intents:
  - id: ping
    intent: Check that the RDAP API is up
    question: Is the RDAP API up right now?
  phrasing_ops: 1
  slug: rdapapi-io-health-api
- baseURL: https://rdapapi.io/api/v1
  baseurl_source: declared
  description: Look up an IP address or CIDR block.
  name: rdapapi-io IP API
  phrasing_intents:
  - id: lookupIp
    intent: Look up the network an IP belongs to
    question: Which network owns an IPv4 or IPv6 address?
  phrasing_ops: 1
  slug: rdapapi-io-ip-api
- baseURL: https://rdapapi.io/api/v1
  baseurl_source: declared
  description: Look up a nameserver host record, for the registries that publish one.
  name: rdapapi-io Nameserver API
  phrasing_intents:
  - id: lookupNameserver
    intent: Look up registration data for a nameserver
    question: Which registrar and expiration date does a nameserver hostname have?
  phrasing_ops: 1
  slug: rdapapi-io-nameserver-api
- baseURL: https://rdapapi.io/api/v1
  baseurl_source: declared
  description: Check which TLDs are supported, in bulk or one at a time.
  name: rdapapi-io TLDs API
  phrasing_intents:
  - id: listTlds
    intent: List TLDs with RDAP support
    question: Which top-level domains does RDAP API support?
  - id: getTld
    intent: Get RDAP support details for one TLD
    question: How do I check whether a TLD has RDAP support?
  phrasing_ops: 2
  slug: rdapapi-io-tlds-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/rdapapi-io/agentic-access/rdapapi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rdapapi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rdapapi-io/rate-limits/rdapapi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rdapapi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rdapapi-io/plans/rdapapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rdapapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rdapapi-io/rules/rdapapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/rdapapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/rdapapi-io/json-ld/rdapapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rdapapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/rdapapi-io/vocabulary/rdapapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rdapapi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rdapapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rdapapi-io/data-model/rdapapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rdapapi-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rdapapi-io/changelog/rdapapi-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rdapapi-io-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://rdapapi.io/toms
- group: auth
  href: https://artifacts.apis.io/rdapapi-io/authentication/rdapapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rdapapi-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/rdapapi-io/lifecycle/rdapapi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rdapapi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rdapapi-io/errors/rdapapi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rdapapi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rdapapi-io/conformance/rdapapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rdapapi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rdapapi-io/llms/rdapapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rdapapi-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/rdapapi-io/well-known/rdapapi-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rdapapi-io-security.txt
- group: agent
  href: https://artifacts.apis.io/rdapapi-io/well-known/rdapapi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rdapapi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/rdapapi-io/hosts/rdapapi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rdapapi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/rdapapi-io/vendors/rdapapi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rdapapi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/rdapapi-io/packages/rdapapi-io-packages.yml
  title: ''
  type: Packages
  url: packages/rdapapi-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rdapapi.io
- group: build
  title: ''
  type: SDKs
  url: https://rdapapi.io/sdks
- group: auth
  href: https://artifacts.apis.io/rdapapi-io/security/rdapapi-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rdapapi-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rdapapi-io/security/rdapapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rdapapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rdapapi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://rdapapi.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://rdapapi.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://rdapapi.io/docs
- group: operate
  title: ''
  type: Support
  url: https://rdapapi.io/contact
- group: company
  title: ''
  type: Blog
  url: https://rdapapi.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://rdapapi.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rdapapi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rdapapi.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://rdapapi.io/register
- group: commercial
  href: https://artifacts.apis.io/rdapapi-io/terms/rdapapi-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rdapapi-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rdapapi-io/privacy/rdapapi-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rdapapi-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rdapapi-io/eligibility/rdapapi-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rdapapi-io-eligibility.yml
created: '2026-10-31'
description: RDAP API provides developers with a modern, JSON-native WHOIS replacement, delivering normalized domain registration data across over 1,200 top-level domains. It offers a 7‑day free trial and paid plans starting at $9 per month, enabling easy integration of domain lookup capabilities into applications without parsing raw WHOIS text.
finops:
- has_sources: true
  method: derived
  name: rdapapi-io Finops
  primary_unit: subscription
  service_category: ''
  slug: rdapapi-io-finops
  template: false
image: https://rdapapi.io/og-image.jpg
json_schemas:
- name: AsnResponse
  property_count: 13
  slug: rdapapi-io-asn-response
- name: DomainResponse
  property_count: 11
  slug: rdapapi-io-domain-response
- name: EntityResponse
  property_count: 19
  slug: rdapapi-io-entity-response
- name: IpResponse
  property_count: 17
  slug: rdapapi-io-ip-response
- name: NameserverResponse
  property_count: 9
  slug: rdapapi-io-nameserver-response
- name: TldEntry
  property_count: 7
  slug: rdapapi-io-tld-entry
jsonld:
- class_count: 21
  name: Rdapapi Io Context
  property_count: 75
  slug: rdapapi-io-context
layout: provider
modified: '2026-10-31'
name: rdapapi-io
nav: Providers
network: true
overview: 'rdapapi-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including ASN API, Domain API, Entity API, and 4 more. Tagged areas include Company, RDAP, Domain, and WHOIS.


  The rdapapi-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  rdapapi-io''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 30 more developer resources.'
plans:
- name: rdapapi-io Plans Pricing
  plan_count: 3
  slug: rdapapi-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: rdapapi-io Rate Limits
  slug: rdapapi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: rdapapi-io API Rules
  rule_count: 18
  severity_counts:
    error: 15
    hint: 0
    info: 2
    warn: 1
  slug: rdapapi-io-rules
score:
  band: exemplar
  composite: 69.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.06
  coverage:
    artifact_dirs: 42
    catalog_earned: 81.2
    catalog_earned_first_party: 24.0
    catalog_gap: 33.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 35.6
    contract_quality: 73.9
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rdapapi-io/rdapapi-io-2026-11-03T142003.png
security:
- kind: authentication
  name: rdapapi-io Authentication
  slug: rdapapi-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: rdapapi-io Domain Security
  slug: rdapapi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: rdapapi-io Vulnerability Disclosure
  slug: rdapapi-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: rdapapi-io-main
  slug: rdapapi-io-main
  url: https://artifacts.apis.io/rdapapi-io/skills/rdapapi-io-main.md
slug: rdapapi-io
tags:
- Company
- RDAP
- Domain
- WHOIS
website: https://rdapapi.io/
---
