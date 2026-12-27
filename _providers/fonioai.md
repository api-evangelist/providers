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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.fonio.ai
  baseurl_source: declared
  description: Fonio.ai API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: Fonio.ai API
  slug: fonioai-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/fonioai/capabilities/fonioai-capability-edges.yml
  title: Fonio.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/fonioai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/fonioai/plans/fonioai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fonioai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fonioai/rules/fonioai-rules.yml
  title: ''
  type: Spectral
  url: rules/fonioai-rules.yml
- group: design
  href: https://artifacts.apis.io/fonioai/json-ld/fonioai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fonioai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fonioai/vocabulary/fonioai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fonioai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fonioai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fonioai/data-model/fonioai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fonioai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fonioai/changelog/fonioai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fonioai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/fonioai/authentication/fonioai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fonioai-authentication.yml
- group: design
  href: https://artifacts.apis.io/fonioai/conformance/fonioai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fonioai-conformance.yml
- group: other
  href: https://artifacts.apis.io/fonioai/hosts/fonioai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fonioai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fonioai/vendors/fonioai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fonioai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.fonio.ai/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fonio.ai/en/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fonio.ai/en/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.fonio.ai/en/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.fonio.ai/en/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://fonio.info/en/onboarding/partner-area
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/fonioai/security/fonioai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fonioai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fonio.ai/en/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fonio.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://www.fonio.ai/en/blog-tags/blog/
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://fonio.info/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Fonio.ai is a fintech software company founded in 2024 by Daniel Keinrath and Matthias Gruber, headquartered in Vienna, Austria. It provides financial technology solutions aimed at improving communications and responsiveness for businesses. The company is listed on the Forge private‑market platform, where investors can buy and sell its stock. Fonio.ai focuses on innovative fintech software services within the broader fintech sector.
image: https://www.fonio.ai/images/og-default.png
json_schemas:
- name: PostApiPublicV1OutboundCallRequest
  property_count: 4
  slug: fonioai-post-api-public-v1-outbound-call-request
jsonld:
- class_count: 1
  name: Fonioai Context
  property_count: 4
  slug: fonioai-context
layout: provider
modified: '2026-12-01'
name: Fonio.ai
nav: Providers
network: true
overview: 'Fonio.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Phone Assistant, AI WhatsApp Bot, AI Chatbot, Customer Service, and Appointment Scheduling.


  The Fonio.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fonio.ai''s developer surface includes changelog, authentication, signup flow, pricing, getting-started guide, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Fonio.ai Plans Pricing
  plan_count: 9
  slug: fonioai-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Fonio.ai API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: fonioai-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 34.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.66
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fonioai/fonioai-2026-12-08T210339.png
security:
- kind: authentication
  name: Fonio.ai Authentication
  slug: fonioai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Fonio.ai Domain Security
  slug: fonioai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fonioai
tags:
- AI Phone Assistant
- AI WhatsApp Bot
- AI Chatbot
- Customer Service
- Appointment Scheduling
- AI Email Assistant
website: https://www.fonio.ai/en/
---
