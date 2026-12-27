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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Google Vids provides AI‑powered video creation within Google Workspace, but currently offers no public developer REST API.
  name: Google Vids API
  slug: google-vids-api
- description: Google Vids API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: Google Vids API
  slug: vids-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/vids/rules/vids-rules.yml
  title: ''
  type: Spectral
  url: rules/vids-rules.yml
- group: design
  href: https://artifacts.apis.io/vids/json-ld/vids-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vids-context.jsonld
- group: design
  href: https://artifacts.apis.io/vids/vocabulary/vids-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vids-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vids/data-model/vids-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vids-data-model.yml
- group: design
  href: https://artifacts.apis.io/vids/conformance/vids-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vids-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/vids/plans/vids-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vids-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/vids/cli/vids-cli.yml
  title: ''
  type: CLI
  url: cli/vids-cli.yml
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: agent
  href: https://artifacts.apis.io/vids/llms/vids-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vids-llms.txt
- group: agent
  href: https://artifacts.apis.io/vids/well-known/vids-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vids-well-known.yml
- group: other
  href: https://artifacts.apis.io/vids/hosts/vids-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vids-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/
- group: auth
  title: ''
  type: Security
  url: https://workspace.google.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://cloud.google.com/press/
- group: start
  title: ''
  type: Login
  url: https://photos.google.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.home.google.com/matter/checklist
- group: auth
  href: https://artifacts.apis.io/vids/security/vids-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vids-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vids/security/vids-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vids-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/googleworkspace
- group: company
  title: ''
  type: Website
  url: https://workspace.google.com/products/vids/
- group: docs
  title: ''
  type: Documentation
  url: https://support.google.com/vids
- group: commercial
  title: ''
  type: Pricing
  url: https://workspace.google.com/pricing.html
- group: start
  title: ''
  type: Signup
  url: https://workspace.google.com/products/vids/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.google.com/vids
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.google.com/a/users/answer/9282720
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://workspace.google.com/blog/
coverage:
  checked: '2026-12-12'
  detail: Provider documentation pages are JavaScript‑rendered, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://developers.google.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-11'
description: Google Vids is an AI-powered video creation and editing application in Google Workspace that enables business users to produce professional videos without design expertise by combining Gemini-assisted outlining, Veo 3 generative video clips, AI avatars, recording studio capabilities, and a royalty-free stock media library. Vids is available on Business and Enterprise Workspace plans as well as Google AI Pro and Ultra consumer plans, with collaboration handled through standard Workspace sharing controls. There is no public developer REST API for Google Vids at this time; this index tracks the product as a documentation-only reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vids.png
json_schemas:
- name: GetUserinfoResponse
  property_count: 6
  slug: vids-get-userinfo-response
- name: PostTokenResponse
  property_count: 1
  slug: vids-post-token-response
- name: PostV1BetaModelsGemini35FlashGeneratecontentRequest
  property_count: 1
  slug: vids-post-v1-beta-models-gemini35-flash-generatecontent-request
jsonld:
- class_count: 3
  name: Vids Context
  property_count: 8
  slug: vids-context
layout: provider
modified: '2026-11-11'
name: Google Vids
nav: Providers
network: true
overview: 'Google Vids is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video Creation, AI Video, Google Workspace, Generative AI, and Collaboration.


  The Google Vids catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Google Vids'' developer surface includes CLI, sandbox, support, getting-started guide, documentation, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Google Vids Plans Pricing
  plan_count: 3
  slug: vids-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Google Vids API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: vids-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 17.9
      score: 30.9
      weight: 0.15
    base: 36.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.28
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 38.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vids/vids-2026-06-20T201024.png
security:
- kind: domain-security
  name: Google Vids Domain Security
  slug: vids-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Vids Vulnerability Disclosure
  slug: vids-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vids
tags:
- Video Creation
- AI Video
- Google Workspace
- Generative AI
- Collaboration
- Productivity
- Video Editing
website: https://workspace.google.com/products/vids/
---
