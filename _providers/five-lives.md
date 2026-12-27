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
- group: company
  title: ''
  type: Blog
  url: https://www.fivelives.health/press
- group: auth
  href: https://artifacts.apis.io/five-lives/security/five-lives-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/five-lives-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fivelives.health
- group: company
  title: ''
  type: About
  url: https://fivelives.health/about
- group: operate
  title: ''
  type: Support
  url: mailto:contact@fivelives.health
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fivelives.health/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fivelives.health/privacy-policy
- group: company
  title: ''
  type: Press
  url: https://fivelives.health/press
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/gb/app/five-lives-care/id6756554977
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fivelives/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/profile.php?id=100063689703135
- group: commercial
  href: https://artifacts.apis.io/five-lives/terms/five-lives-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/five-lives-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/five-lives/privacy/five-lives-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/five-lives-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/five-lives/eligibility/five-lives-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/five-lives-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/five-lives/ai-preferences/five-lives-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/five-lives-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/five-lives/data-license/five-lives-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/five-lives-data-license.yml
created: '2026-07-17'
description: 'Five Lives is a health-technology company building evidence-based digital tools for dementia prevention and brain health for adults aged 50 and over. Founded by former Peak brain-training leaders Xavier Louis (CEO) and Sylvain Piquet (COO), the fully remote company operates two consumer mobile apps: Five Lives Brain Health, a prevention app available since 2021 with cognitive tests, brain games, and lifestyle tracking across five pillars (nutrition, sleep, physical activity, mood and social connection, and mental stimulation); and Five Lives Care, an evidence-based memory and autonomy programme for people aged 60+ launched in January 2026 and developed with leading memory centres in the UK and France. Its work draws on the FINGER study and the Lancet Commission''s modifiable dementia risk factors, with research partners including the University of Oxford, Trinity College Dublin, the FINGER Brain Health Institute, Dementias Platform UK, and the Gerontopole d''Ile de France.
  Backed by Speedinvest. Five Lives does not currently publish a public developer API, SDK, or developer portal.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/five-lives.png
layout: provider
modified: '2026-10-06'
name: Five Lives
nav: Providers
network: true
overview: 'Five Lives is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Brain Health, Dementia Prevention, and Cognitive Health.


  Five Lives'' developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/five-lives/five-lives-2026-07-25T214640.png
security:
- kind: domain-security
  name: Five Lives Domain Security
  slug: five-lives-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: five-lives
tags:
- Company
- Health
- Brain Health
- Dementia Prevention
- Cognitive Health
- Digital Health
- Health Tech
- Neuroscience
- Aging
- Mobile App
website: https://fivelives.health
---
