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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API at https://api.meshy.ai for Text-to-3D (v2 with preview + refine workflow), Image-to-3D, Multi Image-to-3D, Remesh, Rigging, Animation, Retexture, Text-to-Image, Image-to-Image, Multi-Color P
  name: Meshy API
  slug: platform
- baseURL: https://api.meshy.ai/openapi/v2
  baseurl_source: declared
  description: The Image to 3D API from Meshy — 3 operation(s) for image to 3d.
  name: Meshy Image to 3D API
  slug: meshy-image-to-3d-api
- baseURL: https://api.meshy.ai/openapi/v2
  baseurl_source: declared
  description: The Text to 3D API from Meshy — 3 operation(s) for text to 3d.
  name: Meshy Text to 3D API
  slug: meshy-text-to-3d-api
artifact_total: 11
collections:
- collection_type: open
  name: Meshy Image to 3D API
  slug: open-meshy-image-to-3d-api
- collection_type: open
  name: Meshy Text to 3D API
  slug: open-meshy-text-to-3d-api
common:
- group: auth
  href: https://artifacts.apis.io/meshy/security/meshy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meshy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meshy/security/meshy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meshy-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meshy-dev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meshyai
- group: company
  title: ''
  type: Website
  url: https://www.meshy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.meshy.ai/
- group: commercial
  href: https://artifacts.apis.io/meshy/plans/meshy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meshy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/meshy/rate-limits/meshy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meshy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/meshy/finops/meshy-finops.yml
  title: ''
  type: FinOps
  url: finops/meshy-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.meshy.ai/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.meshy.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.meshy.ai/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meshy-dev/meshy-3d-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meshy-dev/meshy-dsh
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meshy-dev/meshy-antigravity-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meshy-dev/meshy-dcc-core
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meshy-dev/meshy-connectors
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meshy-dev/meshy-openclaw
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.meshy.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.meshy.ai/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://meshy.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://meshy.ai/.well-known/skills/index.json
created: '2026-05-08'
description: Meshy is an AI 3D model generation platform offering Text-to-3D, Image-to-3D, Multi Image-to-3D, Remesh, Rigging, Animation, Retexture, Text-to-Image, Image-to-Image, Multi-Color Print, Analyze Printability, and Repair Printability APIs. The Meshy REST API is at https://api.meshy.ai with bearer token authentication.
finops:
- has_sources: true
  method: generated
  name: Meshy Finops
  primary_unit: ''
  service_category: AI
  slug: meshy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meshy.png
layout: provider
modified: '2026-05-08'
name: Meshy
nav: Providers
network: true
overview: 'Meshy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Image to 3D API, Text to 3D API, and 1 more. Tagged areas include Artificial Intelligence, 3D, Generation, Texturing, and Animation.


  The Meshy catalog on APIs.io includes 1 Spectral governance ruleset.


  Meshy''s developer surface includes documentation, engineering blog, and 20 more developer resources.'
plans:
- name: Meshy Plans Pricing
  plan_count: 4
  slug: meshy-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 7
  name: Meshy Rate Limits
  slug: meshy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Meshy API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: meshy-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.13
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 32.1
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/meshy/meshy-2026-06-20T185245.png
security:
- kind: domain-security
  name: Meshy Domain Security
  slug: meshy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Meshy Vulnerability Disclosure
  slug: meshy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: meshy
tags:
- Artificial Intelligence
- 3D
- Generation
- Texturing
- Animation
- Rigging
- Printing
website: https://www.meshy.ai/
---
