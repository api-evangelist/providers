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
api_count: 1
apis:
- description: Authenticated GraphQL API powering the Virgo Cloud endoscopy video capture and management portal. The endpoint is live but access requires an authenticated session (returns 401/403 unauthenticated); n
  name: Virgo Cloud GraphQL API
  slug: virgo-cloud-graphql-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://virgosvs.com/
- group: company
  title: ''
  type: Blog
  url: https://virgosvs.com/blog/
- group: company
  title: ''
  type: News
  url: https://virgosvs.com/news/
- group: company
  title: ''
  type: Careers
  url: https://virgosvs.com/careers/
- group: start
  title: ''
  type: Login
  url: https://cloud.virgosvs.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://virgosvs.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://virgosvs.com/tos/#privacy
- group: operate
  title: ''
  type: Support
  url: mailto:info@virgosvs.com
- group: other
  title: 'EndoDINO: A Foundation Model for GI Endoscopy (arXiv)'
  type: WhitePaper
  url: https://arxiv.org/html/2501.05488v1
- group: operate
  title: ''
  type: StatusPage
  url: https://status.virgosvs.com/
- group: design
  href: https://artifacts.apis.io/virgo/lifecycle/virgo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/virgo-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/virgo/security/virgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virgo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/virgo/llms/virgo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virgo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/virgo/terms/virgo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/virgo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/virgo/privacy/virgo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/virgo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/virgo/eligibility/virgo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/virgo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/virgo/ai-preferences/virgo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/virgo-ai-preferences.yml
created: '2026-07-17'
description: Virgo builds AI foundation models for gastrointestinal (GI) endoscopy, targeting gut-mediated diseases such as inflammatory bowel disease and colorectal cancer. Its flagship model, EndoDINO, was trained on the largest known endoscopy dataset (130,037 videos / ~3.5 billion frames), and EndoML is the GI-specific tooling environment for building clinical and research workflows on top of it. Virgo Cloud provides video capture and management for endoscopy procedures, while Virgo Trials accelerates clinical trials with automatic data capture, endoscopic scoring, placebo-response prediction, subgroup identification, and AI biomarker discovery. The company was surfaced as a Techstars portfolio company and added to the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/virgo.png
layout: provider
modified: '2026-07-21'
name: Virgo
nav: Providers
network: true
overview: 'Virgo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Healthcare, and Life Sciences.


  Virgo''s developer surface includes engineering blog, product news, support, and 14 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 18.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.37
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 18.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/virgo/virgo-2026-09-02T170011.png
security:
- kind: domain-security
  name: Virgo Domain Security
  slug: virgo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: virgo
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Healthcare
- Life Sciences
- Endoscopy
- Gastroenterology
- Clinical Trials
- Medical Imaging
- Foundation Models
website: https://virgosvs.com/
---
