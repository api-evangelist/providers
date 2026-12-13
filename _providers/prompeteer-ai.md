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
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Mantar Agentic Access
  operation_count: 8
  slug: prompeteer-ai-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 2
apis:
- baseURL: https://prompeteer.ai/api/mcp/api-keys
  baseurl_source: declared
  description: The Ai Visibility API from Mantar — 1 operation(s) for ai visibility.
  name: Mantar Ai Visibility API
  slug: prompeteer-ai-ai-visibility-api
- baseURL: https://prompeteer.ai/api/mcp/api-keys
  baseurl_source: declared
  description: The Beacon Site check API from Mantar — 2 operation(s) for beacon site check.
  name: Mantar Beacon Site check API
  slug: prompeteer-ai-beacon-site-check-api
- baseURL: https://prompeteer.ai/api/mcp/api-keys
  baseurl_source: declared
  description: The Enhance API from Mantar — 1 operation(s) for enhance.
  name: Mantar Enhance API
  slug: prompeteer-ai-enhance-api
- baseURL: https://prompeteer.ai/api/mcp/api-keys
  baseurl_source: declared
  description: The Generate API from Mantar — 1 operation(s) for generate.
  name: Mantar Generate API
  slug: prompeteer-ai-generate-api
- baseURL: https://prompeteer.ai/api/mcp/api-keys
  baseurl_source: declared
  description: The Health API from Mantar — 1 operation(s) for health.
  name: Mantar Health API
  slug: prompeteer-ai-health-api
- baseURL: https://prompeteer.ai/api/mcp/api-keys
  baseurl_source: declared
  description: The Score API from Mantar — 1 operation(s) for score.
  name: Mantar Score API
  slug: prompeteer-ai-score-api
- baseURL: https://prompeteer.ai/api/mcp/api-keys
  baseurl_source: declared
  description: The Plants API from Mantar, for plants.
  name: Mantar Plants API
  slug: prompeteer-ai-plants-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/prompeteer-ai/agentic-access/prompeteer-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prompeteer-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/prompeteer-ai/plans/prompeteer-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prompeteer-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prompeteer-ai/rules/prompeteer-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/prompeteer-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/prompeteer-ai/json-ld/prompeteer-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prompeteer-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/prompeteer-ai/vocabulary/prompeteer-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prompeteer-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prompeteer-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prompeteer-ai/data-model/prompeteer-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prompeteer-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/prompeteer-ai/errors/prompeteer-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prompeteer-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prompeteer-ai/conformance/prompeteer-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prompeteer-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prompeteer-ai/llms/prompeteer-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prompeteer-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/prompeteer-ai/well-known/prompeteer-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prompeteer-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/prompeteer-ai/hosts/prompeteer-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prompeteer-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/prompeteer-ai/packages/prompeteer-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/prompeteer-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/prompeteer-ai/packages/prompeteer-ai-packages.yml
  title: ''
  type: Packages
  url: packages/prompeteer-ai-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://prompeteer.ai/register
- group: commercial
  title: ''
  type: Pricing
  url: https://prompeteer.ai/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://prompeteer.ai/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prompeteer
- group: auth
  href: https://artifacts.apis.io/prompeteer-ai/authentication/prompeteer-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prompeteer-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prompeteer-ai/security/prompeteer-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prompeteer-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prompeteer.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://prompeteer.ai/company
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prompeteer.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prompeteer.ai/terms
created: '2026-11-21'
description: Mantar is an AI-native company headquartered in Los Angeles, California, building AI agents, search visibility, and workflow tools for businesses of all sizes. It offers products like Beacon, Teammates, Prompeteer, and Pharos to improve AI outcomes, reduce token costs, and provide AI spend analytics. The company leverages 25 years of software experience from major tech firms to deliver scalable, agentic solutions for solo founders to large enterprises.
image: https://prompeteer.ai/social/share-card-home-v6.jpg
json_schemas:
- name: EnhanceResponse
  property_count: 3
  slug: prompeteer-ai-enhance-response
- name: GenerateRequest
  property_count: 7
  slug: prompeteer-ai-generate-request
- name: GenerateResponse
  property_count: 13
  slug: prompeteer-ai-generate-response
- name: HealthResponse
  property_count: 4
  slug: prompeteer-ai-health-response
- name: NewPlant
  property_count: 3
  slug: prompeteer-ai-new-plant
- name: Plant
  property_count: 2
  slug: prompeteer-ai-plant
- name: ScoreRequest
  property_count: 2
  slug: prompeteer-ai-score-request
- name: ScoreResponse
  property_count: 6
  slug: prompeteer-ai-score-response
jsonld:
- class_count: 15
  name: Prompeteer Ai Context
  property_count: 87
  slug: prompeteer-ai-context
layout: provider
modified: '2026-11-21'
name: Mantar
nav: Providers
network: true
overview: 'Mantar publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Ai Visibility API, Beacon Site check API, Enhance API, and 4 more. Tagged areas include Artificial Intelligence, Software-as-a-Service, Productivity, Automation, and Business.


  The Mantar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mantar''s developer surface includes signup flow, pricing, API reference, authentication, documentation, and 19 more developer resources.'
plans:
- name: Mantar Plans Pricing
  plan_count: 3
  slug: prompeteer-ai-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Mantar API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 4
    warn: 1
  slug: prompeteer-ai-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.01
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 36.6
    discoverability: 83.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 85.7
      derived: 1
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mantar Authentication
  slug: prompeteer-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Mantar Domain Security
  slug: prompeteer-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: prompeteer-ai-prompt-workflow
  slug: prompeteer-ai-prompt-workflow
slug: prompeteer-ai
tags:
- Artificial Intelligence
- Software-as-a-Service
- Productivity
- Automation
- Business
website: https://prompeteer.ai/
---
