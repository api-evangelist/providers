---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Kairos AR Agentic Access
  operation_count: 13
  slug: kairos-ar-agentic-access
  summary_line: 13 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.kairos.com
  baseurl_source: declared
  description: Analyze emotion, demographics and attention in images and video.
  name: Kairos AR Emotion Analysis API
  phrasing_intents:
  - id: createMedia
    intent: Upload media for emotion and demographics analysis
    question: How do I analyze the emotions and demographics of a crowd in a video?
  - id: getMedia
    intent: Get emotion and demographics results for media
    question: What emotions and demographics did the analysis return for my media?
  - id: deleteMedia
    intent: Delete media analysis results
    question: Can I delete the emotion results for a video I uploaded?
  - id: getAnalytics
    intent: Get overall impressions from media
    question: What were the overall impressions from a piece of media?
  phrasing_ops: 4
  slug: kairos-ar-emotion-analysis-api
- baseURL: https://api.kairos.com
  baseurl_source: declared
  description: Detect, enroll, verify and recognize faces in photos against galleries.
  name: Kairos AR Face Recognition API
  phrasing_intents:
  - id: enroll
    intent: Enroll a face into a gallery
    question: How do I add a person's face to a gallery for later matching?
  - id: verify
    intent: Verify a face against an enrolled subject
    question: How do I confirm someone is who they claim to be using a photo?
  - id: recognize
    intent: Recognize faces against a gallery
    question: How do I find which enrolled subjects are in a photo?
  - id: detect
    intent: Detect faces and facial features
    question: How do I get age, gender and glasses attributes for faces in a photo?
  phrasing_ops: 4
  slug: kairos-ar-face-recognition-api
- baseURL: https://api.kairos.com
  baseurl_source: declared
  description: Manage galleries and the subjects/face templates enrolled in them.
  name: Kairos AR Galleries API
  phrasing_intents:
  - id: listGalleries
    intent: List my face recognition galleries
    question: What face recognition galleries have I created?
  - id: viewGallery
    intent: List the subjects in a gallery
    question: Which people have I enrolled in a particular gallery?
  - id: viewSubject
    intent: List face templates for a subject
    question: When were the face templates for a subject enrolled?
  - id: removeGallery
    intent: Delete a face recognition gallery
    question: Can I delete a gallery and all of its subjects?
  - id: removeSubject
    intent: Remove a subject or face template from a gallery
    question: Can I remove just one face template of a subject?
  phrasing_ops: 5
  slug: kairos-ar-galleries-api
artifact_total: 17
collections:
- collection_type: open
  name: Kairos Face Recognition & Emotion Analysis API
  slug: open-kairos-ar-emotion-analysis-api
- collection_type: open
  name: Kairos & Emotion Analysis Face Recognition API
  slug: open-kairos-ar-face-recognition-api
- collection_type: open
  name: Kairos Face Recognition & Emotion Analysis Galleries API
  slug: open-kairos-ar-galleries-api
common:
- group: commercial
  href: https://artifacts.apis.io/kairos-ar/plans/kairos-ar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kairos-ar-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kairos-ar/overlays/kairos-ar-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kairos-ar-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://kairos.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.kairos.com
- group: docs
  title: ''
  type: Documentation
  url: https://face.kairos.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://face.kairos.com/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://face.kairos.com/docs/getting-started-with-kairos-face-recognition
- group: operate
  title: ''
  type: Support
  url: https://www.kairos.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.kairos.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kairosinc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kairos.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://developer.kairos.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kairos.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kairos.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kairos.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://face.kairos.com/docs/api/changelog
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/566316/SVYnSMHo
- group: agent
  href: https://artifacts.apis.io/kairos-ar/mcp/kairos-ar-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kairos-ar-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kairos-ar/llms/kairos-ar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kairos-ar-llms.txt
- group: build
  href: https://artifacts.apis.io/kairos-ar/packages/kairos-ar-packages.yml
  title: ''
  type: Packages
  url: packages/kairos-ar-packages.yml
- group: build
  href: https://artifacts.apis.io/kairos-ar/packages/kairos-ar-packages.yml
  title: ''
  type: SDKs
  url: packages/kairos-ar-packages.yml
- group: design
  href: https://artifacts.apis.io/kairos-ar/lifecycle/kairos-ar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kairos-ar-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/kairos-ar/sandbox/kairos-ar-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kairos-ar-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/kairos-ar/changelog/kairos-ar-changelog.yml
  title: ''
  type: Changelog
  url: changelog/kairos-ar-changelog.yml
- group: auth
  href: https://artifacts.apis.io/kairos-ar/security/kairos-ar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kairos-ar-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kairos-ar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/kairos-ar/terms/kairos-ar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kairos-ar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kairos-ar/privacy/kairos-ar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kairos-ar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kairos-ar/eligibility/kairos-ar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kairos-ar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kairos-ar/ai-preferences/kairos-ar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kairos-ar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kairos-ar/data-license/kairos-ar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kairos-ar-data-license.yml
created: '2026-07-17'
description: Kairos AR, Inc. is a Miami-based human-analytics company providing face recognition, facial detection, and emotion analysis as a REST API. The platform lets developers enroll, verify, and recognize faces against galleries they create, detect faces and facial features (age, gender, ethnicity, glasses, landmarks) in photos, and analyze emotion, demographics and attention across images and video. Requests and responses are JSON and every call is authenticated with an app_id + app_key header pair. Kairos ships official SDKs for JavaScript, PHP, Android, and .NET, publishes an Apiary-hosted API reference with a live sandbox console, and offers a free tier plus usage-based pricing and an on-premise biometric offering. The company was surfaced as a 500 Global portfolio company and is enriched here into the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: Kairos AR Finops
  primary_unit: api call
  service_category: ''
  slug: kairos-ar-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kairos-ar.png
layout: provider
modified: '2026-07-19'
name: Kairos AR
nav: Providers
network: true
overview: 'Kairos AR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Emotion Analysis API, Face Recognition API, and Galleries API. Tagged areas include Company, Face Recognition, Facial Recognition, Biometrics, and Emotion Analysis.


  The Kairos AR catalog on APIs.io includes 1 Spectral governance ruleset.


  Kairos AR''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Kairos AR Plans Pricing
  plan_count: 4
  slug: kairos-ar-plans-pricing
- name: Kairos AR Price Estimates
  plan_count: 0
  slug: kairos-ar-price-estimates
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Kairos AR API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: kairos-ar-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 17.9
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.46
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 15.3
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kairos-ar/kairos-ar-2026-08-17T123941.png
security:
- kind: authentication
  name: Kairos AR Authentication
  slug: kairos-ar-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Kairos AR Domain Security
  slug: kairos-ar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Detect faces and facial attributes in a photo
  slug: kairos-ar-detect-faces
  url: https://artifacts.apis.io/kairos-ar/skills/kairos-ar-detect-faces.md
- name: Analyze emotion and attention in media
  slug: kairos-ar-emotion-analysis
  url: https://artifacts.apis.io/kairos-ar/skills/kairos-ar-emotion-analysis.md
- name: Enroll faces and recognize them against a gallery
  slug: kairos-ar-enroll-and-recognize
  url: https://artifacts.apis.io/kairos-ar/skills/kairos-ar-enroll-and-recognize.md
- name: Verify a photo against a known subject
  slug: kairos-ar-verify-identity
  url: https://artifacts.apis.io/kairos-ar/skills/kairos-ar-verify-identity.md
slug: kairos-ar
tags:
- Company
- Face Recognition
- Facial Recognition
- Biometrics
- Emotion Analysis
- Computer Vision
- Identity
- Artificial Intelligence
- Machine Learning
- Image Analysis
website: https://kairos.com
---
