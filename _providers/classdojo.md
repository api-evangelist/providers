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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/classdojo/security/classdojo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/classdojo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/classdojo/security/classdojo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/classdojo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/classdojo/security/classdojo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/classdojo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.classdojo.com
- group: company
  title: ''
  type: About
  url: https://www.classdojo.com/about
- group: other
  title: ''
  type: Teachers
  url: https://www.classdojo.com/teachers
- group: other
  title: ''
  type: Parents
  url: https://www.classdojo.com/parents
- group: other
  title: ''
  type: Schools
  url: https://www.classdojo.com/schools
- group: operate
  title: ''
  type: DojoIslands
  url: https://www.classdojo.com/dojo-islands
- group: other
  title: ''
  type: DojoTutor
  url: https://www.classdojo.com/tutor
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.classdojo.com
- group: commercial
  title: ''
  type: PrivacyCenter
  url: https://www.classdojo.com/privacycenter
- group: other
  title: ''
  type: ThirdPartyProviders
  url: https://www.classdojo.com/third-party-service-providers/
- group: auth
  title: ''
  type: Security
  url: https://static.classdojo.com/docs/ClassDojoAdminSecurityOverview.pdf
- group: company
  title: ''
  type: EngineeringBlog
  url: https://engineering.classdojo.com/
- group: company
  title: ''
  type: BuildingBlog
  url: http://building.classdojo.com/
- group: company
  title: ''
  type: Careers
  url: https://www.classdojo.com/jobs
- group: operate
  title: ''
  type: Contact
  url: https://www.classdojo.com/contact
- group: build
  title: ''
  type: GitHub
  url: https://github.com/classdojo
- group: other
  title: ''
  type: iOSApp
  url: https://itunes.apple.com/us/app/classdojo/id552602056?mt=8
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.classdojo.android
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ClassDojo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/classdojo
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@classdojo
- group: company
  title: ''
  type: Blog
  url: https://engineering.classdojo.com/rss.xml
created: '2026-05-25'
description: ClassDojo is a San Francisco-based education technology company that builds a classroom communication and behavior management platform connecting teachers, students, and families. The core ClassDojo product enables teachers to share photos, videos, and messages with parents; track social-emotional learning through Points and Big Ideas; manage attendance, timers, and classroom utilities via the Teacher Toolkit; and translate parent-teacher messages into 190+ languages. The platform serves more than 50 million teachers, students, and families globally and remains free for teachers. ClassDojo also offers Dojo Islands (adventure-based learning), Dojo Tutor (math, reading, dyslexia, and ESL tutoring), Dojo Sparks, and ClassDojo Plus as premium experiences for families. The company's revenue model is consumer subscriptions and tutoring; there is no public developer API, OpenAPI specification, SDK, or webhook surface, and the GitHub organization at github.com/classdojo publishes only
  internal utilities, forks, and policy documents rather than developer-facing artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/classdojo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.classdojo.com over HTTP.
  name: ClassDojo MCP Server
  slug: classdojo
modified: '2026-05-25'
name: ClassDojo
nav: Providers
network: true
overview: 'ClassDojo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Classroom Communication, Behavior Management, K-12, and Parent Engagement.


  ClassDojo''s developer surface includes GitHub presence, YouTube channel, engineering blog, and 22 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 18.4
      score: 21.3
      weight: 0.15
    base: 10.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/classdojo/classdojo-2026-06-20T174440.png
security:
- kind: domain-security
  name: ClassDojo Domain Security
  slug: classdojo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ClassDojo Vulnerability Disclosure
  slug: classdojo-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: ClassDojo Trust Center
  slug: classdojo-trust-center
  summary_line: SOC 2
slug: classdojo
tags:
- Education
- Classroom Communication
- Behavior Management
- K-12
- Parent Engagement
- Social Emotional Learning
- Teachers
- Schools
- EdTech
- Tutoring
- Family Engagement
- Consumer Subscription
website: https://www.classdojo.com
---
