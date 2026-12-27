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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/hyperz/security/hyperz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hyperz.ai
- group: other
  title: Business Photo AI (B2C)
  type: Product
  url: https://businessphoto.ai
- group: other
  title: HYPERTURE (B2B)
  type: Product
  url: https://hyperture.ai
- group: start
  title: ''
  type: SignUp
  url: https://hyperture.ai/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hyperture.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hyperture.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/hyperz/terms/hyperz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hyperz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hyperz/privacy/hyperz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hyperz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hyperz/eligibility/hyperz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hyperz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hyperz/ai-preferences/hyperz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hyperz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hyperz/data-license/hyperz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hyperz-data-license.yml
created: '2026-07-17'
description: HYPERZ AI is a generative-AI company focused on professional photography and headshot generation, offering both consumer (B2C) and enterprise (B2B) products. Its consumer tool, Business Photo AI (businessphoto.ai), turns selfies into professional headshots with customizable poses, outfits, and backgrounds. Its enterprise product, HYPERTURE (hyperture.ai), delivers consistent, studio-grade headshots for teams with brand-consistency controls, member approval workflows, and C2PA provenance verification. The company was surfaced as a portfolio company of the venture firm qiming and added to the API Evangelist network for enrichment. As of this pass it publishes no public developer API, SDK, documentation, or /.well-known discovery surface — the products are end-user applications rather than a developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hyperz.png
layout: provider
modified: '2026-07-19'
name: HYPERZ AI
nav: Providers
network: true
overview: 'HYPERZ AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Photography, and Headshots.


  HYPERZ AI''s developer surface includes signup flow and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyperz/hyperz-2026-07-25T221921.png
security:
- kind: domain-security
  name: HYPERZ AI Domain Security
  slug: hyperz-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hyperz
tags:
- Company
- Artificial Intelligence
- Generative AI
- Photography
- Headshots
- Image Generation
- Creative Tools
website: https://hyperz.ai
---
