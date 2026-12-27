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
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/ball/security/ball-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ball-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BallAerospace
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ball
- group: company
  title: Ball Corporation
  type: Website
  url: https://www.ball.com
- group: company
  title: Ball Aerospace
  type: Website
  url: https://www.ball.com/aerospace
- group: company
  title: Ball Newswire
  type: Blog
  url: https://www.ball.com/newswire
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.ball.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/ball/rules/ball-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/ball-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ball/vocabulary/ball-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/ball-vocabulary.yaml
created: '2026-03-21'
description: Ball Corporation is a global supplier of sustainable aluminum packaging for beverage, food, personal care, and household products, as well as aerospace and other technologies and services for commercial and government customers. Ball operates more than 80 manufacturing plants worldwide and is a leader in aluminum can sustainability and recycling.
features:
- description: Sustainable aluminum cans and bottles for beverage brands worldwide.
  name: Aluminum Beverage Packaging
- description: Satellite systems, instruments, and mission solutions for government and commercial customers.
  name: Aerospace Systems
- description: Industry-leading aluminum recycling and circular economy initiatives.
  name: Sustainable Manufacturing
- description: 80+ manufacturing plants across North America, Europe, South America, and Asia.
  name: Global Supply Chain
- description: Specialty aluminum packaging for food, personal care, and household products.
  name: Custom Packaging Solutions
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ball.png
layout: provider
modified: '2026-04-21'
name: Ball Corporation
nav: Providers
network: true
overview: 'Ball Corporation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aluminum Packaging, Aerospace, Manufacturing, Beverage Packaging, and Sustainability.


  The Ball Corporation catalog on APIs.io includes 1 Spectral governance ruleset.


  Ball Corporation''s developer surface includes engineering blog and 8 more developer resources.'
press:
- date: ''
  title: Artificial Intelligence
  url: https://investorsforhumanrights.org/taxonomy/term/51?page=1
- date: ''
  title: Ball Corporation – Digital Transformation Strategies
  url: https://www.globaldata.com/store/report/ball-corporation-enterprise-tech-analysis/
- date: ''
  title: Ball State Joins a National Effort to Rethink Curriculum ...
  url: https://blogs.bsu.edu/teaching-innovation/2026/04/01/ball-state-joins-a-national-effort-to-rethink-curriculum-design-with-ai/
- date: ''
  title: 'AI Plays Ball: Artificial Intelligence and the Business of Sports'
  url: https://www.mheducation.com/highered/blog/2025/12/ai-plays-ball-artificial-intelligence-and-the-business-of-sports.html
- date: ''
  title: Reflecting its commitment to delivering advisor-first ...
  url: https://www.facebook.com/RaymondJames/posts/reflecting-its-commitment-to-delivering-advisor-first-technology-the-firm-has-an/1394319819394063/
random_paper: 11
rules:
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: Ball Corporation API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: ball-spectral-rules
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 8.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 21.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ball/ball-2026-06-20T172928.png
security:
- kind: domain-security
  name: Ball Corporation Domain Security
  slug: ball-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ball
tags:
- Aluminum Packaging
- Aerospace
- Manufacturing
- Beverage Packaging
- Sustainability
- Fortune 500
use_cases:
- description: Aluminum cans and bottles for beer, soda, energy drinks, and water brands.
  name: Beverage Packaging
- description: Satellite systems, weather monitoring, and defense technology solutions.
  name: Aerospace and Defense
- description: Infinitely recyclable aluminum packaging to reduce plastic waste.
  name: Sustainable Packaging
- description: Aluminum containers and aerosol cans for food and household products.
  name: Food Packaging
- description: Space systems and technology services for US government agencies.
  name: Government Contracts
website: https://www.ball.com
---
