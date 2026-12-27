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
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: FaceSwapAI Agentic Access
  operation_count: 9
  slug: faceswapai-com-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://faceswapai.com
  baseurl_source: declared
  description: Submit and poll face-swap generation tasks.
  name: FaceSwapAI Face swap API
  slug: faceswapai-com-face-swap-api
- baseURL: https://faceswapai.com
  baseurl_source: declared
  description: List tasks owned by the authenticated account.
  name: FaceSwapAI Tasks API
  slug: faceswapai-com-tasks-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/faceswapai-com/capabilities/faceswapai-com-capability-edges.yml
  title: FaceSwapAI Business Capability Map
  type: CapabilityMap
  url: capabilities/faceswapai-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/faceswapai-com/agentic-access/faceswapai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/faceswapai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/faceswapai-com/plans/faceswapai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/faceswapai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/faceswapai-com/rules/faceswapai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/faceswapai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/faceswapai-com/json-ld/faceswapai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/faceswapai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/faceswapai-com/vocabulary/faceswapai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/faceswapai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/faceswapai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/faceswapai-com/data-model/faceswapai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/faceswapai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/faceswapai-com/conventions/faceswapai-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/faceswapai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/faceswapai-com/conventions/faceswapai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/faceswapai-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://faceswapai.com/.well-known/security-policy.txt
- group: design
  href: https://artifacts.apis.io/faceswapai-com/errors/faceswapai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/faceswapai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/faceswapai-com/conformance/faceswapai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/faceswapai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/faceswapai-com/llms/faceswapai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faceswapai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/faceswapai-com/well-known/faceswapai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/faceswapai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/faceswapai-com/well-known/faceswapai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faceswapai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/faceswapai-com/hosts/faceswapai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faceswapai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/faceswapai-com/vendors/faceswapai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faceswapai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://faceswapai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://faceswapai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://faceswapai.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://faceswapai.com/press
- group: docs
  title: ''
  type: APIReference
  url: https://faceswapai.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/faceswapai-com/authentication/faceswapai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/faceswapai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/faceswapai-com/security/faceswapai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/faceswapai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faceswapai-com/security/faceswapai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faceswapai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faceswapai.com/
created: '2026-12-02'
description: FaceSwapAI provides an AI-powered face swapping service that lets users exchange faces in photos, videos, and GIFs. The platform supports batch processing of up to ten faces per image and video clips up to ten minutes, delivering high‑definition results without watermarks. All uploaded media are automatically deleted after 24 hours to protect privacy. The service is accessible via a RESTful API documented with OpenAPI 3.1, enabling developers to integrate face swap capabilities into apps, social platforms, and creative tools.
image: https://faceswapai.com/banner.webp
json_schemas:
- name: TaskAccepted
  property_count: 4
  slug: faceswapai-com-task-accepted
- name: Task
  property_count: 7
  slug: faceswapai-com-task
jsonld:
- class_count: 4
  name: Faceswapai Com Context
  property_count: 13
  slug: faceswapai-com-context
layout: provider
modified: '2026-12-02'
name: FaceSwapAI
nav: Providers
network: true
overview: 'FaceSwapAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Face swap API and Tasks API. Tagged areas include Company, Artificial Intelligence, Face Swap, Image Processing, and Video Processing.


  The FaceSwapAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FaceSwapAI''s developer surface includes pricing, API reference, authentication, and 24 more developer resources.'
plans:
- name: FaceSwapAI Plans Pricing
  plan_count: 3
  slug: faceswapai-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: FaceSwapAI API Rules
  rule_count: 73
  severity_counts:
    error: 70
    hint: 0
    info: 2
    warn: 1
  slug: faceswapai-com-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 17.9
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.33
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.3
    developer_ergonomics: 20.3
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FaceSwapAI Authentication
  slug: faceswapai-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FaceSwapAI Domain Security
  slug: faceswapai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FaceSwapAI Vulnerability Disclosure
  slug: faceswapai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: faceswapai-com-image-face-swap
  slug: faceswapai-com-image-face-swap
  url: https://artifacts.apis.io/faceswapai-com/skills/faceswapai-com-image-face-swap.md
slug: faceswapai-com
tags:
- Company
- Artificial Intelligence
- Face Swap
- Image Processing
- Video Processing
website: https://faceswapai.com/
---
