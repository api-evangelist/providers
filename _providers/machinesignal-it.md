---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: machinesignal-it Agentic Access
  operation_count: 8
  slug: machinesignal-it-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 2
apis:
- baseURL: https://staging.machinesignal.it
  baseurl_source: declared
  description: The Health API from machinesignal-it — 1 operation(s) for health.
  name: machinesignal-it Health API
  slug: machinesignal-it-health-api
- baseURL: https://staging.machinesignal.it
  baseurl_source: declared
  description: The Lead Opportunity Score API from machinesignal-it — 1 operation(s) for lead opportunity score.
  name: machinesignal-it Lead Opportunity Score API
  slug: machinesignal-it-lead-opportunity-score-api
- baseURL: https://api.machinesignal.it
  baseurl_source: declared
  description: The Order Intents API from machinesignal-it — 4 operation(s) for order intents.
  name: machinesignal-it Order Intents API
  slug: machinesignal-it-order-intents-api
- baseURL: https://api.machinesignal.it
  baseurl_source: declared
  description: The Previews API from machinesignal-it — 1 operation(s) for previews.
  name: machinesignal-it Previews API
  slug: machinesignal-it-previews-api
- baseURL: https://staging.machinesignal.it
  baseurl_source: declared
  description: The Usage API from machinesignal-it — 1 operation(s) for usage.
  name: machinesignal-it Usage API
  slug: machinesignal-it-usage-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/machinesignal-it/capabilities/machinesignal-it-capability-edges.yml
  title: machinesignal-it Business Capability Map
  type: CapabilityMap
  url: capabilities/machinesignal-it-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/machinesignal-it/mcp/machinesignal-it-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/machinesignal-it-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/machinesignal-it/agentic-access/machinesignal-it-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/machinesignal-it-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/machinesignal-it/rules/machinesignal-it-rules.yml
  title: ''
  type: Spectral
  url: rules/machinesignal-it-rules.yml
- group: design
  href: https://artifacts.apis.io/machinesignal-it/json-ld/machinesignal-it-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/machinesignal-it-context.jsonld
- group: design
  href: https://artifacts.apis.io/machinesignal-it/vocabulary/machinesignal-it-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/machinesignal-it-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/machinesignal-it/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/machinesignal-it/data-model/machinesignal-it-data-model.yml
  title: ''
  type: DataModel
  url: data-model/machinesignal-it-data-model.yml
- group: auth
  href: https://artifacts.apis.io/machinesignal-it/security/machinesignal-it-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/machinesignal-it-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/machinesignal-it/errors/machinesignal-it-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/machinesignal-it-problem-types.yml
- group: design
  href: https://artifacts.apis.io/machinesignal-it/conformance/machinesignal-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/machinesignal-it-conformance.yml
- group: agent
  href: https://artifacts.apis.io/machinesignal-it/llms/machinesignal-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/machinesignal-it-llms.txt
- group: other
  href: https://artifacts.apis.io/machinesignal-it/a2a/machinesignal-it-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/machinesignal-it-a2a.yml
- group: auth
  href: https://artifacts.apis.io/machinesignal-it/well-known/machinesignal-it-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/machinesignal-it-security.txt
- group: agent
  href: https://artifacts.apis.io/machinesignal-it/well-known/machinesignal-it-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/machinesignal-it-well-known.yml
- group: other
  href: https://artifacts.apis.io/machinesignal-it/hosts/machinesignal-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/machinesignal-it-hosts.yml
- group: other
  href: https://artifacts.apis.io/machinesignal-it/vendors/machinesignal-it-vendors.yml
  title: ''
  type: Vendors
  url: vendors/machinesignal-it-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://machinesignal.it/media/machinesignal-institutional-en-20260902.mp4
- group: auth
  href: https://artifacts.apis.io/machinesignal-it/security/machinesignal-it-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/machinesignal-it-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/machinesignal-it/security/machinesignal-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machinesignal-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://machinesignal.it/
- group: docs
  title: ''
  type: APIReference
  url: https://machinesignal.it/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/machinesignal-it/machinesignal-machine-buyer-docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/machinesignal-it
- group: commercial
  title: ''
  type: TermsOfService
  url: https://machinesignal.it/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://machinesignal.it/
- group: commercial
  href: https://artifacts.apis.io/machinesignal-it/terms/machinesignal-it-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/machinesignal-it-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/machinesignal-it/eligibility/machinesignal-it-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/machinesignal-it-eligibility.yml
created: '2026-10-30'
description: MachineSignal provides automated B2B services that help businesses save time by automating repetitive tasks and simplifying day-to-day work. It offers online services to check and organise data, transforming it into priorities, supporting evidence and practical results ready to use. Based in Italy, MachineSignal focuses on lead scoring, production order automation, and integration with CRM and workflow systems.
image: https://machinesignal.it/favicon.svg
json_schemas:
- name: ArtifactResponse
  property_count: 5
  slug: machinesignal-it-artifact-response
- name: DatasetAcceptedResponse
  property_count: 8
  slug: machinesignal-it-dataset-accepted-response
- name: HealthResponse
  property_count: 2
  slug: machinesignal-it-health-response
- name: LeadOpportunityScoreRequest
  property_count: 4
  slug: machinesignal-it-lead-opportunity-score-request
- name: LeadOpportunityScoreResponse
  property_count: 16
  slug: machinesignal-it-lead-opportunity-score-response
- name: OrderIntentAcceptedResponse
  property_count: 5
  slug: machinesignal-it-order-intent-accepted-response
- name: OrderIntentRequest
  property_count: 22
  slug: machinesignal-it-order-intent-request
- name: OrderStatusResponse
  property_count: 18
  slug: machinesignal-it-order-status-response
- name: PublicPreviewResponse
  property_count: 9
  slug: machinesignal-it-public-preview-response
- name: UsageResponse
  property_count: 4
  slug: machinesignal-it-usage-response
jsonld:
- class_count: 27
  name: Machinesignal It Context
  property_count: 146
  slug: machinesignal-it-context
layout: provider
modified: '2026-10-30'
name: machinesignal-it
nav: Providers
network: true
overview: 'machinesignal-it publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Health API, Lead Opportunity Score API, Order Intents API, and 2 more. Tagged areas include Company, B2B, Automation, Data, and Italy.


  The machinesignal-it catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  machinesignal-it''s developer surface includes API reference, documentation, and 26 more developer resources.'
plans:
- name: machinesignal-it Plans Pricing
  plan_count: 0
  slug: machinesignal-it-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: machinesignal-it Rate Limits
  slug: machinesignal-it-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: machinesignal-it API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: machinesignal-it-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.27
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 22.6
    discoverability: 86.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/machinesignal-it/machinesignal-it-2026-11-03T135156.png
security:
- kind: authentication
  name: machinesignal-it Authentication
  slug: machinesignal-it-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: machinesignal-it Domain Security
  slug: machinesignal-it-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: machinesignal-it Vulnerability Disclosure
  slug: machinesignal-it-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: get-artifact
  slug: machinesignal-it-get-artifact
  url: https://artifacts.apis.io/machinesignal-it/skills/machinesignal-it-get-artifact.md
- name: order-intent
  slug: machinesignal-it-order-intent
  url: https://artifacts.apis.io/machinesignal-it/skills/machinesignal-it-order-intent.md
- name: order-status
  slug: machinesignal-it-order-status
  url: https://artifacts.apis.io/machinesignal-it/skills/machinesignal-it-order-status.md
- name: preview
  slug: machinesignal-it-preview
  url: https://artifacts.apis.io/machinesignal-it/skills/machinesignal-it-preview.md
- name: submit-inputs
  slug: machinesignal-it-submit-inputs
  url: https://artifacts.apis.io/machinesignal-it/skills/machinesignal-it-submit-inputs.md
slug: machinesignal-it
tags:
- Company
- B2B
- Automation
- Data
- Italy
website: https://machinesignal.it/
---
