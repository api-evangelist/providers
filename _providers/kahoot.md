---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Enterprise Reports API for Kahoot! 360 organizations. Exposes data on games, users, participants, organizations, and kahoots created by the organization. Uses OAuth 2.0 client_credentials at https://a
  name: Kahoot! Reports API
  slug: reports-api
- description: Public API for Motimate (a Kahoot! company), the workplace learning and culture app. Gated to enterprise customers; documentation is hosted in the Kahoot! help center and authentication credentials ar
  name: Motimate Public API
  slug: motimate-public-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/kahoot/plans/kahoot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kahoot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kahoot/rate-limits/kahoot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kahoot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kahoot/finops/kahoot-finops.yml
  title: ''
  type: FinOps
  url: finops/kahoot-finops.yml
- group: auth
  href: https://artifacts.apis.io/kahoot/security/kahoot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kahoot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kahoot/security/kahoot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kahoot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kahoot/security/kahoot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kahoot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kahoot.com
- group: other
  title: ''
  type: Kahoot360
  url: https://kahoot360.com
- group: build
  title: ''
  type: Integrations
  url: https://kahoot360.com/integrations/
- group: other
  title: ''
  type: Schools
  url: https://kahoot.com/schools/
- group: other
  title: ''
  type: Business
  url: https://kahoot.com/business/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.kahoot.com
- group: commercial
  title: ''
  type: Pricing
  url: https://kahoot.com/pricing/
- group: learn
  title: ''
  type: Academy
  url: https://academy.kahoot.com
- group: company
  title: ''
  type: Blog
  url: https://kahoot.com/blog/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kahoot.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trust.kahoot.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trust.kahoot.com/terms-and-conditions/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/kahoot
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kahoot-
- group: company
  title: ''
  type: Twitter
  url: https://x.com/getkahoot
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Kahoot
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/kahoot
- group: other
  title: ''
  type: IRPage
  url: https://kahoot.com/investor/
- group: agent
  title: ''
  type: LlmsText
  url: https://kahoot.it/llms.txt
- group: commercial
  href: https://artifacts.apis.io/kahoot/terms/kahoot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kahoot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kahoot/privacy/kahoot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kahoot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kahoot/compliance/kahoot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kahoot-compliance.yml
- group: other
  href: https://artifacts.apis.io/kahoot/eligibility/kahoot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kahoot-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kahoot/data-license/kahoot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kahoot-data-license.yml
created: '2026-05-23'
description: Kahoot! is a game-based learning and engagement platform used in schools, businesses, and at home. Its primary surface is the Kahoot! consumer/teacher product and the Kahoot! 360 enterprise tier, with integrations into Microsoft Teams, Zoom, RingCentral, PowerPoint, Google Slides, and LMSs (Cornerstone, Docebo, TalentLMS, Litmos, RiseUp, 360Learning, Absorb). For Kahoot! 360 enterprise customers, a Reports API is available (OAuth 2.0 client_credentials) for pulling games, users, participants, organizations, and kahoots data, and Motimate (acquired by Kahoot!) exposes a separate gated Public API. Access to both APIs is provisioned by a customer success manager and not publicly self-serve.
finops:
- has_sources: false
  method: generated
  name: Kahoot! Finops
  primary_unit: ''
  service_category: API
  slug: kahoot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kahoot.png
layout: provider
modified: '2026-05-23'
name: Kahoot!
nav: Providers
network: true
overview: 'Kahoot! is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Game-Based Learning, Education, Quiz, Engagement, and Enterprise Learning.


  Kahoot!''s developer surface includes pricing, academy / training, engineering blog, GitHub presence, YouTube channel, and 25 more developer resources.'
plans:
- name: Kahoot! Plans Pricing
  plan_count: 1
  slug: kahoot-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Kahoot! Rate Limits
  slug: kahoot-rate-limits
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 18.4
      score: 30.9
      weight: 0.15
    base: 24.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.73
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.1
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 26.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kahoot/kahoot-2026-06-20T183854.png
security:
- kind: domain-security
  name: Kahoot! Domain Security
  slug: kahoot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kahoot! Vulnerability Disclosure
  slug: kahoot-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Kahoot! Trust Center
  slug: kahoot-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: kahoot
tags:
- Game-Based Learning
- Education
- Quiz
- Engagement
- Enterprise Learning
- Reporting
- OAuth
- Authentication
website: https://kahoot.com
---
