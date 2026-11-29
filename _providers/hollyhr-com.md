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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 35
  human_in_the_loop: 1
  name: HollyHR Agentic Access
  operation_count: 84
  slug: hollyhr-com-agentic-access
  summary_line: 84 operations · 35 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: The Org Units API from HollyHR — 1 operation(s) for org units.
  name: HollyHR Org Units API
  slug: hollyhr-com-org-units-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: The People API from HollyHR — 7 operation(s) for people.
  name: HollyHR People API
  slug: hollyhr-com-people-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: The Time Off API from HollyHR — 1 operation(s) for time off.
  name: HollyHR Time Off API
  slug: hollyhr-com-time-off-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: The Webhooks API from HollyHR — 8 operation(s) for webhooks.
  name: HollyHR Webhooks API
  slug: hollyhr-com-webhooks-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: The Working Patterns API from HollyHR — 1 operation(s) for working patterns.
  name: HollyHR Working Patterns API
  slug: hollyhr-com-working-patterns-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: Custom field definitions and person custom-field values for provider and partner mappings.
  name: HollyHR Custom Fields API
  slug: hollyhr-com-custom-fields-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: Read-only document metadata; file bytes are not exposed.
  name: HollyHR Documents API
  slug: hollyhr-com-documents-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: 'The employer register: your own companies and any employer-of-record contracting entities. Dated employer, employment country and payroll handling live on employment and employment history.'
  name: HollyHR Employers API
  slug: hollyhr-com-employers-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: Safe export packages for operational handoff. Native payroll/accounting connectors and raw payroll-sensitive values are not exposed.
  name: HollyHR Exports API
  slug: hollyhr-com-exports-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: The Integrations API from HollyHR — 1 operation(s) for integrations.
  name: HollyHR Integrations API
  slug: hollyhr-com-integrations-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: API-key context.
  name: HollyHR Meta API
  slug: hollyhr-com-meta-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: Safe company profile and active location reads.
  name: HollyHR Organisation API
  slug: hollyhr-com-organisation-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: Active external/provider ID reconciliation metadata. Requires provider_mappings:read plus the relevant resource read scope.
  name: HollyHR Provider Mappings API
  slug: hollyhr-com-provider-mappings-api
- baseURL: https://app.hollyhr.com
  baseurl_source: declared
  description: Read-only low-PII lookup catalogues.
  name: HollyHR Reference Data API
  slug: hollyhr-com-reference-data-api
artifact_total: 29
asyncapis:
- description: ''
  name: Hollyhr Com Webhooks
  slug: hollyhr-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/hollyhr-com/agentic-access/hollyhr-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hollyhr-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hollyhr-com/errors/hollyhr-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hollyhr-com-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/hollyhr-com/plans/hollyhr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hollyhr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hollyhr-com/rules/hollyhr-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hollyhr-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hollyhr-com/json-ld/hollyhr-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hollyhr-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hollyhr-com/vocabulary/hollyhr-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hollyhr-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hollyhr-com/asyncapi/hollyhr-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hollyhr-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hollyhr-com/data-model/hollyhr-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hollyhr-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hollyhr-com/changelog/hollyhr-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hollyhr-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/hollyhr-com/conventions/hollyhr-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hollyhr-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/hollyhr-com/conventions/hollyhr-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hollyhr-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.hollyhr.com/security
- group: auth
  href: https://artifacts.apis.io/hollyhr-com/authentication/hollyhr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hollyhr-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hollyhr-com/conformance/hollyhr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hollyhr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hollyhr-com/llms/hollyhr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hollyhr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hollyhr-com/well-known/hollyhr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hollyhr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hollyhr-com/hosts/hollyhr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hollyhr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hollyhr-com/vendors/hollyhr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hollyhr-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hollyhr.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.hollyhr.com/help
- group: auth
  title: ''
  type: Security
  url: https://www.hollyhr.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hollyhr.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hollyhr.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hollyhr
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.hollyhr.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.hollyhr.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.hollyhr.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.hollyhr.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.hollyhr.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/hollyhr-com/security/hollyhr-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hollyhr-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hollyhr-com/security/hollyhr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hollyhr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hollyhr.com/
created: '2026-11-11'
description: HollyHR provides simple HR software for small UK teams, offering people records, holiday, sickness, document management and onboarding in one place. It is free for up to 10 active employees and targets small businesses seeking an easy-to-use HR solution.
image: https://www.hollyhr.com/opengraph-image-pwu6ef?81c03fdda780f781
json_schemas:
- name: GetWebhooksWebhookidHealthResponse
  property_count: 7
  slug: hollyhr-com-get-webhooks-webhookid-health-response
- name: PatchPeoplePersonidEmploymentRequest
  property_count: 2
  slug: hollyhr-com-patch-people-personid-employment-request
- name: PostApiMcpRequest
  property_count: 4
  slug: hollyhr-com-post-api-mcp-request
- name: PostPeoplePersonidEmploymentHistoryRequest
  property_count: 2
  slug: hollyhr-com-post-people-personid-employment-history-request
- name: PostPeopleRequest
  property_count: 4
  slug: hollyhr-com-post-people-request
- name: PostWebhooksRequest
  property_count: 3
  slug: hollyhr-com-post-webhooks-request
jsonld:
- class_count: 14
  name: Hollyhr Com Context
  property_count: 18
  slug: hollyhr-com-context
layout: provider
modified: '2026-11-11'
name: HollyHR
nav: Providers
network: true
overview: 'HollyHR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Org Units API, People API, Time Off API, and 11 more. Tagged areas include Human Resources, Software-as-a-Service, United Kingdom, Small Business, and Payroll.


  The HollyHR catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HollyHR''s developer surface includes changelog, authentication, support, pricing, getting-started guide, documentation, API reference, and 25 more developer resources.'
plans:
- name: HollyHR Plans Pricing
  plan_count: 3
  slug: hollyhr-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: HollyHR Rate Limits
  slug: hollyhr-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: HollyHR API Rules
  rule_count: 66
  severity_counts:
    error: 54
    hint: 0
    info: 5
    warn: 7
  slug: hollyhr-com-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 18.8
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 57.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.84
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 54.8
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 29.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: HollyHR Authentication
  slug: hollyhr-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: HollyHR Domain Security
  slug: hollyhr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: HollyHR Trust Center
  slug: hollyhr-com-trust-center
  summary_line: GDPR
slug: hollyhr-com
tags:
- Human Resources
- Software-as-a-Service
- United Kingdom
- Small Business
- Payroll
website: https://www.hollyhr.com/
---
