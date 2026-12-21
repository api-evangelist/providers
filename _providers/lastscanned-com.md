---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 10
  human_in_the_loop: 3
  name: lastscanned Agentic Access
  operation_count: 25
  slug: lastscanned-com-agentic-access
  summary_line: 25 operations · 10 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.lastscanned.com
  baseurl_source: declared
  description: The Account API from lastscanned — 5 operation(s) for account.
  name: lastscanned Account API
  slug: lastscanned-com-account-api
- baseURL: https://api.lastscanned.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Carriers API from lastscanned — 1 operation(s) for carriers.
  name: lastscanned Carriers API
  slug: lastscanned-com-carriers-api
- baseURL: https://api.lastscanned.com
  baseurl_source: declared
  description: The Track API from lastscanned — 2 operation(s) for track.
  name: lastscanned Track API
  slug: lastscanned-com-track-api
- baseURL: https://api.lastscanned.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Tracking API from lastscanned — 3 operation(s) for tracking.
  name: lastscanned Tracking API
  slug: lastscanned-com-tracking-api
- baseURL: https://api.lastscanned.com
  baseurl_source: declared
  description: The Watches API from lastscanned — 2 operation(s) for watches.
  name: lastscanned Watches API
  slug: lastscanned-com-watches-api
- baseURL: https://api.lastscanned.com
  baseurl_source: declared
  description: The Webhooks API from lastscanned — 6 operation(s) for webhooks.
  name: lastscanned Webhooks API
  slug: lastscanned-com-webhooks-api
artifact_total: 16
asyncapis:
- description: ''
  name: Lastscanned Com Webhooks
  slug: lastscanned-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/lastscanned-com/capabilities/lastscanned-com-capability-edges.yml
  title: lastscanned Business Capability Map
  type: CapabilityMap
  url: capabilities/lastscanned-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lastscanned-com/agentic-access/lastscanned-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lastscanned-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lastscanned-com/plans/lastscanned-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lastscanned-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/rules/lastscanned-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lastscanned-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/json-ld/lastscanned-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lastscanned-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lastscanned-com/vocabulary/lastscanned-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lastscanned-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lastscanned-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/asyncapi/lastscanned-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lastscanned-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/data-model/lastscanned-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lastscanned-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lastscanned-com/authentication/lastscanned-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lastscanned-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/errors/lastscanned-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lastscanned-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lastscanned-com/conformance/lastscanned-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lastscanned-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lastscanned-com/llms/lastscanned-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lastscanned-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lastscanned-com/a2a/lastscanned-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lastscanned-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/lastscanned-com/hosts/lastscanned-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lastscanned-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lastscanned-com/vendors/lastscanned-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lastscanned-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lastscanned.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://lastscanned.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lastscanned.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.lastscanned.com/login
- group: auth
  href: https://artifacts.apis.io/lastscanned-com/security/lastscanned-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lastscanned-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lastscanned.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lastscanned.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lastscanned.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lastscanned.com
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.lastscanned.com/#pricing
- group: commercial
  href: https://artifacts.apis.io/lastscanned-com/terms/lastscanned-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lastscanned-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lastscanned-com/privacy/lastscanned-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lastscanned-com-privacy-policy.yml
created: '2026-10-29'
description: lastscanned provides a Package Tracking API and an MCP server that supports integration with 542 carriers worldwide. It offers real‑time tracking number lookup, bulk CSV and batch tracking, webhook notifications, and AI‑agent enabled tracking with keyless Stripe MPP 402 support. The service includes detailed carrier auto‑detection, pricing plans, and extensive documentation for developers.
finops:
- has_sources: true
  method: derived
  name: lastscanned Finops
  primary_unit: subscription
  service_category: ''
  slug: lastscanned-com-finops
  template: false
image: https://lastscanned.com/opengraph-image.png?opengraph-image.34e8ufk3hu7w5.png
jsonld:
- class_count: 11
  name: Lastscanned Com Context
  property_count: 42
  slug: lastscanned-com-context
layout: provider
modified: '2026-10-29'
name: lastscanned
nav: Providers
network: true
overview: 'lastscanned publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Carriers API, Track API, and 3 more. Tagged areas include Company, Tracking, Logistics, and MCP.


  The lastscanned catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  lastscanned''s developer surface includes authentication, documentation, API reference, pricing, and 24 more developer resources.'
plans:
- name: lastscanned Plans Pricing
  plan_count: 2
  slug: lastscanned-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: lastscanned API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: lastscanned-com-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.94
  coverage:
    artifact_dirs: 29
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 39.0
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lastscanned-com/lastscanned-com-2026-11-03T134657.png
security:
- kind: authentication
  name: lastscanned Authentication
  slug: lastscanned-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: lastscanned Domain Security
  slug: lastscanned-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: lastscanned-com-manage-keys
  slug: lastscanned-com-manage-keys
- name: lastscanned-com-set-webhook
  slug: lastscanned-com-set-webhook
slug: lastscanned-com
tags:
- Company
- Tracking
- Logistics
- MCP
website: https://lastscanned.com
---
