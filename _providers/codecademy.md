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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 8.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/codecademy/security/codecademy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codecademy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codecademy/security/codecademy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codecademy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codecademy.com
- group: company
  title: ''
  type: About
  url: https://www.codecademy.com/about
- group: other
  title: ''
  type: Catalog
  url: https://www.codecademy.com/catalog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.codecademy.com/pricing
- group: other
  title: ''
  type: Plus
  url: https://www.codecademy.com/plus
- group: other
  title: ''
  type: Pro
  url: https://www.codecademy.com/pro
- group: other
  title: ''
  type: Bootcamps
  url: https://www.codecademy.com/bootcamps
- group: company
  title: ''
  type: Careers
  url: https://www.codecademy.com/career-paths
- group: auth
  title: ''
  type: Certifications
  url: https://www.codecademy.com/certifications
- group: other
  title: ''
  type: Workspaces
  url: https://www.codecademy.com/workspaces
- group: docs
  title: ''
  type: Documentation
  url: https://www.codecademy.com/resources/docs
- group: company
  title: ''
  type: Blog
  url: https://www.codecademy.com/resources/blog
- group: other
  title: ''
  type: ForBusiness
  url: https://www.codecademy.com/business
- group: operate
  title: ''
  type: Help
  url: https://help.codecademy.com
- group: operate
  title: ''
  type: Status
  url: https://status.codecademy.com
- group: commercial
  title: ''
  type: Terms
  url: https://www.codecademy.com/policy/terms
- group: commercial
  title: ''
  type: Privacy
  url: https://www.codecademy.com/policy/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.codecademy.com/about/careers
- group: company
  title: ''
  type: Press
  url: https://www.codecademy.com/about/press
- group: other
  title: ''
  type: ParentCompany
  url: https://www.skillsoft.com
- group: other
  title: ''
  type: AcquisitionAnnouncement
  url: https://www.skillsoft.com/press-releases/skillsoft-completes-acquisition-of-codecademy
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Codecademy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Codecademy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codecademy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/Codecademy
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Codecademy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/codecademy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codecademy/skillsoft-gamut
created: '2026-05-25'
description: Codecademy is a New York City–based online learning platform offering interactive coding tutorials, career paths, certifications, and bootcamps across programming languages, data science, AI, cloud computing, cybersecurity, and web development. Founded in 2011 by Zach Sims and Ryan Bubinski, the company built its reputation on browser-based interactive exercises that let learners write and execute code without local setup, and grew to serve millions of registered learners. Codecademy was acquired by Skillsoft in April 2022 for approximately 525 million dollars in a cash-and-stock deal, and now operates as the consumer- and individual- developer-facing brand within Skillsoft's broader corporate learning portfolio, complementing Skillsoft Percipio for enterprise customers. Codecademy's products include the free tier, Codecademy Plus, Codecademy Pro, career paths, skill paths, professional certifications, full cohort-based bootcamps (via Codecademy and Skillsoft's Global Knowledge
  arm), and a workspaces feature for project work. The company does not expose a public developer REST API, SDK, or partner API program for programmatic access to courses, progress, or learner data; its primary surface is the codecademy.com web application and mobile apps, with enterprise content delivery handled through Skillsoft channels.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/codecademy.png
layout: provider
modified: '2026-05-25'
name: Codecademy
nav: Providers
network: true
overview: 'Codecademy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, E-Learning, Coding Tutorials, Bootcamps, and Developer Education.


  Codecademy''s developer surface includes pricing, documentation, engineering blog, status page, terms of service, privacy policy, GitHub presence, and 23 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 18.4
      score: 18.1
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.79
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/codecademy/codecademy-2026-06-20T174659.png
security:
- kind: domain-security
  name: Codecademy Domain Security
  slug: codecademy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Codecademy Vulnerability Disclosure
  slug: codecademy-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: codecademy
tags:
- Education
- E-Learning
- Coding Tutorials
- Bootcamps
- Developer Education
- Career Paths
- Certification
- Skillsoft
- EdTech
- Workforce Development
website: https://www.codecademy.com
---
