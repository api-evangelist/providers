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
    agent_skills: documented
    agentic_access: false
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
    idempotency: derived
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
  score: 17.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Tiquo Hospitality API as documented publicly: 40 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Tiquo Hospitality API
  slug: tiquo-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/tiquo/plans/tiquo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiquo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tiquo/rules/tiquo-rules.yml
  title: ''
  type: Spectral
  url: rules/tiquo-rules.yml
- group: design
  href: https://artifacts.apis.io/tiquo/json-ld/tiquo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tiquo-context.jsonld
- group: design
  href: https://artifacts.apis.io/tiquo/vocabulary/tiquo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tiquo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tiquo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tiquo/data-model/tiquo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tiquo-data-model.yml
- group: design
  href: https://artifacts.apis.io/tiquo/conventions/tiquo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tiquo-conventions.yml
- group: design
  href: https://artifacts.apis.io/tiquo/conventions/tiquo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tiquo-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.tiquo.co/en/security
- group: auth
  href: https://artifacts.apis.io/tiquo/authentication/tiquo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiquo-authentication.yml
- group: design
  href: https://artifacts.apis.io/tiquo/conformance/tiquo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiquo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tiquo/llms/tiquo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiquo-llms.txt
- group: other
  href: https://artifacts.apis.io/tiquo/hosts/tiquo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tiquo-hosts.yml
- group: other
  href: https://artifacts.apis.io/tiquo/vendors/tiquo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tiquo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiquo.co/en/legals/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tiquo.co/
- group: auth
  title: ''
  type: Security
  url: https://www.tiquo.co/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tiquo.co/en/legals/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tiquo.co/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.tiquo.co/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tiquo.co/en/docs/help/getting-started
- group: auth
  href: https://artifacts.apis.io/tiquo/security/tiquo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tiquo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tiquo/security/tiquo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tiquo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tiquo/security/tiquo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiquo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tiquo.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tiquo.co/en/docs/api-reference/introduction
coverage:
  checked: '2026-11-11'
  detail: The provider's documentation at https://docs.tiquo.co/openapi.json returns HTML instead of a machine‑readable OpenAPI document.
  evidence:
  - status: 200
    url: https://docs.tiquo.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Tiquo provides an operating platform that combines point‑of‑sale, bookings, payments, memberships, marketing, forms, and analytics into a single system. It is aimed at hospitality operators—including hotels, restaurants, spas, gyms, and event venues—of any size, from small businesses to enterprise chains, to manage multi‑location operations and customer data.
image: https://www.tiquo.co/images/brand/social-image.jpg
json_schemas:
- name: GetApiV1CustomersCust000001Response
  property_count: 3
  slug: tiquo-get-api-v1-customers-cust000001-response
- name: PatchCompaniesCompanyidRequest
  property_count: 18
  slug: tiquo-patch-companies-companyid-request
- name: PatchCustomersCustomeridRequest
  property_count: 15
  slug: tiquo-patch-customers-customerid-request
- name: PostCompaniesRequest
  property_count: 18
  slug: tiquo-post-companies-request
- name: PostCustomersRequest
  property_count: 13
  slug: tiquo-post-customers-request
- name: PostOrdersRequest
  property_count: 12
  slug: tiquo-post-orders-request
jsonld:
- class_count: 40
  name: Tiquo Context
  property_count: 52
  slug: tiquo-context
layout: provider
modified: '2026-11-11'
name: Tiquo Hospitality
nav: Providers
network: true
overview: 'Tiquo Hospitality is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Point-of-Sale, Booking, Payments, Membership, and Marketing.


  The Tiquo Hospitality catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tiquo Hospitality''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Tiquo Hospitality Plans Pricing
  plan_count: 4
  slug: tiquo-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Tiquo Hospitality API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 4
  slug: tiquo-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 19.5
      score: 32.5
      weight: 0.15
    base: 40.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.34
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tiquo Hospitality Authentication
  slug: tiquo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tiquo Hospitality Domain Security
  slug: tiquo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tiquo Hospitality Vulnerability Disclosure
  slug: tiquo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Tiquo Hospitality Trust Center
  slug: tiquo-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: tiquo
tags:
- Point-of-Sale
- Booking
- Payments
- Membership
- Marketing
- Hospitality Software
- Multi‑location Management
- Analytics
website: https://www.tiquo.co
---
