---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for character management, digital twin creation, conversation rooms, text and audio replies, media generation, profile extraction, voices, and face similarity services.
  name: OhAPI
  slug: ohapi
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/oh-xyz/rules/oh-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/oh-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/oh-xyz/vocabulary/oh-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oh-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oh-xyz/conformance/oh-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oh-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oh-xyz/llms/oh-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oh-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/oh-xyz/well-known/oh-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oh-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/oh-xyz/hosts/oh-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oh-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/oh-xyz/vendors/oh-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oh-xyz-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://api.oh.xyz/playground
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.skmtc.dev/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/oh-xyz/security/oh-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oh-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.oh.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://skmtc.dev/oh/apis/ohapi-documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.oh.xyz/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://api.oh.xyz/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.oh.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.oh.xyz/privacy
- group: auth
  title: ''
  type: Authentication
  url: https://api.oh.xyz/auth
created: '2026-12-07'
description: OhAPI provides a full‑stack adult‑focused multimodal AI API for platforms, offering uncensored text, voice, image, video, live cam interactions and licensed creator Digital Twins. It includes built‑in moderation, payment‑processor compliance, and scalable production infrastructure, enabling rapid integration for adult and creator services.
image: https://api.oh.xyz/og-image.jpg
layout: provider
modified: '2026-12-07'
name: OhAPI
nav: Providers
network: true
overview: 'OhAPI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Adult AI, Multi-Modal, Creator Platforms, and NSFW.


  The OhAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  OhAPI''s developer surface includes sandbox, getting-started guide, documentation, pricing, authentication, and 12 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: OhAPI API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: oh-xyz-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    base: 25.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.18
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OhAPI Domain Security
  slug: oh-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oh-xyz
tags:
- Company
- Adult AI
- Multi-Modal
- Creator Platforms
- NSFW
website: https://api.oh.xyz
---
