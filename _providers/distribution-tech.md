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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: distribution-tech Agentic Access
  operation_count: 23
  slug: distribution-tech-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- baseURL: https://app.distribution.tech/api/v1
  baseurl_source: spec
  description: The Audience API from distribution-tech — 1 operation(s) for audience.
  name: distribution-tech Audience API
  slug: distribution-tech-audience-api
- baseURL: https://app.distribution.tech/api/v1
  baseurl_source: spec
  description: The Brain API from distribution-tech — 1 operation(s) for brain.
  name: distribution-tech Brain API
  slug: distribution-tech-brain-api
- baseURL: https://app.distribution.tech/api/v1
  baseurl_source: spec
  description: The Campaigns API from distribution-tech — 4 operation(s) for campaigns.
  name: distribution-tech Campaigns API
  slug: distribution-tech-campaigns-api
- baseURL: https://app.distribution.tech/api/v1
  baseurl_source: spec
  description: The Creators API from distribution-tech — 3 operation(s) for creators.
  name: distribution-tech Creators API
  slug: distribution-tech-creators-api
- baseURL: https://app.distribution.tech/api/v1
  baseurl_source: spec
  description: The Evidence API from distribution-tech — 1 operation(s) for evidence.
  name: distribution-tech Evidence API
  slug: distribution-tech-evidence-api
- baseURL: https://app.distribution.tech/api/v1
  baseurl_source: spec
  description: The Feedback API from distribution-tech — 1 operation(s) for feedback.
  name: distribution-tech Feedback API
  slug: distribution-tech-feedback-api
- baseURL: https://app.distribution.tech/api/v1
  baseurl_source: spec
  description: The Inventory API from distribution-tech — 1 operation(s) for inventory.
  name: distribution-tech Inventory API
  slug: distribution-tech-inventory-api
- baseURL: https://app.distribution.tech/api/v1
  baseurl_source: spec
  description: The Plans API from distribution-tech — 6 operation(s) for plans.
  name: distribution-tech Plans API
  slug: distribution-tech-plans-api
- baseURL: https://app.distribution.tech/api/v1
  baseurl_source: spec
  description: The Results API from distribution-tech — 1 operation(s) for results.
  name: distribution-tech Results API
  slug: distribution-tech-results-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/distribution-tech/capabilities/distribution-tech-capability-edges.yml
  title: distribution-tech Business Capability Map
  type: CapabilityMap
  url: capabilities/distribution-tech-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/distribution-tech/agentic-access/distribution-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/distribution-tech-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/distribution-tech/rules/distribution-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/distribution-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/distribution-tech/json-ld/distribution-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/distribution-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/distribution-tech/vocabulary/distribution-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/distribution-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/distribution-tech/data-model/distribution-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/distribution-tech-data-model.yml
- group: design
  href: https://artifacts.apis.io/distribution-tech/conventions/distribution-tech-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/distribution-tech-conventions.yml
- group: design
  href: https://artifacts.apis.io/distribution-tech/conventions/distribution-tech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/distribution-tech-conventions.yml
- group: auth
  href: https://artifacts.apis.io/distribution-tech/security/distribution-tech-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/distribution-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/distribution-tech/authentication/distribution-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/distribution-tech-authentication.yml
- group: design
  href: https://artifacts.apis.io/distribution-tech/errors/distribution-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/distribution-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/distribution-tech/conformance/distribution-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/distribution-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/distribution-tech/llms/distribution-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/distribution-tech-llms.txt
- group: auth
  href: https://artifacts.apis.io/distribution-tech/well-known/distribution-tech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/distribution-tech-security.txt
- group: auth
  href: https://artifacts.apis.io/distribution-tech/well-known/distribution-tech-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/distribution-tech-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/distribution-tech/well-known/distribution-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/distribution-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/distribution-tech/hosts/distribution-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/distribution-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/distribution-tech/vendors/distribution-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/distribution-tech-vendors.yml
- group: auth
  href: https://artifacts.apis.io/distribution-tech/security/distribution-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/distribution-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/distribution-tech/security/distribution-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/distribution-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://distribution.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://distribution.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://distribution.tech/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://distribution.tech/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://distribution.tech/how-it-works
- group: company
  title: ''
  type: Blog
  url: https://distribution.tech/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://distribution.tech/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://distribution.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://distribution.tech/privacy
- group: commercial
  href: https://artifacts.apis.io/distribution-tech/terms/distribution-tech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/distribution-tech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/distribution-tech/privacy/distribution-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/distribution-tech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/distribution-tech/eligibility/distribution-tech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/distribution-tech-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://distribution.tech/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.distribution.tech/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://distribution.tech/openapi.json
  - status: null
    url: https://distribution.tech/mcp
  - status: null
    url: https://app.distribution.tech/openapi.json
  - status: null
    url: https://docs.distribution.tech/openapi.json
  - status: null
    url: https://docs.distribution.tech/mcp
  - status: 401
    url: https://app.distribution.tech/api/mcp
  reason: partner-login
  state: gated
created: '2026-10-22'
description: distribution-tech is a platform that connects technology companies with creator‑driven distribution channels. It offers a unified workspace where brands can design, launch, and track multi‑channel campaigns, leveraging vetted creators to amplify product launches, funding announcements, and feature releases. The service provides pricing transparency, real‑time analytics, and a streamlined approval workflow, aiming to simplify go‑to‑market strategies for SaaS and tech startups.
image: https://distribution.tech/og/home.jpg
json_schemas:
- name: AudienceFit
  property_count: 9
  slug: distribution-tech-audience-fit
- name: BrainResponse
  property_count: 0
  slug: distribution-tech-brain-response
- name: CampaignCreated
  property_count: 6
  slug: distribution-tech-campaign-created
- name: CampaignInput
  property_count: 12
  slug: distribution-tech-campaign-input
- name: CampaignStatus
  property_count: 14
  slug: distribution-tech-campaign-status
- name: Creator
  property_count: 35
  slug: distribution-tech-creator
- name: Creators
  property_count: 7
  slug: distribution-tech-creators
- name: Evidence
  property_count: 1
  slug: distribution-tech-evidence
- name: FeedbackInput
  property_count: 4
  slug: distribution-tech-feedback-input
- name: FeedbackList
  property_count: 1
  slug: distribution-tech-feedback-list
- name: FeedbackSent
  property_count: 3
  slug: distribution-tech-feedback-sent
- name: Inventory
  property_count: 4
  slug: distribution-tech-inventory
- name: Quote
  property_count: 20
  slug: distribution-tech-quote
- name: Results
  property_count: 1
  slug: distribution-tech-results
jsonld:
- class_count: 48
  name: Distribution Tech Context
  property_count: 192
  slug: distribution-tech-context
layout: provider
modified: '2026-10-22'
name: distribution-tech
nav: Providers
network: true
overview: 'distribution-tech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Audience API, Brain API, Campaigns API, and 6 more. Tagged areas include Company, Distribution, Marketing, Software-as-a-Service, and Creator Economy.


  The distribution-tech catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  distribution-tech''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 28 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: distribution-tech API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 1
  slug: distribution-tech-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.94
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/distribution-tech/distribution-tech-2026-11-03T130805.png
security:
- kind: authentication
  name: distribution-tech Authentication
  slug: distribution-tech-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: distribution-tech Domain Security
  slug: distribution-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: distribution-tech Vulnerability Disclosure
  slug: distribution-tech-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: distribution-tech
tags:
- Company
- Distribution
- Marketing
- Software-as-a-Service
- Creator Economy
website: https://distribution.tech/
---
