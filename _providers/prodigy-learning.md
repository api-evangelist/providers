---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/prodigy-learning/security/prodigy-learning-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prodigy-learning-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/prodigy-learning/security/prodigy-learning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prodigy-learning-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prodigygame.com
- group: other
  title: ''
  type: ForTeachers
  url: https://www.prodigygame.com/main-en/teachers
- group: other
  title: ''
  type: ForParents
  url: https://www.prodigygame.com/main-en/parents
- group: other
  title: ''
  type: ForAdministrators
  url: https://www.prodigygame.com/main-en/administrators
- group: other
  title: ''
  type: ProdigyMath
  url: https://www.prodigygame.com/main-en/math
- group: other
  title: ''
  type: ProdigyEnglish
  url: https://www.prodigygame.com/main-en/english
- group: other
  title: ''
  type: ParentMemberships
  url: https://www.prodigygame.com/main-en/memberships
- group: operate
  title: ''
  type: HelpCenter
  url: https://prodigygame.zendesk.com/hc/en-us
- group: build
  title: ''
  type: CleverIntegration
  url: https://www.clever.com/prodigy
- group: company
  title: ''
  type: Blog
  url: https://www.prodigygame.com/main-en/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.prodigygame.com/main-en/prodigy-newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prodigygame.com/main-en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prodigygame.com/main-en/terms-of-service
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.prodigygame.com/main-en/security-and-privacy
- group: company
  title: ''
  type: Careers
  url: https://www.prodigygame.com/main-en/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prodigy-education
- group: company
  title: ''
  type: Twitter
  url: https://x.com/prodigygame
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/ProdigyGame
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ProdigyGame
- group: operate
  title: ''
  type: Support
  url: https://prodigygame.zendesk.com/hc/en-us/requests/new
- group: other
  href: https://artifacts.apis.io/prodigy-learning/privacy/prodigy-learning-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prodigy-learning-privacy-policy.yml
created: '2026-05-23'
description: 'Prodigy Education is a Canadian K-8 game-based learning company best known for Prodigy Math and Prodigy English — fantasy RPG-style products in which students battle and quest by answering curriculum-aligned questions. The product is free for teachers and is monetized through optional parent memberships. Prodigy is consumer- and classroom-facing with no public developer API or partner program. Its integration surface is school rostering and SSO: Clever (SSO + Secure Sync district rostering), ClassLink (SSO, with OneRoster district rostering rolling out), and Google (SSO + Google Classroom assignment creation).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prodigy-learning.png
layout: provider
modified: '2026-05-23'
name: Prodigy Education
nav: Providers
network: true
overview: 'Prodigy Education is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, K-8, Math, English, and Game-Based Learning.


  Prodigy Education''s developer surface includes engineering blog, YouTube channel, support, and 20 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 18.4
      score: 8.1
      weight: 0.15
    base: 9.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.13
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prodigy-learning/prodigy-learning-2026-10-11T191649.png
security:
- kind: domain-security
  name: Prodigy Education Domain Security
  slug: prodigy-learning-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Prodigy Education Trust Center
  slug: prodigy-learning-trust-center
  summary_line: CSA STAR
slug: prodigy-learning
tags:
- Education
- K-8
- Math
- English
- Game-Based Learning
- Rostering
- SSO
- Consumer
website: https://www.prodigygame.com
---
