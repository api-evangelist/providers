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
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ploti API for real‑estate data access
  name: Ploti API
  slug: ploti-api
- baseURL: https://api.ploti.ai
  baseurl_source: declared
  description: Find and read Ploti's data inside the workspace's coverage, show results on a map, request the data Ploti does not have yet, and be told by webhook when a request or a dataset changes. Every call acts
  name: Ploti API V1 API
  slug: ploti-api-v1-api
artifact_total: 12
asyncapis:
- description: ''
  name: Ploti Ai Webhooks
  slug: ploti-ai-webhooks
common:
- group: design
  href: https://artifacts.apis.io/ploti-ai/rules/ploti-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ploti-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ploti-ai/json-ld/ploti-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ploti-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ploti-ai/vocabulary/ploti-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ploti-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ploti-ai/conformance/ploti-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ploti-ai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/ploti-ai/plans/ploti-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ploti-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ploti-ai/asyncapi/ploti-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ploti-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ploti-ai/data-model/ploti-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ploti-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/ploti-ai/conventions/ploti-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ploti-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/ploti-ai/conventions/ploti-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ploti-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ploti-ai/authentication/ploti-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ploti-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/ploti-ai/errors/ploti-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ploti-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/ploti-ai/well-known/ploti-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ploti-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ploti-ai/hosts/ploti-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ploti-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ploti-ai/vendors/ploti-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ploti-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ploti.ai/docs/developers/keys-and-setup
- group: auth
  href: https://artifacts.apis.io/ploti-ai/security/ploti-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ploti-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ploti.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ploti.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ploti.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.ploti.ai/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.ploti.ai/contact
- group: other
  title: ''
  type: Developers
  url: https://www.ploti.ai/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ploti.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ploti.ai/privacy
created: '2026-11-21'
description: Ploti provides a real‑estate data layer for AI applications, delivering parcel, zoning, permit, and ordinance information across U.S. markets. Their platform aggregates public records and offers APIs that let developers enrich AI assistants, chatbots, and other tools with accurate property data, supporting use‑cases like site selection, market analysis, and automated compliance checks. The service includes extensive coverage of counties, detailed parcel attributes, and integrates with major AI models such as Claude, ChatGPT, Gemini, and more, enabling seamless data access for AI‑driven workflows.
image: https://cdn.ploti.ai/static/og/9cc492d3c011/homepage.jpg
json_schemas:
- name: DataFeed.Dataset
  property_count: 13
  slug: ploti-ai-data-feed-dataset
- name: FeedSubscription.PreviewDataset
  property_count: 14
  slug: ploti-ai-feed-subscription-preview-dataset
- name: RequestStatus.Headline
  property_count: 4
  slug: ploti-ai-request-status-headline
- name: RequestStatus.View
  property_count: 12
  slug: ploti-ai-request-status-view
jsonld:
- class_count: 16
  name: Ploti Ai Context
  property_count: 75
  slug: ploti-ai-context
layout: provider
modified: '2026-11-21'
name: Ploti
nav: Providers
network: true
overview: 'Ploti publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include Company, Real Estate, Artificial Intelligence, and Data.


  The Ploti catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ploti''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Ploti Plans Pricing
  plan_count: 6
  slug: ploti-ai-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Ploti API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 7
  slug: ploti-ai-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.34
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ploti Authentication
  slug: ploti-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ploti Domain Security
  slug: ploti-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ploti-ai
tags:
- Company
- Real Estate
- Artificial Intelligence
- Data
website: https://ploti.ai/
---
