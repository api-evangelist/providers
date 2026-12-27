---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Anchord AI Agentic Access
  operation_count: 20
  slug: anchord-ai-agentic-access
  summary_line: 20 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.anchord.ai/api
  baseurl_source: declared
  description: The Dupes API from Anchord AI — 2 operation(s) for dupes.
  name: Anchord AI Dupes API
  slug: anchord-ai-dupes-api
- baseURL: https://api.anchord.ai/api
  baseurl_source: declared
  description: The Entities API from Anchord AI — 4 operation(s) for entities.
  name: Anchord AI Entities API
  slug: anchord-ai-entities-api
- baseURL: https://api.anchord.ai/api
  baseurl_source: declared
  description: The Guard API from Anchord AI — 2 operation(s) for guard.
  name: Anchord AI Guard API
  slug: anchord-ai-guard-api
- baseURL: https://api.anchord.ai/api
  baseurl_source: declared
  description: The Health API from Anchord AI — 1 operation(s) for health.
  name: Anchord AI Health API
  slug: anchord-ai-health-api
- baseURL: https://api.anchord.ai/api
  baseurl_source: declared
  description: The Ingest API from Anchord AI — 1 operation(s) for ingest.
  name: Anchord AI Ingest API
  slug: anchord-ai-ingest-api
- baseURL: https://api.anchord.ai/api
  baseurl_source: declared
  description: The Links API from Anchord AI — 1 operation(s) for links.
  name: Anchord AI Links API
  slug: anchord-ai-links-api
- baseURL: https://api.anchord.ai/api
  baseurl_source: declared
  description: The Resolve API from Anchord AI — 4 operation(s) for resolve.
  name: Anchord AI Resolve API
  slug: anchord-ai-resolve-api
- baseURL: https://api.anchord.ai/api
  baseurl_source: declared
  description: The Sources API from Anchord AI — 2 operation(s) for sources.
  name: Anchord AI Sources API
  slug: anchord-ai-sources-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/anchord-ai/capabilities/anchord-ai-capability-edges.yml
  title: Anchord AI Business Capability Map
  type: CapabilityMap
  url: capabilities/anchord-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/anchord-ai/agentic-access/anchord-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anchord-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/anchord-ai/plans/anchord-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anchord-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anchord-ai/rules/anchord-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/anchord-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/anchord-ai/json-ld/anchord-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anchord-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/anchord-ai/vocabulary/anchord-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anchord-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anchord-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anchord-ai/data-model/anchord-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anchord-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/anchord-ai/errors/anchord-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anchord-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anchord-ai/conformance/anchord-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anchord-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anchord-ai/llms/anchord-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anchord-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/anchord-ai/hosts/anchord-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anchord-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/anchord-ai/vendors/anchord-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anchord-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.anchord.ai/security
- group: auth
  href: https://artifacts.apis.io/anchord-ai/security/anchord-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anchord-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anchord-ai/security/anchord-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anchord-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anchord.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.anchord.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.anchord.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.anchord.ai/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.anchord.ai/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.anchord.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.anchord.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anchord.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anchord.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/anchord-ai/terms/anchord-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anchord-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anchord-ai/privacy/anchord-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anchord-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anchord-ai/eligibility/anchord-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anchord-ai-eligibility.yml
created: '2026-11-01'
description: Resolve records to AnchorIDs, guard every write, and escalate ambiguity to humans. The read‑only identity + trust layer for agents writing to HubSpot, Salesforce, and Stripe. Anchord is the read‑only identity + trust layer agents use before writing to HubSpot, Salesforce, Stripe, or any other system. Resolve records to canonical identities, guard every write, and escalate ambiguity to humans — never guess, never duplicate.
finops:
- has_sources: true
  method: derived
  name: Anchord AI Finops
  primary_unit: subscription
  service_category: ''
  slug: anchord-ai-finops
  template: false
image: https://www.anchord.ai/brand/logo-wordmark.png
json_schemas:
- name: BatchResult
  property_count: 10
  slug: anchord-ai-batch-result
- name: DupeCluster
  property_count: 11
  slug: anchord-ai-dupe-cluster
- name: Entity
  property_count: 12
  slug: anchord-ai-entity
- name: GuardBatchResult
  property_count: 9
  slug: anchord-ai-guard-batch-result
- name: GuardWriteResponse
  property_count: 9
  slug: anchord-ai-guard-write-response
- name: Link
  property_count: 7
  slug: anchord-ai-link
- name: LinkSource
  property_count: 0
  slug: anchord-ai-link-source
- name: ResolveResponse
  property_count: 13
  slug: anchord-ai-resolve-response
- name: Source
  property_count: 7
  slug: anchord-ai-source
jsonld:
- class_count: 18
  name: Anchord Ai Context
  property_count: 56
  slug: anchord-ai-context
layout: provider
modified: '2026-11-01'
name: Anchord AI
nav: Providers
network: true
overview: 'Anchord AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Dupes API, Entities API, Guard API, and 5 more. Tagged areas include Artificial Intelligence, Identity, Trust, Write-Guard, and Integration.


  The Anchord AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Anchord AI''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Anchord AI Plans Pricing
  plan_count: 4
  slug: anchord-ai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Anchord AI Rate Limits
  slug: anchord-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Anchord AI API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 1
  slug: anchord-ai-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.01
  coverage:
    artifact_dirs: 39
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/anchord-ai/anchord-ai-2026-12-08T192214.png
security:
- kind: authentication
  name: Anchord AI Authentication
  slug: anchord-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Anchord AI Domain Security
  slug: anchord-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Anchord AI Vulnerability Disclosure
  slug: anchord-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: anchord-ai
tags:
- Artificial Intelligence
- Identity
- Trust
- Write-Guard
- Integration
website: https://anchord.ai/
---
