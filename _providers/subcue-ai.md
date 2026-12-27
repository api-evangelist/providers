---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Subcue AI Agentic Access
  operation_count: 3
  slug: subcue-ai-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://subcue.ai
  baseurl_source: declared
  description: API metadata and machine-readable entry points.
  name: Subcue AI Discovery API
  slug: subcue-ai-discovery-api
- baseURL: https://subcue.ai
  baseurl_source: declared
  description: Public subscription plan and billing-cycle information.
  name: Subcue AI Plans API
  slug: subcue-ai-plans-api
- baseURL: https://subcue.ai
  baseurl_source: declared
  description: Public desktop release information.
  name: Subcue AI Releases API
  slug: subcue-ai-releases-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/subcue-ai/agentic-access/subcue-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/subcue-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/subcue-ai/plans/subcue-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/subcue-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/subcue-ai/rules/subcue-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/subcue-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/subcue-ai/json-ld/subcue-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/subcue-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/subcue-ai/vocabulary/subcue-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/subcue-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/subcue-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/subcue-ai/data-model/subcue-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/subcue-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/subcue-ai/errors/subcue-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/subcue-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/subcue-ai/conformance/subcue-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/subcue-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/subcue-ai/llms/subcue-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/subcue-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/subcue-ai/well-known/subcue-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/subcue-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/subcue-ai/hosts/subcue-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/subcue-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/subcue-ai/vendors/subcue-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/subcue-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://subcue.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://subcue.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://subcue.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://subcue.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://subcue.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://subcue.ai/answers/topic/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://subcue.ai/developers
- group: auth
  href: https://artifacts.apis.io/subcue-ai/security/subcue-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/subcue-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/subcue-ai/security/subcue-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subcue-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://subcue.ai/
created: '2026-11-25'
description: Subcue AI provides an AI interview assistant for Mac, Windows, iPhone, iPad and Android. It offers real‑time answer suggestions during live video interviews, dual‑audio capture, speech‑to‑text transcription, and analytics to improve interview performance.
image: https://subcue.ai/og.jpg
json_schemas:
- name: ApiIndex
  property_count: 7
  slug: subcue-ai-api-index
- name: LatestReleaseResponse
  property_count: 0
  slug: subcue-ai-latest-release-response
- name: PlansResponse
  property_count: 3
  slug: subcue-ai-plans-response
jsonld:
- class_count: 6
  name: Subcue Ai Context
  property_count: 27
  slug: subcue-ai-context
layout: provider
modified: '2026-11-25'
name: Subcue AI
nav: Providers
network: true
overview: 'Subcue AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Discovery API, Plans API, and Releases API. Tagged areas include Artificial Intelligence, Interview, Assistant, Real-Time, and Productivity.


  The Subcue AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Subcue AI''s developer surface includes pricing, getting-started guide, API reference, and 20 more developer resources.'
plans:
- name: Subcue AI Plans Pricing
  plan_count: 3
  slug: subcue-ai-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Subcue AI API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 1
  slug: subcue-ai-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 46.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.11
  coverage:
    artifact_dirs: 20
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 65.5
    developer_ergonomics: 20.3
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Subcue AI Domain Security
  slug: subcue-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Subcue AI Vulnerability Disclosure
  slug: subcue-ai-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: subcue-ai-discovery
  slug: subcue-ai-discovery
  url: https://artifacts.apis.io/subcue-ai/skills/subcue-ai-discovery.md
slug: subcue-ai
tags:
- Artificial Intelligence
- Interview
- Assistant
- Real-Time
- Productivity
website: https://subcue.ai/
---
