---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - x-api-posture
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://www.riiid.com'', ''status'': 301, ''note'': ''declared website redirects to https://corp.socra.ai/ — a different registrable domain (riiid.com -> socra.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.riiid.com
  baseurl_source: spec
  description: Riiid's adaptive learning engine analyzes learner interaction data in real time to recommend personalized study paths and content. It is delivered inside Riiid/Socra products (Santa) and to partners v
  name: Riiid Adaptive Learning
  slug: adaptive-learning
- baseURL: https://www.riiid.com
  baseurl_source: spec
  description: Proprietary deep knowledge tracing and score-prediction models (built on 100M+ student interactions, the EdNet dataset) estimate a learner's mastery and predict test outcomes in real time. Exposed thr
  name: Riiid Knowledge Tracing
  slug: knowledge-tracing
- baseURL: https://www.riiid.com
  baseurl_source: spec
  description: Santa is Riiid's consumer AI tutor app for standardized English tests (TOEIC, and TOEFL via an ETS content partnership). It is distributed as iOS / Android mobile applications with no documented publi
  name: Riiid Santa
  slug: santa
- baseURL: https://www.riiid.com
  baseurl_source: spec
  description: B2B / AI-as-a-Service (R.Inside) engagements that embed Riiid's adaptive learning and knowledge-tracing AI into partner education platforms. Access is sales-led and contract-based via partnership@socr
  name: Riiid Partner Solutions
  slug: partner-solutions
artifact_total: 9
collections:
- collection_type: open
  name: Riiid API
  slug: open-riiid
common:
- group: company
  title: ''
  type: Blog
  url: https://corp.socra.ai/stories
- group: auth
  href: https://artifacts.apis.io/riiid/security/riiid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riiid-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/riiid
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/riiid
- group: company
  title: ''
  type: Website
  url: https://www.riiid.com
- group: docs
  title: ''
  type: Documentation
  url: https://corp.socra.ai/
- group: commercial
  href: https://artifacts.apis.io/riiid/plans/riiid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riiid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/riiid/rate-limits/riiid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/riiid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/riiid/finops/riiid-finops.yml
  title: ''
  type: FinOps
  url: finops/riiid-finops.yml
created: '2026-06-21'
description: Riiid (now operating as Socra AI) is an AI education technology company whose proprietary deep-knowledge-tracing and score-prediction models power adaptive learning. Its consumer product Santa (AI TOEIC / TOEFL test prep) and its R.Inside AI-as-a-Service offering bring real-time student modeling to partners. Riiid does not publish a public, self-serve developer API; its AI is delivered through B2B partner integrations and packaged products.
finops:
- has_sources: true
  method: generated
  name: Riiid Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: riiid-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/riiid.png
layout: provider
modified: '2026-10-06'
name: Riiid
nav: Providers
network: true
overview: 'Riiid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Adaptive Learning, Knowledge Tracing, Santa, and 1 more. Tagged areas include Artificial Intelligence, Education, Adaptive Learning, Knowledge Tracing, and EdTech.


  Riiid''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
plans:
- name: Riiid Plans Pricing
  plan_count: 2
  slug: riiid-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Riiid Rate Limits
  slug: riiid-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.56
      facet: regulatory
      mean: 18.4
      score: 1.3
      weight: 0.15
    base: 21.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.63
  coverage:
    artifact_dirs: 11
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/riiid/riiid-2026-09-02T153824.png
security:
- kind: domain-security
  name: Riiid Domain Security
  slug: riiid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: riiid
tags:
- Artificial Intelligence
- Education
- Adaptive Learning
- Knowledge Tracing
- EdTech
website: https://www.riiid.com
---
