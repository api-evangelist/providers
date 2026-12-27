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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Audio tools API providing free and paid endpoints for audio processing.
  name: Audo API
  slug: audo-api
- baseURL: https://audo.ai
  baseurl_source: declared
  conformant_ops: 0
  description: 'Audio tools for people and agents: remove noise, enhance voices, transcribe, align a script, cut, remove silence, set loudness, convert, join, swap a video''s audio, change speed and pitch, reverse, mu'
  name: Audo API API
  slug: audo-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/audo-ai/rules/audo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/audo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/audo-ai/vocabulary/audo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/audo-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/audo-ai/conventions/audo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/audo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/audo-ai/conventions/audo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/audo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/audo-ai/conformance/audo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audo-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/audo-ai/vendors/audo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audo-ai-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/audo-ai/plans/audo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/audo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/audo-ai/errors/audo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/audo-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/audo-ai/llms/audo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/audo-ai/well-known/audo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/audo-ai/hosts/audo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audo-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audo.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://audo.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audo.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/audo-ai
- group: company
  title: ''
  type: Blog
  url: https://audo.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.audo.ai/
- group: auth
  href: https://artifacts.apis.io/audo-ai/security/audo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://audo.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://audo.ai/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://audo.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://audo.ai/developers
- group: commercial
  href: https://artifacts.apis.io/audo-ai/terms/audo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/audo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/audo-ai/privacy/audo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/audo-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/audo-ai/eligibility/audo-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/audo-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/audo-ai/data-license/audo-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/audo-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/audo-ai/audo-mcp
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://audo.ai/mcp
  - status: 403
    url: https://app.audo.ai/mcp
  - status: 200
    url: https://audo.ai/
  reason: partner-login
  state: gated
created: '2026-11-02'
description: Audo provides AI-powered audio and video enhancement tools, offering noise removal, echo reduction, voice recording, screen recording, transcription, and various editing features. The platform processes over 10 million files since 2021 and offers a free tier with limited usage, as well as pay‑as‑you‑go pricing for higher volumes. It targets developers via an API for integration into apps, as well as end‑users through a web interface. Audo emphasizes privacy, deleting uploaded files after processing, and supports a wide range of audio and video formats up to 10 GB.
image: https://audo.ai/opengraph-image-12o0cb?a196f0b233256eeb
layout: provider
modified: '2026-11-02'
name: Audo
nav: Providers
network: true
overview: 'Audo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Artificial Intelligence, Audio, Video, and Tools.


  The Audo catalog on APIs.io includes 1 Spectral governance ruleset.


  Audo''s developer surface includes support, engineering blog, getting-started guide, documentation, API reference, pricing, and 22 more developer resources.'
plans:
- name: Audo Plans Pricing
  plan_count: 6
  slug: audo-ai-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Audo API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: audo-ai-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.23
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 50.5
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/audo-ai/audo-ai-2026-12-08T193254.png
security:
- kind: domain-security
  name: Audo Domain Security
  slug: audo-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: audo-ai
tags:
- Company
- Artificial Intelligence
- Audio
- Video
- Tools
website: https://audo.ai/
---
