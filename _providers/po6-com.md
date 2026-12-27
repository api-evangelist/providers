---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST API for sending transactional email and managing mailboxes, aliases, domains, and landing pages.
  name: PO6 REST API
  slug: po6-rest-api
- description: Model Context Protocol (MCP) API for AI agents to read mailboxes, manage aliases and domains, and build landing pages.
  name: PO6 MCP API
  slug: po6-mcp-api
- baseURL: https://api.po6.com
  baseurl_source: declared
  description: 'PO6 API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PO6 API
  slug: po6-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/po6-com/capabilities/po6-com-capability-edges.yml
  title: PO6 Business Capability Map
  type: CapabilityMap
  url: capabilities/po6-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/po6-com/plans/po6-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/po6-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/po6-com/rules/po6-com-rules.yml
  title: ''
  type: Spectral
  url: rules/po6-com-rules.yml
- group: design
  href: https://artifacts.apis.io/po6-com/json-ld/po6-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/po6-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/po6-com/vocabulary/po6-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/po6-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/po6-com/data-model/po6-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/po6-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/po6-com/conformance/po6-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/po6-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/po6-com/llms/po6-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/po6-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/po6-com/well-known/po6-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/po6-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/po6-com/hosts/po6-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/po6-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/po6-com/vendors/po6-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/po6-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://po6.com/security
- group: auth
  href: https://artifacts.apis.io/po6-com/security/po6-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/po6-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://po6.com/
- group: docs
  title: ''
  type: Documentation
  url: https://po6.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://po6.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://po6.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://po6.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://po6.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://support.po6.com/
created: '2026-11-21'
description: PO6 offers short, memorable @po6.com email addresses that forward to any existing inbox and can be used with custom domains. The service includes landing‑page templates for lead capture, AI‑agent access via the open MCP standard, and optional business‑card and wallet integrations. Plans start at $1 per address per month and a free plan is available.
image: https://po6.com/og-image.png
json_schemas:
- name: GetApiDeliverabilitySuppressionsResponse
  property_count: 1
  slug: po6-com-get-api-deliverability-suppressions-response
- name: GetApiMcpApiKeysIdUsageResponse
  property_count: 5
  slug: po6-com-get-api-mcp-api-keys-id-usage-response
- name: PostApiSendRequest
  property_count: 6
  slug: po6-com-post-api-send-request
- name: PostApiSendResponse
  property_count: 1
  slug: po6-com-post-api-send-response
- name: PutApiDeliverabilityWebhookResponse
  property_count: 1
  slug: po6-com-put-api-deliverability-webhook-response
jsonld:
- class_count: 5
  name: Po6 Com Context
  property_count: 14
  slug: po6-com-context
layout: provider
modified: '2026-11-21'
name: PO6
nav: Providers
network: true
overview: 'PO6 is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Email Forwarding, Landing Pages, AI Agents, and Domain Forwarding.


  The PO6 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PO6''s developer surface includes documentation, API reference, pricing, support, and 16 more developer resources.'
plans:
- name: PO6 Plans Pricing
  plan_count: 6
  slug: po6-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: PO6 API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: po6-com-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 34.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.54
  coverage:
    artifact_dirs: 17
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 20.9
    discoverability: 78.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PO6 Domain Security
  slug: po6-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: po6-com
tags:
- Email
- Email Forwarding
- Landing Pages
- AI Agents
- Domain Forwarding
- Business Cards
- Short Email
website: https://po6.com/
---
