---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 21.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Leegality Agentic Access
  operation_count: 7
  slug: leegality-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.leegality.com
  baseurl_source: declared
  description: GET API with CDN URLs to download files
  name: Leegality API 2.2 API
  slug: leegality-api-2-2-api
- baseURL: https://api.leegality.com
  baseurl_source: declared
  description: The complete eSigning workflow API
  name: Leegality Document Execution Platform API
  slug: leegality-document-execution-platform-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/leegality/agentic-access/leegality-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leegality-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/leegality/plans/leegality-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leegality-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leegality/rules/leegality-rules.yml
  title: ''
  type: Spectral
  url: rules/leegality-rules.yml
- group: design
  href: https://artifacts.apis.io/leegality/json-ld/leegality-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leegality-context.jsonld
- group: design
  href: https://artifacts.apis.io/leegality/vocabulary/leegality-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leegality-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leegality/data-model/leegality-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leegality-data-model.yml
- group: auth
  href: https://artifacts.apis.io/leegality/security/leegality-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/leegality-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/leegality/conformance/leegality-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leegality-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leegality/llms/leegality-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leegality-llms.txt
- group: other
  href: https://artifacts.apis.io/leegality/hosts/leegality-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leegality-hosts.yml
- group: other
  href: https://artifacts.apis.io/leegality/vendors/leegality-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leegality-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.leegality.com
- group: operate
  title: ''
  type: Support
  url: https://support.leegality.com/portal/en/newticket
- group: operate
  title: ''
  type: StatusPage
  url: https://status.leegality.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leegality.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leegality.com/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.leegality.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.leegality.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.leegality.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.leegality.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.leegality.com/
- group: auth
  href: https://artifacts.apis.io/leegality/authentication/leegality-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leegality-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leegality/security/leegality-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leegality-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leegality/security/leegality-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leegality-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leegality.com
created: '2026-12-05'
description: Leegality provides eSign, eStamp, and comprehensive document infrastructure solutions tailored for Indian businesses. Their platform enables paperless workflows, digital stamping, Aadhaar eSign, and compliance tools across sectors such as banking, microfinance, and insurance. With features like BharatSign, BharatStamp, and document fraud prevention, Leegality helps enterprises automate legal documentation, improve operational efficiency, and meet regulatory requirements.
image: https://cdn.prod.website-files.com/5fef5231c8595fadb2b2a3cf/65c5ed0105acc2cd0c769812_Home-preview.webp
json_schemas:
- name: DetailsApiResponse
  property_count: 3
  slug: leegality-details-api-response
- name: DetailsApi2_2Response
  property_count: 3
  slug: leegality-details-api2-2-response
- name: ReactivateApiResponse
  property_count: 3
  slug: leegality-reactivate-api-response
- name: ReactivateRequest
  property_count: 3
  slug: leegality-reactivate-request
- name: SignRequestEdit
  property_count: 6
  slug: leegality-sign-request-edit
- name: SignRequest
  property_count: 24
  slug: leegality-sign-request
jsonld:
- class_count: 43
  name: Leegality Context
  property_count: 242
  slug: leegality-context
layout: provider
modified: '2026-12-05'
name: Leegality
nav: Providers
network: true
overview: 'Leegality publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: API 2.2 API and Document Execution Platform API. Tagged areas include Company, E-Signature, eStamp, Document Automation, and Indian Business.


  The Leegality catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Leegality''s developer surface includes support, pricing, changelog, engineering blog, documentation, API reference, authentication, and 18 more developer resources.'
plans:
- name: Leegality Plans Pricing
  plan_count: 2
  slug: leegality-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Leegality API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: leegality-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.51
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leegality/leegality-2026-12-08T224249.png
security:
- kind: authentication
  name: Leegality Authentication
  slug: leegality-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Leegality Domain Security
  slug: leegality-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Leegality Vulnerability Disclosure
  slug: leegality-vulnerability-disclosure
  summary_line: no policy recorded
slug: leegality
tags:
- Company
- E-Signature
- eStamp
- Document Automation
- Indian Business
- Fintech
website: https://www.leegality.com
---
