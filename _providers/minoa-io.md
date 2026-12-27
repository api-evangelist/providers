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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Minoa Agentic Access
  operation_count: 11
  slug: minoa-io-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.minoa.io
  baseurl_source: declared
  description: Company profile and contact details.
  name: Minoa Company API
  slug: minoa-io-company-api
- baseURL: https://www.minoa.io
  baseurl_source: declared
  description: Articles and glossary terms.
  name: Minoa Content API
  slug: minoa-io-content-api
- baseURL: https://www.minoa.io
  baseurl_source: declared
  description: Endpoint index and machine-readable descriptions.
  name: Minoa Discovery API
  slug: minoa-io-discovery-api
- baseURL: https://www.minoa.io
  baseurl_source: declared
  description: Public form submissions on www.minoa.io.
  name: Minoa Forms API
  slug: minoa-io-forms-api
- baseURL: https://www.minoa.io
  baseurl_source: declared
  description: Published plans and billing model.
  name: Minoa Pricing API
  slug: minoa-io-pricing-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/minoa-io/capabilities/minoa-io-capability-edges.yml
  title: Minoa Business Capability Map
  type: CapabilityMap
  url: capabilities/minoa-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/minoa-io/agentic-access/minoa-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/minoa-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/minoa-io/plans/minoa-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minoa-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/minoa-io/rules/minoa-io-rules.yml
  title: ''
  type: Spectral
  url: rules/minoa-io-rules.yml
- group: design
  href: https://artifacts.apis.io/minoa-io/json-ld/minoa-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/minoa-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/minoa-io/vocabulary/minoa-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/minoa-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/minoa-io/data-model/minoa-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/minoa-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.minoa.io/enterprise#security
- group: auth
  href: https://artifacts.apis.io/minoa-io/authentication/minoa-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/minoa-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/minoa-io/errors/minoa-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/minoa-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/minoa-io/conformance/minoa-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minoa-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/minoa-io/llms/minoa-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minoa-io-llms.txt
- group: other
  href: https://artifacts.apis.io/minoa-io/a2a/minoa-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/minoa-io-a2a.yml
- group: other
  href: https://artifacts.apis.io/minoa-io/hosts/minoa-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/minoa-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/minoa-io/vendors/minoa-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/minoa-io-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.minoa.io/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.minoa.io/pages/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.minoa.io/pages/getting-started/introduction
- group: auth
  href: https://artifacts.apis.io/minoa-io/security/minoa-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/minoa-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/minoa-io/security/minoa-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minoa-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.minoa.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.minoa.io/
- group: docs
  title: ''
  type: APIReference
  url: https://www.minoa.io/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.minoa.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.minoa.io/blog
- group: other
  title: ''
  type: Developers
  url: https://www.minoa.io/developers
created: '2026-11-18'
description: Minoa provides value intelligence solutions that help businesses assess and optimize the financial impact of deals and renewals. Their platform aggregates customer data, pricing, and usage metrics to generate actionable insights for go‑to‑market teams, finance, and product leaders. By delivering real‑time ROI calculations and scenario modeling, Minoa enables companies to make data‑driven decisions throughout the sales cycle and post‑sale renewal process, improving win rates and reducing churn.
image: https://www.minoa.io/api/og?title=The%20Value%20Intelligence%20Layer
json_schemas:
- name: GlossaryTerm
  property_count: 9
  slug: minoa-io-glossary-term
- name: GlossaryTermSummary
  property_count: 7
  slug: minoa-io-glossary-term-summary
- name: Post
  property_count: 13
  slug: minoa-io-post
- name: PostSummary
  property_count: 11
  slug: minoa-io-post-summary
jsonld:
- class_count: 3
  name: Minoa Io Context
  property_count: 14
  slug: minoa-io-context
layout: provider
modified: '2026-11-18'
name: Minoa
nav: Providers
network: true
overview: 'Minoa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Company API, Content API, Discovery API, and 2 more. Tagged areas include Company, Value-Intelligence, Software-as-a-Service, B2B, and Analytics.


  The Minoa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Minoa''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Minoa Plans Pricing
  plan_count: 3
  slug: minoa-io-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Minoa API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: minoa-io-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.99
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 69.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Minoa Authentication
  slug: minoa-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Minoa Domain Security
  slug: minoa-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Minoa Trust Center
  slug: minoa-io-trust-center
  summary_line: SOC 2, GDPR
slug: minoa-io
tags:
- Company
- Value-Intelligence
- Software-as-a-Service
- B2B
- Analytics
website: https://www.minoa.io/
---
