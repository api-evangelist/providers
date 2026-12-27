---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/growthhackers/security/growthhackers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growthhackers-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/growthhackers/llms/growthhackers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growthhackers-llms.txt
- group: commercial
  href: https://artifacts.apis.io/growthhackers/plans/growthhackers-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/growthhackers-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/growthhackers/rate-limits/growthhackers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/growthhackers-rate-limits.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/growthhackers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/growthhackershq
- group: company
  title: GrowthHackers Website
  type: Website
  url: https://growthhackers.com/
- group: company
  title: GrowthHackers News
  type: Blog
  url: https://growthhackers.com/news
- group: company
  title: GrowthHackers RSS
  type: BlogRSS
  url: https://growthhackers.com/feed/
- group: operate
  title: GrowthHackers Community
  type: Community
  url: https://growthhackers.com/community/
- group: operate
  title: GrowthHackers Private Community
  type: Community
  url: https://community.growthhackers.com/
- group: other
  title: GrowthHackers Resources
  type: Resources
  url: https://growthhackers.com/resources/
- group: other
  title: Growth OS
  type: Product
  url: https://growthhackers.com/growthos
- group: start
  title: Join GrowthHackers
  type: Signup
  url: https://growthhackers.com/join-gh/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://growthhackers.com/terms-of-service/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://growthhackers.com/privacy-policy/
- group: other
  title: Copyright Policy
  type: CopyrightPolicy
  url: https://growthhackers.com/copyright-policy/
- group: commercial
  href: https://artifacts.apis.io/growthhackers/terms/growthhackers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/growthhackers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/growthhackers/privacy/growthhackers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/growthhackers-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/growthhackers/eligibility/growthhackers-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/growthhackers-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/growthhackers/ai-preferences/growthhackers-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/growthhackers-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/growthhackers/data-license/growthhackers-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/growthhackers-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: GrowthHackers ships end-user software only — the Growth OS platform at os.growthhackers.com and the community app at community.growthhackers.com are React SPAs on a private Supabase backend, with no developer portal, reference, spec, SDK or access-request form anywhere on the estate; the Growth OS terms of service reserve "our approved APIs" but nothing is published to approve against, and api.growthhackers.com is a dangling DNS record that Cloudflare refuses to proxy (error 1000, "DNS points to prohibited IP").
  evidence:
  - status: 403
    url: https://api.growthhackers.com/
  - status: 404
    url: https://growthhackers.com/openapi.json
  - status: 404
    url: https://os.growthhackers.com/openapi.json
  - status: 404
    url: https://os.growthhackers.com/.well-known/agent-card.json
  - status: 200
    url: https://growthhackers.com/growthos-terms-of-service/
  reason: no-developer-program
  state: none
created: '2026-03-24'
description: GrowthHackers (Growth Hackers Company, LLC) is a growth-marketing community and software company built around the growth-hacking discipline Sean Ellis named. It runs an invite-only community for founders, heads of growth, marketers and product managers, publishes growth research, case studies, opinion pieces and the State of Growth survey, and hosts webinars, AMAs and a conference. Alongside the community it sells growth and AI marketing services and ships Growth OS, an AI-powered growth and optimization platform for agencies that combines experiment planning, content creation, digital marketing execution and reporting. GrowthHackers publishes no public API, developer portal, SDK or machine-readable specification.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/growthhackers.png
layout: provider
modified: '2026-08-13'
name: GrowthHackers
nav: Providers
network: true
overview: 'GrowthHackers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Community, Growth Hacking, Marketing, Growth Marketing, and Experimentation.


  GrowthHackers'' developer surface includes engineering blog, signup flow, and 20 more developer resources.'
plans:
- name: GrowthHackers Plans Pricing
  plan_count: 0
  slug: growthhackers-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: GrowthHackers Rate Limits
  slug: growthhackers-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.04
  coverage:
    artifact_dirs: 15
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
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.0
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
screenshot: https://apis.io/screenshots/growthhackers/growthhackers-2026-06-20T182419.png
security:
- kind: domain-security
  name: GrowthHackers Domain Security
  slug: growthhackers-domain-security
  summary_line: TLSv1.3 · DMARC
slug: growthhackers
tags:
- Community
- Growth Hacking
- Marketing
- Growth Marketing
- Experimentation
- Content Marketing
- Event
- Education
- Agency Services
- AI Marketing
website: https://growthhackers.com/
---
