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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.morphik.ai
  baseurl_source: declared
  description: Morphik API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Morphik API
  slug: morphik-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/morphik/plans/morphik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/morphik-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/morphik/rules/morphik-rules.yml
  title: ''
  type: Spectral
  url: rules/morphik-rules.yml
- group: design
  href: https://artifacts.apis.io/morphik/json-ld/morphik-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/morphik-context.jsonld
- group: design
  href: https://artifacts.apis.io/morphik/vocabulary/morphik-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/morphik-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/morphik/data-model/morphik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/morphik-data-model.yml
- group: auth
  href: https://artifacts.apis.io/morphik/authentication/morphik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/morphik-authentication.yml
- group: design
  href: https://artifacts.apis.io/morphik/conformance/morphik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/morphik-conformance.yml
- group: agent
  href: https://artifacts.apis.io/morphik/llms/morphik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/morphik-llms.txt
- group: other
  href: https://artifacts.apis.io/morphik/a2a/morphik-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/morphik-a2a.yml
- group: other
  href: https://artifacts.apis.io/morphik/hosts/morphik-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/morphik-hosts.yml
- group: other
  href: https://artifacts.apis.io/morphik/vendors/morphik-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/morphik-vendors.yml
- group: build
  href: https://artifacts.apis.io/morphik/packages/morphik-packages.yml
  title: ''
  type: SDKs
  url: packages/morphik-packages.yml
- group: build
  href: https://artifacts.apis.io/morphik/packages/morphik-packages.yml
  title: ''
  type: Packages
  url: packages/morphik-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.morphik.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/morphik-org
- group: start
  title: ''
  type: GettingStarted
  url: https://morphik.ai/blog/getting-started-with-morphik
- group: auth
  href: https://artifacts.apis.io/morphik/security/morphik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morphik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://morphik.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.morphik.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.morphik.ai
- group: operate
  title: ''
  type: Support
  url: https://trust.morphik.ai
- group: company
  title: ''
  type: Blog
  url: https://www.morphik.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://dev.morphik.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev.morphik.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dev.morphik.ai/privacy
created: '2026-12-22'
description: Morphik provides an AI‑driven back‑office platform that automates accounts payable, billing, collections, payroll and month‑end close for operators of multiple facilities. The system integrates with existing ERP, accounting and payroll solutions, handling invoice entry, coding, vendor onboarding, bank reconciliation and cash management while leaving final approvals to users. It is SOC 2 Type II certified and HIPAA compliant.
image: https://www.morphik.ai/opengraph-image.png?opengraph-image.2l2ocfk1l9z9y.png
json_schemas:
- name: DeleteAppsResponse
  property_count: 1
  slug: morphik-delete-apps-response
- name: PostBatchChunksResponse
  property_count: 9
  slug: morphik-post-batch-chunks-response
- name: PostCloudGenerateUriResponse
  property_count: 1
  slug: morphik-post-cloud-generate-uri-response
- name: PostQueryResponse
  property_count: 5
  slug: morphik-post-query-response
- name: PostRetrieveChunksResponse
  property_count: 9
  slug: morphik-post-retrieve-chunks-response
- name: PostRetrieveDocsResponse
  property_count: 5
  slug: morphik-post-retrieve-docs-response
jsonld:
- class_count: 8
  name: Morphik Context
  property_count: 18
  slug: morphik-context
layout: provider
modified: '2026-12-22'
name: Morphik
nav: Providers
network: true
overview: 'Morphik is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounts Payable, Billing, Collection, Payroll, and Artificial Intelligence.


  The Morphik catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Morphik''s developer surface includes authentication, getting-started guide, documentation, support, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Morphik Plans Pricing
  plan_count: 4
  slug: morphik-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Morphik API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: morphik-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 18.8
      score: 22.8
      weight: 0.15
    base: 40.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.05
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 4.8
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
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Morphik Authentication
  slug: morphik-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Morphik Domain Security
  slug: morphik-domain-security
  summary_line: TLSv1.3 · DMARC
slug: morphik
tags:
- Accounts Payable
- Billing
- Collection
- Payroll
- Artificial Intelligence
- Back Office
- Compliance
website: https://morphik.ai
---
