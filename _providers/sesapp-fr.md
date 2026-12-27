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
    event_surface_described: false
    idempotency: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: SesApp Agentic Access
  operation_count: 17
  slug: sesapp-fr-agentic-access
  summary_line: 17 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://sesapp.fr
  baseurl_source: declared
  description: The Agent API from SesApp — 9 operation(s) for agent.
  name: SesApp Agent API
  slug: sesapp-fr-agent-api
- baseURL: https://sesapp.fr
  baseurl_source: declared
  description: The Mcp API from SesApp — 1 operation(s) for mcp.
  name: SesApp MCP API
  slug: sesapp-fr-mcp-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/sesapp-fr/capabilities/sesapp-fr-capability-edges.yml
  title: SesApp Business Capability Map
  type: CapabilityMap
  url: capabilities/sesapp-fr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sesapp-fr/agentic-access/sesapp-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sesapp-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sesapp-fr/rules/sesapp-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/sesapp-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/sesapp-fr/json-ld/sesapp-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sesapp-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/sesapp-fr/vocabulary/sesapp-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sesapp-fr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sesapp-fr/data-model/sesapp-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sesapp-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/sesapp-fr/conventions/sesapp-fr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sesapp-fr-conventions.yml
- group: design
  href: https://artifacts.apis.io/sesapp-fr/conventions/sesapp-fr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sesapp-fr-conventions.yml
- group: design
  href: https://artifacts.apis.io/sesapp-fr/errors/sesapp-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sesapp-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sesapp-fr/conformance/sesapp-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sesapp-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sesapp-fr/llms/sesapp-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sesapp-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/sesapp-fr/well-known/sesapp-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sesapp-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/sesapp-fr/hosts/sesapp-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sesapp-fr-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://sesapp.fr/llms.txt
- group: auth
  href: https://artifacts.apis.io/sesapp-fr/authentication/sesapp-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sesapp-fr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sesapp-fr/security/sesapp-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sesapp-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sesapp.fr/
- group: company
  title: ''
  type: Blog
  url: https://sesapp.fr/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sesapp.fr/tarifs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sesapp.fr/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sesapp.fr/legal/privacy
- group: operate
  title: ''
  type: Contact
  url: https://sesapp.fr/contact
created: '2026-11-24'
description: SesApp provides a digital access sheet for short‑term rentals, allowing hosts to share door codes, Wi‑Fi credentials, parking information and custom instructions via a single revocable link. The service offers free basic access and paid plans with multiple sheets, automatic expiration, API and webhooks for integration with property‑management workflows. It targets hosts, conciergeries and travelers seeking seamless check‑in without apps.
image: https://sesapp.fr/og.jpg
jsonld:
- class_count: 2
  name: Sesapp Fr Context
  property_count: 6
  slug: sesapp-fr-context
layout: provider
modified: '2026-11-24'
name: SesApp
nav: Providers
network: true
overview: 'SesApp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent API and MCP API. Tagged areas include Short-Term Rental, Identity and Access Management, Webhook, Software-as-a-Service, and Hospitality.


  The SesApp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SesApp''s developer surface includes API reference, authentication, engineering blog, pricing, and 18 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: SesApp API Rules
  rule_count: 39
  severity_counts:
    error: 30
    hint: 0
    info: 5
    warn: 4
  slug: sesapp-fr-rules
score:
  band: thin
  composite: 33.8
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
    base: 33.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.76
  coverage:
    artifact_dirs: 22
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SesApp Authentication
  slug: sesapp-fr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SesApp Domain Security
  slug: sesapp-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sesapp-fr
tags:
- Short-Term Rental
- Identity and Access Management
- Webhook
- Software-as-a-Service
- Hospitality
website: https://sesapp.fr/
---
