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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Imgflip Agentic Access
  operation_count: 7
  slug: imgflip-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.imgflip.com
  baseurl_source: declared
  conformant_ops: 1
  description: Meme template retrieval and captioning operations
  name: Imgflip Memes API
  slug: imgflip-memes-api
artifact_total: 19
collections:
- collection_type: open
  name: Imgflip Meme Generator AI API
  slug: open-imgflip-ai-api
- collection_type: open
  name: Imgflip Meme Generator AI Memes API
  slug: open-imgflip-memes-api
- collection_type: open
  name: Imgflip Meme Generator AI Premium API
  slug: open-imgflip-premium-api
common:
- group: operate
  href: https://artifacts.apis.io/imgflip/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/imgflip/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.imgflip.com/
- group: agent
  href: https://artifacts.apis.io/imgflip/agentic-access/imgflip-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imgflip-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/imgflip/security/imgflip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgflip-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imgflip.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://imgflip.com/contact
- group: start
  title: ''
  type: Login
  url: https://imgflip.com/login
- group: start
  title: ''
  type: Signup
  url: https://imgflip.com/signup
- group: commercial
  title: ''
  type: Plans
  url: https://imgflip.com/api
- group: commercial
  href: https://artifacts.apis.io/imgflip/terms/imgflip-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imgflip-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imgflip/eligibility/imgflip-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imgflip-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/imgflip/ai-preferences/imgflip-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/imgflip-ai-preferences.yml
created: '2026-06-13'
description: Imgflip is a meme generator platform providing a REST API for captioning popular meme templates, searching over one million meme formats, auto-generating memes from text input, and creating original AI-powered meme images. Free endpoints cover getting popular templates and captioning images; premium endpoints unlock GIF captioning, meme search, automeme, and AI meme generation.
examples:
- key_count: 2
  name: Ai Meme Response
  slug: ai-meme-response
- key_count: 7
  name: Caption Image Request
  slug: caption-image-request
- key_count: 2
  name: Caption Image Response
  slug: caption-image-response
- key_count: 2
  name: Get Memes Response
  slug: get-memes-response
- key_count: 2
  name: Search Memes Response
  slug: search-memes-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/imgflip.png
json_schemas:
- name: AiMemeResponse
  property_count: 2
  slug: ai-meme-response
- name: CaptionResponse
  property_count: 2
  slug: caption-response
- name: MemeTemplate
  property_count: 7
  slug: meme-template
- name: TextBox
  property_count: 7
  slug: text-box
layout: provider
modified: '2026-06-13'
name: Imgflip
nav: Providers
network: true
overview: 'Imgflip publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Memes API. Tagged areas include Memes, Image, GIFs, Entertainment, and Artificial Intelligence.


  The Imgflip catalog on APIs.io includes 1 Spectral governance ruleset.


  Imgflip''s developer surface includes signup flow and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 24
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Imgflip — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: imgflip-jsonschema-spectral-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 17.9
      score: 5.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.78
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.3
    catalog_earned_first_party: 0.0
    catalog_gap: 72.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 49.3
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 25.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/imgflip/imgflip-2026-06-20T183250.png
security:
- kind: domain-security
  name: Imgflip Domain Security
  slug: imgflip-domain-security
  summary_line: TLSv1.3 · DMARC
slug: imgflip
tags:
- Memes
- Image
- GIFs
- Entertainment
- Artificial Intelligence
- Image Generation
website: https://www.imgflip.com/
---
