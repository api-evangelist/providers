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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tastelabs.com
  baseurl_source: declared
  description: The health API from Taste — 2 operation(s) for health.
  name: Taste Health API
  slug: taste-health-api
- baseURL: https://api.tastelabs.com
  baseurl_source: declared
  description: The Prompt Enhancement API from Taste — 2 operation(s) for prompt enhancement.
  name: Taste Prompt Enhancement API
  slug: taste-prompt-enhancement-api
- baseURL: https://api.tastelabs.com
  baseurl_source: declared
  description: The Taste Engine API API from Taste — 1 operation(s) for taste engine api.
  name: Taste Engine API
  slug: taste-taste-engine-api-api
artifact_total: 10
collections:
- collection_type: open
  name: Taste Engine health API
  slug: open-taste-health-api
- collection_type: open
  name: Taste Engine health Prompt Enhancement API
  slug: open-taste-prompt-enhancement-api
- collection_type: open
  name: Taste Engine health Taste Engine API API
  slug: open-taste-taste-engine-api-api
common:
- group: other
  href: https://artifacts.apis.io/taste/overlays/taste-taste-engine-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/taste-taste-engine-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/taste/security/taste-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taste-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tastelabs.com/
- group: company
  title: ''
  type: Blog
  url: https://tastelabs.com/blog
- group: auth
  href: https://artifacts.apis.io/taste/authentication/taste-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taste-authentication.yml
- group: design
  href: https://artifacts.apis.io/taste/errors/taste-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taste-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taste/conventions/taste-conventions.yml
  title: ''
  type: Conventions
  url: conventions/taste-conventions.yml
- group: design
  href: https://artifacts.apis.io/taste/data-model/taste-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taste-data-model.yml
- group: agent
  href: https://artifacts.apis.io/taste/mcp/taste-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/taste-mcp.yml
- group: agent
  href: https://artifacts.apis.io/taste/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/taste/llms/taste-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taste-llms.txt
- group: design
  href: https://artifacts.apis.io/taste/conformance/taste-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taste-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taste/well-known/taste-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taste-well-known.yml
- group: design
  href: https://artifacts.apis.io/taste/lifecycle/taste-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/taste-lifecycle.yml
created: '2026-07-17'
description: Taste Labs is a San Francisco research lab and infrastructure company building "the taste layer for AI" — decoding subjective design domains to end AI slop. Its Taste Engine API extracts brand and design guidelines from a reference site or a prior submission and enhances website and slide-deck prompts so AI generation stays on-brand, returning an enhanced prompt plus structured brand context and reasoning. The company is backed by CRV and Amplify Partners and runs the TasteMakers community program. This profile was enriched from the provider's live public surface, including the Taste Engine API OpenAPI.
image: https://cdn.prod.website-files.com/6a1d5baf94efef5f7c435fc3/6a306ae79b1ce1b28e27e16b_taste_Logo.png
layout: provider
modified: '2026-09-16'
name: Taste
nav: Providers
network: true
overview: 'Taste publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, Prompt Enhancement API, and Engine API. Tagged areas include Company, Artificial Intelligence, Design, Machine Learning, and Developer Tools.


  The Taste catalog on APIs.io includes 1 Spectral governance ruleset.


  Taste''s developer surface includes engineering blog, authentication, and 12 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Taste API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: taste-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.34
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 51.1
    developer_ergonomics: 15.7
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 24.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/taste/taste-2026-09-02T162559.png
security:
- kind: authentication
  name: Taste Authentication
  slug: taste-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Taste Domain Security
  slug: taste-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Enhance a design prompt with brand guidelines
  slug: taste-enhance-design-prompt
  url: https://artifacts.apis.io/taste/skills/taste-enhance-design-prompt.md
slug: taste
tags:
- Company
- Artificial Intelligence
- Design
- Machine Learning
- Developer Tools
- Prompt Engineering
- Content Generation
website: https://tastelabs.com/
---
