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
    auth_clarity: served
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.9
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/quizlet/security/quizlet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quizlet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quizlet.com
- group: company
  title: ''
  type: About
  url: https://quizlet.com/mission
- group: other
  title: ''
  type: Plus
  url: https://quizlet.com/upgrade
- group: other
  title: ''
  type: Teachers
  url: https://quizlet.com/teachers
- group: other
  title: ''
  type: Schools
  url: https://quizlet.com/schools
- group: other
  title: ''
  type: MagicNotes
  url: https://quizlet.com/magic-notes
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.quizlet.com
- group: company
  title: ''
  type: Blog
  url: https://quizlet.com/blog
- group: company
  title: ''
  type: Press
  url: https://quizlet.com/press
- group: company
  title: ''
  type: Careers
  url: https://quizlet.com/jobs
- group: commercial
  title: ''
  type: Privacy
  url: https://quizlet.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quizlet.com/tos
- group: auth
  title: ''
  type: Trust
  url: https://quizlet.com/trust-and-safety
- group: operate
  title: ''
  type: Contact
  url: https://help.quizlet.com/hc/en-us/requests/new
- group: build
  title: ''
  type: GitHub
  url: https://github.com/quizlet
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/quizlet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quizlet
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/quizlet
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/quizlet
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/quizlet
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@quizlet
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/quizlet-ai-powered-flashcards/id546473125
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.quizlet.quizletandroid
created: '2026-05-25'
description: Quizlet is a San Francisco-based global learning platform offering flashcards, practice tests, and AI-powered study tools used by students, teachers, and lifelong learners. Core features include user-created and expert-verified study sets, Learn mode (adaptive practice), Test mode, Match game, Spaced Repetition, and an AI tutor (Q-Chat / Magic Notes) that generates flashcards, summaries, practice questions, and explanations from uploaded notes, PDFs, slides, and textbooks. Quizlet Plus is the company's consumer subscription, and Quizlet for Schools / Teachers provides licensed offerings for classrooms. The platform integrates with Google Classroom (share-as-assignment) and Canvas (embeddable widgets) but does not currently expose a public developer API, OpenAPI specification, or SDK — the legacy Developer API 2.0 (`quizlet.com/api/2.0`) was effectively wound down to partners-only and is not openly registrable. Quizlet's GitHub organization (`github.com/quizlet`) hosts internal
  tooling, GitHub Actions, and forks of OSS dependencies (HHVM/Hack, PHPUnit, Mockery, Stylus, etc.) rather than a developer-facing API platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quizlet.png
layout: provider
modified: '2026-05-25'
name: Quizlet
nav: Providers
network: true
overview: 'Quizlet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, EdTech, Learning, Study Tools, and Flashcards.


  Quizlet''s developer surface includes engineering blog, privacy policy, GitHub presence, YouTube channel, and 20 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 18.4
      score: 12.7
      weight: 0.15
    base: 12.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.58
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quizlet/quizlet-2026-10-11T192929.png
security:
- kind: domain-security
  name: Quizlet Domain Security
  slug: quizlet-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: quizlet
tags:
- Education
- EdTech
- Learning
- Study Tools
- Flashcards
- Practice Tests
- Spaced Repetition
- Adaptive Learning
- AI Tutor
- Magic Notes
- Classroom
- Teachers
- Students
website: https://quizlet.com
---
