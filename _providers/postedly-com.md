---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Send API for creating quotes, uploading documents, and ordering mail/fax services.
  name: Postedly Send API
  slug: postedly-send-api
- baseURL: https://postedly.com
  baseurl_source: declared
  description: One document or selected product, one recipient, one approved quote. An agent that already has a document should upload its bytes directly with POST /api/documents using its existing OAuth bearer toke
  name: Postedly Send API API
  slug: postedly-send-api-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/postedly-com/rules/postedly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/postedly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/postedly-com/json-ld/postedly-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postedly-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/postedly-com/vocabulary/postedly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postedly-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/postedly-com/conformance/postedly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postedly-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/postedly-com/plans/postedly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postedly-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postedly-com/data-model/postedly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postedly-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/postedly-com/changelog/postedly-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postedly-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/postedly-com/conventions/postedly-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postedly-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postedly-com/authentication/postedly-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postedly-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/postedly-com/errors/postedly-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postedly-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/postedly-com/llms/postedly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postedly-com-llms.txt
- group: other
  href: https://artifacts.apis.io/postedly-com/a2a/postedly-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/postedly-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/postedly-com/well-known/postedly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postedly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/postedly-com/hosts/postedly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postedly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/postedly-com/vendors/postedly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postedly-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/johnarndt
- group: operate
  title: ''
  type: ChangeLog
  url: https://postedly.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://postedly.com/agent-guide.md#start-with-the-connected-tools
- group: auth
  href: https://artifacts.apis.io/postedly-com/security/postedly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postedly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postedly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://postedly.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://postedly.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://postedly.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postedly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postedly.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://postedly.com/support
created: '2026-11-21'
description: Postedly provides on-demand fax, mail, certified mail, postcards, and handwritten cards for AI assistants and users. Users upload a document, receive a price quote, approve the send, and Postedly handles printing, mailing, or faxing via partners like PostGrid, Telnyx, and Handwrytten. The service is built for individuals, small businesses, and developers integrating mail/fax into workflows, with no subscription fees and per-send pricing.
image: https://postedly.com/brand/postedly-social.png
json_schemas:
- name: CatalogService
  property_count: 18
  slug: postedly-com-catalog-service
- name: Document
  property_count: 8
  slug: postedly-com-document
- name: Order
  property_count: 23
  slug: postedly-com-order
- name: QuoteRequest
  property_count: 5
  slug: postedly-com-quote-request
- name: Quote
  property_count: 16
  slug: postedly-com-quote
- name: ReviewLink
  property_count: 7
  slug: postedly-com-review-link
jsonld:
- class_count: 22
  name: Postedly Com Context
  property_count: 95
  slug: postedly-com-context
layout: provider
modified: '2026-11-21'
name: Postedly
nav: Providers
network: true
overview: 'Postedly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Send API API, and 1 more. Tagged areas include Company, Mail, Fax, Artificial Intelligence, and Automation.


  The Postedly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Postedly''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, support, and 19 more developer resources.'
plans:
- name: Postedly Plans Pricing
  plan_count: 5
  slug: postedly-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Postedly API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: postedly-com-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.74
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Postedly Authentication
  slug: postedly-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Postedly Domain Security
  slug: postedly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: postedly-com
tags:
- Company
- Mail
- Fax
- Artificial Intelligence
- Automation
website: https://postedly.com/
---
