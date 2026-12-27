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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/skillshare/security/skillshare-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skillshare-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skillshare/security/skillshare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillshare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skillshare.com
- group: company
  title: ''
  type: About
  url: https://www.skillshare.com/en/about
- group: other
  title: ''
  type: Browse
  url: https://www.skillshare.com/en/browse
- group: agent
  title: ''
  type: TeachOnSkillshare
  url: https://www.skillshare.com/teach
- group: agent
  title: ''
  type: SkillshareForTeams
  url: https://www.skillshare.com/teams
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.skillshare.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.skillshare.com/en/blog
- group: company
  title: ''
  type: Careers
  url: https://www.skillshare.com/en/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skillshare.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skillshare.com/en/terms
- group: operate
  title: ''
  type: Contact
  url: https://help.skillshare.com/hc/en-us/requests/new
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Skillshare
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/skillshare
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skillshare
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/skillshare
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/skillshare
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/skillshare
- group: commercial
  href: https://artifacts.apis.io/skillshare/terms/skillshare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skillshare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skillshare/privacy/skillshare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skillshare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skillshare/eligibility/skillshare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skillshare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/skillshare/ai-preferences/skillshare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/skillshare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/skillshare/data-license/skillshare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skillshare-data-license.yml
created: '2026-05-25'
description: Skillshare is a New York City–based online learning community for creators, founded in 2010 by Michael Karnjanaprakorn and Malcolm Ong. The platform hosts thousands of on-demand video classes across creative disciplines — illustration, design, photography, animation, lettering, film, productivity, writing, and business — taught by working creators and industry professionals. Skillshare operates on a paid subscription model (Premium membership) that grants members unlimited access to the class catalog, project-based learning, and a discussion community where students submit class projects for feedback. The company has a teacher revenue-share program in which class creators are paid based on watch time and student enrollments, and runs Skillshare for Teams as a B2B offering for organizations to give employees access to the catalog. Skillshare does not publish a public developer API, OpenAPI specification, partner API, or SDK. The platform's programmatic surface is limited to internal
  web/mobile clients and an affiliate/marketing referral program; there is no documented developer portal, public webhook system, or third-party integration API for the Skillshare catalog, enrollments, watch-time, or teacher-payout data.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skillshare.png
layout: provider
modified: '2026-05-25'
name: Skillshare
nav: Providers
network: true
overview: 'Skillshare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Learning, Creative Education, Video Courses, Subscription Learning, and Creator Economy.


  Skillshare''s developer surface includes engineering blog, GitHub presence, YouTube channel, and 21 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 18.4
      score: 20.7
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skillshare/skillshare-2026-10-11T193344.png
security:
- kind: domain-security
  name: Skillshare Domain Security
  slug: skillshare-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Skillshare Vulnerability Disclosure
  slug: skillshare-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: skillshare
tags:
- E-Learning
- Creative Education
- Video Courses
- Subscription Learning
- Creator Economy
- Skill Development
- Project-Based Learning
- Design Education
- Marketplace
website: https://www.skillshare.com
---
