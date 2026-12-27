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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.finosu.com
  baseurl_source: declared
  description: Finosu API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Finosu API
  slug: finosu-api
artifact_total: 12
asyncapis:
- description: ''
  name: Finosu Webhooks
  slug: finosu-webhooks
common:
- group: design
  href: https://artifacts.apis.io/finosu/rules/finosu-rules.yml
  title: ''
  type: Spectral
  url: rules/finosu-rules.yml
- group: design
  href: https://artifacts.apis.io/finosu/json-ld/finosu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finosu-context.jsonld
- group: design
  href: https://artifacts.apis.io/finosu/vocabulary/finosu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finosu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/finosu/asyncapi/finosu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/finosu-webhooks.yml
- group: design
  href: https://artifacts.apis.io/finosu/data-model/finosu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finosu-data-model.yml
- group: auth
  href: https://artifacts.apis.io/finosu/authentication/finosu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finosu-authentication.yml
- group: design
  href: https://artifacts.apis.io/finosu/conformance/finosu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finosu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finosu/llms/finosu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finosu-llms.txt
- group: other
  href: https://artifacts.apis.io/finosu/a2a/finosu-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/finosu-a2a.yml
- group: agent
  href: https://artifacts.apis.io/finosu/well-known/finosu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finosu-well-known.yml
- group: other
  href: https://artifacts.apis.io/finosu/hosts/finosu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finosu-hosts.yml
- group: other
  href: https://artifacts.apis.io/finosu/vendors/finosu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finosu-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finosu.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.finosu.com/
- group: start
  title: ''
  type: SignUp
  url: https://auth.finosu.com/sign-up?state=Fe26.2%2A1%2A87eda4f8d1b9324da6d3e4b4ec20a391c106849990e5eaec6b7407f870118283%2AzSPjLJax59eiH-l0hlMwDw%2AtdZ-Ez4szL1TE4yXztp0gxDqnFqlYFWdfdvbrUOGIXRGO5n0BneMr67XQ1MP-j2zYudlQtOkdubS19vv7pof19j9kgxKYJFUVcqYK4hSxynenbFEbLrdf3JvcK5OMAh3CEQLVr0Gn66Pe8F4-gkenp9UqlKiyqlWZNVjH__Yr-d6eH8BFwoncWwMJZHPwkag8hpcUNsQXUZSb8iSSK7lXA%2A1797411200970%2Adf628acca64a1140e8429bc629d9805cc7217ea2ee445974a910b6f36d2b4896%2AC7eTetohAmDaYvayclokANCK8h1yAzaeIFMnKaTnCRo~2&redirect_uri=https%3A%2F%2Fapp.finosu.com%2Fcallback&authorization_session_id=01M9Z0AE5ANZWT323PREYWFG4Q
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finosu.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.finosu.com/concepts
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finosu.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.finosu.com`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.finosu.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/finosu/security/finosu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finosu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finosu.com
created: '2026-12-16'
description: Finosu provides an autonomous servicing platform for consumer lenders, leveraging AI to manage borrower engagement across voice, text, email, chat, and direct mail. The solution integrates payments, compliance controls for FDCPA, TCPA, Regulation F, and first‑party collections, helping lenders recover charged‑off accounts while maintaining regulatory adherence.
image: https://www.finosu.com/opengraph-image.jpg?opengraph-image.13iwyzpn1-hpa.jpg?dpl=dpl_8SvXq3UroUUA3ikfS5CzFD3hCoY8
json_schemas:
- name: GetCallsCustomerCustomeridResponse
  property_count: 4
  slug: finosu-get-calls-customer-customerid-response
- name: GetEmailsCustomeridResponse
  property_count: 4
  slug: finosu-get-emails-customerid-response
- name: GetLoansBatchJobidResponse
  property_count: 11
  slug: finosu-get-loans-batch-jobid-response
- name: PostLoansBatchResponse
  property_count: 3
  slug: finosu-post-loans-batch-response
- name: PostLoansRequest
  property_count: 35
  slug: finosu-post-loans-request
- name: PostLoansResponse
  property_count: 6
  slug: finosu-post-loans-response
jsonld:
- class_count: 9
  name: Finosu Context
  property_count: 50
  slug: finosu-context
layout: provider
modified: '2026-12-16'
name: Finosu
nav: Providers
network: true
overview: 'Finosu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Servicing, Collection, Payments, Compliance, and Artificial Intelligence.


  The Finosu catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Finosu''s developer surface includes authentication, support, signup flow, getting-started guide, documentation, API reference, and 16 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Finosu API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: finosu-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 19.5
      score: 18.7
      weight: 0.15
    base: 35.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.55
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 35.6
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Finosu Authentication
  slug: finosu-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Finosu Domain Security
  slug: finosu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finosu
tags:
- Servicing
- Collection
- Payments
- Compliance
- Artificial Intelligence
- Loan Management
website: https://www.finosu.com
---
