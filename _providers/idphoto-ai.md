---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: idphoto-ai Agentic Access
  operation_count: 34
  slug: idphoto-ai-agentic-access
  summary_line: 34 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api-us.idphotoapp.com
  baseurl_source: declared
  description: The ID Photo API V1 API from idphoto-ai — 5 operation(s) for id photo api v1.
  name: idphoto-ai ID Photo API V1 API
  phrasing_intents:
  - id: get_signed_url_v1_getSignedUrl_post
    intent: Get a signed upload URL for an ID photo
    question: How do I get a signed URL to upload an ID photo for a given spec?
  - id: make_id_photo_watermark_with_key_v1_getIdPhotoWatermark__tempAuthKey__post
    intent: Watermark an uploaded ID photo
    question: How do I add a watermark to an ID photo I already uploaded?
  - id: get_full_photo_no_bg_v1_getFullPhotoNoBg_post
    intent: Get an ID photo with no background
    question: Can I download an ID photo with the background removed?
  - id: getIdPhotoNoWatermark_v1_getIdPhotoNoWatermark_post
    intent: Get an ID photo without the watermark
    question: How do I get an ID photo without the watermark overlay?
  - id: remake_v1_remake_post
    intent: Remake an ID photo from a new image
    question: How do I remake an ID photo using a different image?
  phrasing_ops: 5
  slug: idphoto-ai-id-photo-api-v1-api
- baseURL: https://api-us.idphotoapp.com
  baseurl_source: declared
  description: The ID Photo API V2 API from idphoto-ai — 25 operation(s) for id photo api v2.
  name: idphoto-ai ID Photo API V2 API
  phrasing_intents:
  - id: do_health_check_v2_health_get
    intent: Check the service health
    question: Is the ID photo service up and responding?
  - id: make_id_photo_v2_make_id_photo_post
    intent: Make an ID photo from a base64 image
    question: How do I generate a driver's license photo from a selfie?
  - id: make_id_photo_v2_makeIdPhoto_post
    intent: Generate an ID photo (legacy endpoint)
    question: Is there an older endpoint that still makes ID photos from base64?
  - id: make_id_photo_watermark_v2_makeIdPhotoWatermark_post
    intent: Generate an ID photo with a watermark
    question: How do I add a watermark to a generated ID photo?
  - id: get_id_photo_no_watermark_v2_getIdPhotoNoWatermark_post
    intent: Get an ID photo without a watermark
    question: Can I download an ID photo without the watermark?
  - id: get_signed_url_v2_getSignedUrl_post
    intent: Get a signed URL for an ID photo
    question: How do I get a temporary link to download an ID photo?
  - id: make_id_photo_watermark_with_key_v2_getIdPhotoWatermark__tempAuthKey__post
    intent: Upload a watermark photo with a temporary key
    question: Can I upload a watermark photo using a temporary authorization key?
  - id: remake_v2_remake_post
    intent: Remake an ID photo from a base64 image
    question: How do I recreate an ID photo from a new image?
  phrasing_ops: 25
  slug: idphoto-ai-id-photo-api-v2-api
- baseURL: https://api-us.idphotoapp.com
  baseurl_source: declared
  description: The misc API from idphoto-ai — 4 operation(s) for misc.
  name: idphoto-ai Misc API
  phrasing_intents:
  - id: do_health_check_misc_health_get
    intent: Check the service is up
    question: Is the service up right now?
  - id: version_check_misc_versionSsss_get
    intent: Check the service version
    question: Which version of the service is running?
  - id: region_check_misc_region_get
    intent: Check the server region
    question: Which region is the service deployed in?
  - id: query_daily_usage_misc_dailyUsage_post
    intent: Query daily usage for a date range
    question: How many requests did I make each day over a date range?
  phrasing_ops: 4
  slug: idphoto-ai-misc-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/idphoto-ai/agentic-access/idphoto-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/idphoto-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/idphoto-ai/plans/idphoto-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/idphoto-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/idphoto-ai/rules/idphoto-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/idphoto-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/idphoto-ai/json-ld/idphoto-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/idphoto-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/idphoto-ai/vocabulary/idphoto-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/idphoto-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/idphoto-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/idphoto-ai/data-model/idphoto-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/idphoto-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/idphoto-ai/errors/idphoto-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/idphoto-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/idphoto-ai/conformance/idphoto-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/idphoto-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/idphoto-ai/llms/idphoto-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/idphoto-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/idphoto-ai/hosts/idphoto-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/idphoto-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/idphoto-ai/vendors/idphoto-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/idphoto-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://idphoto.ai/blog/automate-employee-badge-photos-for-hr-onboarding.html
- group: auth
  href: https://artifacts.apis.io/idphoto-ai/security/idphoto-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idphoto-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://idphoto.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.idphoto.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://idphoto.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://idphoto.ai/docs/api-reference/passport-photo-api.html
- group: commercial
  title: ''
  type: Pricing
  url: https://idphoto.ai/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://idphoto.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://idphoto.ai/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://idphoto.ai/blog/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.idphoto.ai/
- group: commercial
  href: https://artifacts.apis.io/idphoto-ai/terms/idphoto-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/idphoto-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/idphoto-ai/privacy/idphoto-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/idphoto-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/idphoto-ai/eligibility/idphoto-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/idphoto-ai-eligibility.yml
created: '2026-10-30'
description: IDPhoto.ai provides an AI-powered API that generates passport, visa, and other identity document photos from a single portrait image. The service automatically removes backgrounds, crops to the exact specifications of over 300 photo standards across more than 200 countries, and performs quality checks to ensure compliance. Designed for integration into mobile apps, kiosks, travel platforms, and any system needing fast, accurate ID-photo processing, with pricing starting at $0.20 per photo.
image: https://idphoto.ai/imgs/og-image.png
json_schemas:
- name: AIEditIn
  property_count: 5
  slug: idphoto-ai-aiedit-in
- name: IdPhotoForSignedUrl
  property_count: 7
  slug: idphoto-ai-id-photo-for-signed-url
- name: IdPhotoIn
  property_count: 15
  slug: idphoto-ai-id-photo-in
- name: IdPhotoOut
  property_count: 20
  slug: idphoto-ai-id-photo-out
- name: PhotoEnhanceIn
  property_count: 7
  slug: idphoto-ai-photo-enhance-in
- name: QueryDailyUsageIn
  property_count: 4
  slug: idphoto-ai-query-daily-usage-in
- name: ReMakePhotoIn
  property_count: 8
  slug: idphoto-ai-re-make-photo-in
jsonld:
- class_count: 40
  name: Idphoto Ai Context
  property_count: 86
  slug: idphoto-ai-context
layout: provider
modified: '2026-10-30'
name: idphoto-ai
nav: Providers
network: true
overview: 'idphoto-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: ID Photo API V1 API, ID Photo API V2 API, and Misc API. Tagged areas include Artificial Intelligence, Photos, Identity, Passport, and Visa.


  The idphoto-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  idphoto-ai''s developer surface includes getting-started guide, documentation, API reference, pricing, engineering blog, signup flow, and 20 more developer resources.'
plans:
- name: idphoto-ai Plans Pricing
  plan_count: 1
  slug: idphoto-ai-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: idphoto-ai Rate Limits
  slug: idphoto-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: idphoto-ai API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: idphoto-ai-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.89
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 45.8
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/idphoto-ai/idphoto-ai-2026-11-03T133633.png
security:
- kind: authentication
  name: idphoto-ai Authentication
  slug: idphoto-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: idphoto-ai Domain Security
  slug: idphoto-ai-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: make-id-photo
  slug: idphoto-ai-make-id-photo
  url: https://artifacts.apis.io/idphoto-ai/skills/idphoto-ai-make-id-photo.md
slug: idphoto-ai
tags:
- Artificial Intelligence
- Photos
- Identity
- Passport
- Visa
- Image Processing
website: https://idphoto.ai/
---
