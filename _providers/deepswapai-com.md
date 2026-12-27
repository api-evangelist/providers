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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: DeepSwapAI Agentic Access
  operation_count: 10
  slug: deepswapai-com-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- baseURL: https://deepswapai.com
  baseurl_source: declared
  description: One face to multiple photos, or multiple source faces to one target photo.
  name: DeepSwapAI Batch photo API
  slug: deepswapai-com-batch-photo-api
- baseURL: https://deepswapai.com
  baseurl_source: declared
  description: One face reference and one GIF or short MP4/WebM clip.
  name: DeepSwapAI GIF API
  slug: deepswapai-com-gif-api
- baseURL: https://deepswapai.com
  baseurl_source: declared
  description: Map up to ten replacement identities into one group photo.
  name: DeepSwapAI Group photo API
  slug: deepswapai-com-group-photo-api
- baseURL: https://deepswapai.com
  baseurl_source: declared
  description: One face reference and one target photo.
  name: DeepSwapAI Photo API
  slug: deepswapai-com-photo-api
- baseURL: https://deepswapai.com
  baseurl_source: declared
  description: One face reference and one MP4, MOV, or WebM target.
  name: DeepSwapAI Video API
  slug: deepswapai-com-video-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/deepswapai-com/capabilities/deepswapai-com-capability-edges.yml
  title: DeepSwapAI Business Capability Map
  type: CapabilityMap
  url: capabilities/deepswapai-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/deepswapai-com/agentic-access/deepswapai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deepswapai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/deepswapai-com/plans/deepswapai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deepswapai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/deepswapai-com/rules/deepswapai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/deepswapai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/deepswapai-com/json-ld/deepswapai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deepswapai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/deepswapai-com/vocabulary/deepswapai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deepswapai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/deepswapai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deepswapai-com/data-model/deepswapai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deepswapai-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://deepswapai.com/privacy
- group: design
  href: https://artifacts.apis.io/deepswapai-com/errors/deepswapai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deepswapai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deepswapai-com/conformance/deepswapai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deepswapai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deepswapai-com/llms/deepswapai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepswapai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/deepswapai-com/well-known/deepswapai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deepswapai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/deepswapai-com/well-known/deepswapai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deepswapai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/deepswapai-com/hosts/deepswapai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepswapai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/deepswapai-com/vendors/deepswapai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepswapai-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://deepswapai.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deepswapai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deepswapai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://deepswapai.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://deepswapai.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://deepswapai.com/face-swap-api
- group: auth
  href: https://artifacts.apis.io/deepswapai-com/authentication/deepswapai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepswapai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/deepswapai-com/security/deepswapai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deepswapai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deepswapai-com/security/deepswapai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepswapai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deepswapai.com/
created: '2026-12-02'
description: DeepSwapAI provides a browser‑based AI face‑swap service that lets users transform faces in photos, batches of images, group photos, videos and GIFs. The platform offers one‑time credits, watermark‑free outputs, and guarantees media deletion within 24 hours. It emphasizes responsible synthetic media use, offering clear attribution, privacy controls, and a pricing model based on credits. The service is operated by Hong Kong Deepswap Company Limited and is separate from other similarly named domains.
image: https://deepswapai.com/assets/og-card.jpg
json_schemas:
- name: TaskAccepted
  property_count: 5
  slug: deepswapai-com-task-accepted
- name: Task
  property_count: 9
  slug: deepswapai-com-task
jsonld:
- class_count: 5
  name: Deepswapai Com Context
  property_count: 21
  slug: deepswapai-com-context
layout: provider
modified: '2026-12-02'
name: DeepSwapAI
nav: Providers
network: true
overview: 'DeepSwapAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Batch photo API, GIF API, Group photo API, and 2 more. Tagged areas include Artificial Intelligence, Face Swap, Image Processing, Synthetic Media, and Deep Learning.


  The DeepSwapAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DeepSwapAI''s developer surface includes pricing, documentation, API reference, authentication, and 22 more developer resources.'
plans:
- name: DeepSwapAI Plans Pricing
  plan_count: 3
  slug: deepswapai-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: DeepSwapAI API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: deepswapai-com-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 17.9
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 29.7
    discoverability: 91.1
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
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DeepSwapAI Authentication
  slug: deepswapai-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DeepSwapAI Domain Security
  slug: deepswapai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DeepSwapAI Vulnerability Disclosure
  slug: deepswapai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: deepswapai-com-batch-photo-face-swap
  slug: deepswapai-com-batch-photo-face-swap
  url: https://artifacts.apis.io/deepswapai-com/skills/deepswapai-com-batch-photo-face-swap.md
- name: deepswapai-com-gif-face-swap
  slug: deepswapai-com-gif-face-swap
  url: https://artifacts.apis.io/deepswapai-com/skills/deepswapai-com-gif-face-swap.md
- name: deepswapai-com-photo-face-swap
  slug: deepswapai-com-photo-face-swap
  url: https://artifacts.apis.io/deepswapai-com/skills/deepswapai-com-photo-face-swap.md
- name: deepswapai-com-video-face-swap
  slug: deepswapai-com-video-face-swap
  url: https://artifacts.apis.io/deepswapai-com/skills/deepswapai-com-video-face-swap.md
slug: deepswapai-com
tags:
- Artificial Intelligence
- Face Swap
- Image Processing
- Synthetic Media
- Deep Learning
website: https://deepswapai.com/
---
