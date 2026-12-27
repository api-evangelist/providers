---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Vital4's AML screening API for partners and customers. Per Vital4's partner integration page, the client system calls the Vital4 API and receives full sanctions, watchlist, PEP and adverse media resul
  name: Vital4 Screening API
  slug: vital4-screening-api
- baseURL: https://domain.freshdesk.com
  baseurl_source: declared
  description: Vital4 API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Vital4 API
  slug: vital4-api
artifact_total: 13
common:
- group: build
  href: https://artifacts.apis.io/vital4/integrations/vital4-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vital4-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/vital4/rules/vital4-rules.yml
  title: ''
  type: Spectral
  url: rules/vital4-rules.yml
- group: design
  href: https://artifacts.apis.io/vital4/json-ld/vital4-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vital4-context.jsonld
- group: design
  href: https://artifacts.apis.io/vital4/vocabulary/vital4-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vital4-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vital4/data-model/vital4-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vital4-data-model.yml
- group: design
  href: https://artifacts.apis.io/vital4/conformance/vital4-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vital4-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vital4/llms/vital4-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vital4-llms.txt
- group: other
  href: https://artifacts.apis.io/vital4/hosts/vital4-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vital4-hosts.yml
- group: other
  href: https://artifacts.apis.io/vital4/vendors/vital4-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vital4-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://vital4.net/resources/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.freshdesk.com/v2/docs/quick-start/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.freshdesk.com/
- group: auth
  href: https://artifacts.apis.io/vital4/security/vital4-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vital4-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vital4.net/
- group: build
  title: ''
  type: Integrations
  url: https://vital4.net/solutions/partner-integration/how-partners-integrate/
- group: operate
  title: ''
  type: Support
  url: https://vital4.freshdesk.com
- group: operate
  title: ''
  type: ContactUs
  url: https://vital4.net/why-vital4/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://vital4.net/resources/article/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vital4.net/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vital4.net/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vital4data/
coverage:
  checked: '2026-12-24'
  detail: Vital4's partner integration page describes a direct screening API (full results or hit-count-plus-login-link hybrid) but publishes no reference, base URL or spec; access runs through "Talk to Our Partnerships Team", and guessed spec paths on vital4.net return 404.
  evidence:
  - status: 200
    url: https://vital4.net/solutions/partner-integration/how-partners-integrate/
  - status: 404
    url: https://vital4.net/openapi.json
  - status: 404
    url: https://vital4.net/swagger.json
  - status: 302
    url: https://vital4.freshdesk.com
  reason: sales-gate
  state: gated
created: '2026-12-24'
description: Vital4 (legally Vital4Data, LLC) is an AI-powered compliance data company founded in 2016 and based in Marietta, Georgia. It provides direct-source AML, KYC, sanctions and watchlist, politically exposed persons (PEP), adverse media, smart monitoring, SSN trace and criminal records data to banks, fintechs, payments, insurance, background screening and legal firms. Customers and partners consume it through direct API access, the Vital4 Search SaaS interface, or a hybrid API-to-UI model; no public API documentation is published on its site.
image: https://vital4.net/wp-content/uploads/2025/05/cropped-Fav144-300x300.png
json_schemas:
- name: DeleteApiV2ContactFieldsContactfieldidResponse
  property_count: 14
  slug: vital4-delete-api-v2-contact-fields-contactfieldid-response
- name: DeleteApiV2TicketsTicketidSummaryResponse
  property_count: 30
  slug: vital4-delete-api-v2-tickets-ticketid-summary-response
- name: GetApiV2AgentsAgentidResponse
  property_count: 14
  slug: vital4-get-api-v2-agents-agentid-response
- name: GetApiV2TicketsArchivedArchivedidResponse
  property_count: 30
  slug: vital4-get-api-v2-tickets-archived-archivedid-response
- name: PostApiV2TicketsOutboundEmailResponse
  property_count: 28
  slug: vital4-post-api-v2-tickets-outbound-email-response
- name: PostApiV2TicketsResponse
  property_count: 28
  slug: vital4-post-api-v2-tickets-response
jsonld:
- class_count: 120
  name: Vital4 Context
  property_count: 181
  slug: vital4-context
layout: provider
modified: '2026-12-24'
name: Vital4
nav: Providers
network: true
overview: 'Vital4 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AML, KYC, Sanctions Screening, and Compliance.


  The Vital4 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vital4''s developer surface includes getting-started guide, documentation, support, engineering blog, and 17 more developer resources.'
plans:
- name: Vital4 Plans Pricing
  plan_count: 0
  slug: vital4-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Vital4 Rate Limits
  slug: vital4-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Vital4 API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: vital4-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 25.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.63
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vital4 Domain Security
  slug: vital4-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vital4
tags:
- Company
- AML
- KYC
- Sanctions Screening
- Compliance
- Watchlist
- Politically Exposed Persons
- Adverse Media
- RegTech
website: https://vital4.net/
---
