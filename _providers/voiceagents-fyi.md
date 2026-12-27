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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 170
  human_in_the_loop: 20
  name: VoiceAgents Agentic Access
  operation_count: 274
  slug: voiceagents-fyi-agentic-access
  summary_line: 274 operations · 170 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://voiceagents.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from VoiceAgents — 2 operation(s) for academy.
  name: VoiceAgents Academy API
  slug: voiceagents-fyi-academy-api
- baseURL: https://voiceagents.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from VoiceAgents — 166 operation(s) for admin.
  name: VoiceAgents Admin API
  slug: voiceagents-fyi-admin-api
- baseURL: https://voiceagents.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from VoiceAgents — 1 operation(s) for categories.
  name: VoiceAgents Categories API
  slug: voiceagents-fyi-categories-api
- baseURL: https://voiceagents.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from VoiceAgents — 1 operation(s) for certificates.
  name: VoiceAgents Certificates API
  slug: voiceagents-fyi-certificates-api
- baseURL: https://voiceagents.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from VoiceAgents — 2 operation(s) for listings.
  name: VoiceAgents Listings API
  slug: voiceagents-fyi-listings-api
- baseURL: https://voiceagents.fyi/api/v1
  baseurl_source: declared
  description: The Places API from VoiceAgents — 1 operation(s) for places.
  name: VoiceAgents Places API
  slug: voiceagents-fyi-places-api
- baseURL: https://voiceagents.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from VoiceAgents — 1 operation(s) for product categories.
  name: VoiceAgents Product Categories API
  slug: voiceagents-fyi-product-categories-api
- baseURL: https://voiceagents.fyi/api/v1
  baseurl_source: declared
  description: The Products API from VoiceAgents — 2 operation(s) for products.
  name: VoiceAgents Products API
  slug: voiceagents-fyi-products-api
- baseURL: https://voiceagents.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from VoiceAgents — 1 operation(s) for sources.
  name: VoiceAgents Sources API
  slug: voiceagents-fyi-sources-api
- baseURL: https://voiceagents.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from VoiceAgents — 2 operation(s) for sponsor.
  name: VoiceAgents Sponsor API
  slug: voiceagents-fyi-sponsor-api
- baseURL: https://voiceagents.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from VoiceAgents — 1 operation(s) for stats.
  name: VoiceAgents Stats API
  slug: voiceagents-fyi-stats-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/voiceagents-fyi/capabilities/voiceagents-fyi-capability-edges.yml
  title: VoiceAgents Business Capability Map
  type: CapabilityMap
  url: capabilities/voiceagents-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/voiceagents-fyi/agentic-access/voiceagents-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voiceagents-fyi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/voiceagents-fyi/plans/voiceagents-fyi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voiceagents-fyi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voiceagents-fyi/rules/voiceagents-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/voiceagents-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/voiceagents-fyi/json-ld/voiceagents-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voiceagents-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/voiceagents-fyi/vocabulary/voiceagents-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voiceagents-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/voiceagents-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/voiceagents-fyi/data-model/voiceagents-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voiceagents-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/voiceagents-fyi/security/voiceagents-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/voiceagents-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/voiceagents-fyi/errors/voiceagents-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voiceagents-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voiceagents-fyi/conformance/voiceagents-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voiceagents-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voiceagents-fyi/llms/voiceagents-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voiceagents-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/voiceagents-fyi/a2a/voiceagents-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/voiceagents-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/voiceagents-fyi/well-known/voiceagents-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voiceagents-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/voiceagents-fyi/well-known/voiceagents-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voiceagents-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/voiceagents-fyi/hosts/voiceagents-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voiceagents-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/voiceagents-fyi/vendors/voiceagents-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voiceagents-fyi-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://voiceagents.fyi/news
- group: start
  title: ''
  type: GettingStarted
  url: https://voiceagents.fyi/guides/ai-phone-agent-pilot-plan
- group: auth
  href: https://artifacts.apis.io/voiceagents-fyi/security/voiceagents-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voiceagents-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voiceagents-fyi/security/voiceagents-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voiceagents-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voiceagents.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://voiceagents.fyi/developers
- group: docs
  title: ''
  type: APIReference
  url: https://voiceagents.fyi/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voiceagents.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voiceagents.fyi/privacy
- group: operate
  title: ''
  type: Support
  url: https://voiceagents.fyi/support
created: '2026-11-16'
description: VoiceAgents operates a comprehensive directory and comparison platform for AI voice agents and AI receptionists. The site lists 198 voice AI vendors, offering detailed information on pricing models, language support, telephony integration, compliance, and direct links to each vendor’s source. Users can explore products, read guides, and request tailored recommendations through an interactive questionnaire, helping businesses select the right voice AI solution for their needs.
image: https://voiceagents.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: voiceagents-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: voiceagents-fyi-course-detail
- name: Course
  property_count: 13
  slug: voiceagents-fyi-course
- name: ListingItem
  property_count: 15
  slug: voiceagents-fyi-listing-item
- name: Listing
  property_count: 27
  slug: voiceagents-fyi-listing
- name: Product
  property_count: 20
  slug: voiceagents-fyi-product
jsonld:
- class_count: 14
  name: Voiceagents Fyi Context
  property_count: 85
  slug: voiceagents-fyi-context
layout: provider
modified: '2026-11-16'
name: VoiceAgents
nav: Providers
network: true
overview: 'VoiceAgents publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Contact-centre voice AI, AI receptionists, Voice agent platforms, Voice AI APIs, and Outbound and sales calling.


  The VoiceAgents catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VoiceAgents'' developer surface includes getting-started guide, documentation, API reference, support, and 23 more developer resources.'
plans:
- name: VoiceAgents Plans Pricing
  plan_count: 8
  slug: voiceagents-fyi-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: VoiceAgents API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: voiceagents-fyi-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 43.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.61
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 34.3
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: domain-security
  name: VoiceAgents Domain Security
  slug: voiceagents-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VoiceAgents Vulnerability Disclosure
  slug: voiceagents-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: voiceagents-fyi-search-listings
  slug: voiceagents-fyi-search-listings
  url: https://artifacts.apis.io/voiceagents-fyi/skills/voiceagents-fyi-search-listings.md
slug: voiceagents-fyi
tags:
- Contact-centre voice AI
- AI receptionists
- Voice agent platforms
- Voice AI APIs
- Outbound and sales calling
- Healthcare voice AI
- Hospitality voice AI
- Open-source voice frameworks
website: https://voiceagents.fyi
---
