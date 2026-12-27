---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 2
  name: OutreachGenie Agentic Access
  operation_count: 57
  slug: outreachgenie-ai-agentic-access
  summary_line: 57 operations · 39 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.outreachgenie.ai
  baseurl_source: declared
  description: The content API from OutreachGenie — 4 operation(s) for content.
  name: OutreachGenie Content API
  slug: outreachgenie-ai-content-api
- baseURL: https://api.outreachgenie.ai
  baseurl_source: declared
  description: The integration API from OutreachGenie — 1 operation(s) for integration.
  name: OutreachGenie Integration API
  slug: outreachgenie-ai-integration-api
- baseURL: https://api.outreachgenie.ai
  baseurl_source: declared
  description: The Profile Tracker API from OutreachGenie — 3 operation(s) for profile tracker.
  name: OutreachGenie Profile Tracker API
  slug: outreachgenie-ai-profile-tracker-api
- baseURL: https://api.outreachgenie.ai
  baseurl_source: declared
  description: The Runtime API from OutreachGenie — 39 operation(s) for runtime.
  name: OutreachGenie Runtime API
  slug: outreachgenie-ai-runtime-api
- baseURL: https://api.outreachgenie.ai
  baseurl_source: declared
  description: The writing API from OutreachGenie — 1 operation(s) for writing.
  name: OutreachGenie Writing API
  slug: outreachgenie-ai-writing-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/outreachgenie-ai/capabilities/outreachgenie-ai-capability-edges.yml
  title: OutreachGenie Business Capability Map
  type: CapabilityMap
  url: capabilities/outreachgenie-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/outreachgenie-ai/agentic-access/outreachgenie-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/outreachgenie-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/outreachgenie-ai/plans/outreachgenie-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/outreachgenie-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/outreachgenie-ai/rules/outreachgenie-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/outreachgenie-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/outreachgenie-ai/json-ld/outreachgenie-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/outreachgenie-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/outreachgenie-ai/vocabulary/outreachgenie-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/outreachgenie-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/outreachgenie-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/outreachgenie-ai/data-model/outreachgenie-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/outreachgenie-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/outreachgenie-ai/conventions/outreachgenie-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/outreachgenie-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/outreachgenie-ai/conventions/outreachgenie-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/outreachgenie-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/outreachgenie-ai/authentication/outreachgenie-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/outreachgenie-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/outreachgenie-ai/errors/outreachgenie-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/outreachgenie-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/outreachgenie-ai/conformance/outreachgenie-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outreachgenie-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/outreachgenie-ai/llms/outreachgenie-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outreachgenie-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/outreachgenie-ai/well-known/outreachgenie-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outreachgenie-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/outreachgenie-ai/hosts/outreachgenie-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outreachgenie-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/outreachgenie-ai/vendors/outreachgenie-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/outreachgenie-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.outreachgenie.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.outreachgenie.ai/blog/create-linkedin-company-page
- group: docs
  title: ''
  type: APIReference
  url: https://app.outreachgenie.ai/api/runtime/redoc
- group: auth
  href: https://artifacts.apis.io/outreachgenie-ai/security/outreachgenie-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outreachgenie-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outreachgenie.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://outreachgenie.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://outreachgenie.ai/pricing
- group: company
  title: ''
  type: About
  url: https://outreachgenie.ai/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outreachgenie.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outreachgenie.ai/terms
- group: company
  title: ''
  type: Blog
  url: https://outreachgenie.ai/blog
- group: other
  title: ''
  type: Developers
  url: https://outreachgenie.ai/developers
created: '2026-11-20'
description: OutreachGenie is a LinkedIn outreach automation platform that helps teams automate connection requests, follow‑ups and messaging. It offers a free forever tier with 80 outreach actions per month and 500 new prospects weekly, while the Pro plan adds AI‑enhanced features, higher limits and campaign history. The product is built by LeanOrchestr, an automation company based in Nabeul, Tunisia, and is not affiliated with LinkedIn.
image: https://www.outreachgenie.ai/opengraph-image
json_schemas:
- name: Campaign
  property_count: 23
  slug: outreachgenie-ai-campaign
- name: LinkedInProfileDataInput
  property_count: 21
  slug: outreachgenie-ai-linked-in-profile-data-input
- name: RuntimeCampaignCreate
  property_count: 24
  slug: outreachgenie-ai-runtime-campaign-create
- name: RuntimeLinkedInRealtimeMessageEvent
  property_count: 16
  slug: outreachgenie-ai-runtime-linked-in-realtime-message-event
- name: StepResult
  property_count: 12
  slug: outreachgenie-ai-step-result
- name: WatchedSearch
  property_count: 16
  slug: outreachgenie-ai-watched-search
jsonld:
- class_count: 120
  name: Outreachgenie Ai Context
  property_count: 341
  slug: outreachgenie-ai-context
layout: provider
modified: '2026-11-20'
name: OutreachGenie
nav: Providers
network: true
overview: 'OutreachGenie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Content API, Integration API, Profile Tracker API, and 2 more. Tagged areas include Company, Automation, LinkedIn, Outreach, and Artificial Intelligence.


  The OutreachGenie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OutreachGenie''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: OutreachGenie Plans Pricing
  plan_count: 3
  slug: outreachgenie-ai-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: OutreachGenie API Rules
  rule_count: 52
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 8
  slug: outreachgenie-ai-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 48.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.87
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.0
    developer_ergonomics: 43.6
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - tunisia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: OutreachGenie Authentication
  slug: outreachgenie-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OutreachGenie Domain Security
  slug: outreachgenie-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: outreachgenie-ai-create-and-activate-campaign
  slug: outreachgenie-ai-create-and-activate-campaign
  url: https://artifacts.apis.io/outreachgenie-ai/skills/outreachgenie-ai-create-and-activate-campaign.md
- name: outreachgenie-ai-profile-tracker-claim-evaluate-result
  slug: outreachgenie-ai-profile-tracker-claim-evaluate-result
  url: https://artifacts.apis.io/outreachgenie-ai/skills/outreachgenie-ai-profile-tracker-claim-evaluate-result.md
slug: outreachgenie-ai
tags:
- Company
- Automation
- LinkedIn
- Outreach
- Artificial Intelligence
website: https://outreachgenie.ai/
---
