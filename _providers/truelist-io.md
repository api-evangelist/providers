---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Truelist Agentic Access
  operation_count: 7
  slug: truelist-io-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.truelist.io
  baseurl_source: declared
  description: A Batch is a collection of email addresses that are uploaded to be validated. Batches are processed in the background and can be checked on later.
  name: Truelist Batch email validation API
  slug: truelist-io-batch-email-validation-api
- baseURL: https://api.truelist.io
  baseurl_source: declared
  description: Everything about the user that is using the api
  name: Truelist Me API
  slug: truelist-io-me-api
- baseURL: https://api.truelist.io
  baseurl_source: declared
  description: Endpoints used to retrieve the results of a batch validation.
  name: Truelist Retrieving results API
  slug: truelist-io-retrieving-results-api
- baseURL: https://api.truelist.io
  baseurl_source: declared
  description: Endpoints used to validate a single email address. Validation occurs within the request cycle.
  name: Truelist Single email validation API
  slug: truelist-io-single-email-validation-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/truelist-io/agentic-access/truelist-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truelist-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/truelist-io/plans/truelist-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truelist-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/truelist-io/rules/truelist-io-rules.yml
  title: ''
  type: Spectral
  url: rules/truelist-io-rules.yml
- group: design
  href: https://artifacts.apis.io/truelist-io/json-ld/truelist-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/truelist-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/truelist-io/vocabulary/truelist-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/truelist-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/truelist-io/data-model/truelist-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truelist-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/truelist-io/changelog/truelist-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/truelist-io-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://truelist.io/security
- group: design
  href: https://artifacts.apis.io/truelist-io/errors/truelist-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/truelist-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/truelist-io/conformance/truelist-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truelist-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/truelist-io/llms/truelist-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truelist-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/truelist-io/well-known/truelist-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truelist-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/truelist-io/hosts/truelist-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truelist-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/truelist-io/vendors/truelist-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truelist-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/truelist-io/packages/truelist-io-packages.yml
  title: ''
  type: SDKs
  url: packages/truelist-io-packages.yml
- group: build
  href: https://artifacts.apis.io/truelist-io/packages/truelist-io-packages.yml
  title: ''
  type: Packages
  url: packages/truelist-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truelist.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.truelist.io/
- group: auth
  title: ''
  type: Security
  url: https://truelist.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truelist.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Truelist-Labs
- group: operate
  title: ''
  type: ChangeLog
  url: https://truelist.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://truelist.io/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.truelist.io</code
- group: auth
  href: https://artifacts.apis.io/truelist-io/authentication/truelist-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truelist-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/truelist-io/security/truelist-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/truelist-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/truelist-io/security/truelist-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/truelist-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/truelist-io/security/truelist-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truelist-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truelist.io/
- group: docs
  title: ''
  type: Documentation
  url: https://truelist.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://truelist.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://truelist.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://truelist.io/pricing
- group: operate
  title: ''
  type: Contact
  url: https://truelist.io/contact
created: '2026-11-27'
description: Truelist provides a robust email validation platform offering pay‑as‑you‑go credits that never expire and unlimited high‑volume plans. It helps businesses clean email lists, improve deliverability, and trust accuracy through a powerful verification API.
image: https://truelist.io/api/og?title=Truelist&subtitle=Email%20verification%20that%20actually%20works
json_schemas:
- name: batch
  property_count: 19
  slug: truelist-io-batch
- name: email_addresses
  property_count: 1
  slug: truelist-io-email-addresses
- name: me
  property_count: 8
  slug: truelist-io-me
- name: verify_inline
  property_count: 1
  slug: truelist-io-verify-inline
jsonld:
- class_count: 6
  name: Truelist Io Context
  property_count: 30
  slug: truelist-io-context
layout: provider
modified: '2026-11-27'
name: Truelist
nav: Providers
network: true
overview: 'Truelist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Batch email validation API, Me API, Retrieving results API, and 1 more. Tagged areas include Email Verification, Software-as-a-Service, Data Quality, and Marketing.


  The Truelist catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Truelist''s developer surface includes changelog, engineering blog, authentication, documentation, API reference, getting-started guide, pricing, and 27 more developer resources.'
plans:
- name: Truelist Plans Pricing
  plan_count: 9
  slug: truelist-io-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Truelist API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: truelist-io-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.8
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.2
    catalog_earned_first_party: 12.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 66.1
    developer_ergonomics: 53.5
    discoverability: 64.3
    operational_transparency: 42.9
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Truelist Authentication
  slug: truelist-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Truelist Domain Security
  slug: truelist-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Truelist Vulnerability Disclosure
  slug: truelist-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Truelist Trust Center
  slug: truelist-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: truelist-io
tags:
- Email Verification
- Software-as-a-Service
- Data Quality
- Marketing
website: https://truelist.io/
---
