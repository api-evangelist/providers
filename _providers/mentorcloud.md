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
  type: Website
  url: https://mentorcloud.com
- group: auth
  href: https://artifacts.apis.io/mentorcloud/security/mentorcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentorcloud-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mentorcloud/llms/mentorcloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mentorcloud-llms.txt
- group: operate
  href: https://artifacts.apis.io/mentorcloud/changelog/mentorcloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mentorcloud-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://mentorcloud.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://mentorcloud.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mentorcloud.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mentorcloud.com/utility/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mentorcloud.com/utility/privacy-policy
- group: operate
  title: ''
  type: Community
  url: https://mentorcloud.com/community
- group: start
  title: ''
  type: Login
  url: https://app.mentorcloud.com/accounts/login/
- group: commercial
  href: https://artifacts.apis.io/mentorcloud/terms/mentorcloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mentorcloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mentorcloud/privacy/mentorcloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mentorcloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mentorcloud/eligibility/mentorcloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mentorcloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mentorcloud/ai-preferences/mentorcloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mentorcloud-ai-preferences.yml
created: '2026-07-17'
description: MentorCloud is an AI-enabled, enterprise mentoring software platform that helps organizations optimize employee engagement, retention, and career development through structured mentoring programs. It serves HR and Learning & Development teams and enterprise leaders looking to scale human-led learning across engineering, management, higher education, hospitality, and non-profit contexts. The platform covers mentor/mentee matching, program management, sessions, circles, learning, and community, with use cases spanning new-hire onboarding, leadership development, career progression, and Diversity, Equity & Inclusion (DEI) initiatives. MentorCloud is delivered as a hosted B2B SaaS product with managed, custom two-way integrations to enterprise CRM, HR, and single sign-on systems rather than a self-serve public developer API. Surfaced as a 500 Global portfolio company and enriched into the API Evangelist network.
image: https://cdn.prod.website-files.com/5f97aed45612e672a043c898/607c65ec9205e0d37a646d20_MC_Open-Graph-Image.jpg
layout: provider
modified: '2026-07-20'
name: MentorCloud
nav: Providers
network: true
overview: 'MentorCloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mentoring, Mentorship, Talent Development, and Employee Engagement.


  MentorCloud''s developer surface includes changelog, release notes, engineering blog, pricing, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.26
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mentorcloud/mentorcloud-2026-08-07T172536.png
security:
- kind: domain-security
  name: MentorCloud Domain Security
  slug: mentorcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mentorcloud
tags:
- Company
- Mentoring
- Mentorship
- Talent Development
- Employee Engagement
- Learning and Development
- Human Resources
- Software-as-a-Service
- DEI
- Higher Education
website: https://mentorcloud.com
---
