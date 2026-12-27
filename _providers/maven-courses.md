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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
asyncapis:
- description: ''
  name: Maven Courses Webhooks
  slug: maven-courses-webhooks
common:
- group: design
  href: https://artifacts.apis.io/maven-courses/asyncapi/maven-courses-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/maven-courses-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/maven-courses/llms/maven-courses-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maven-courses-llms.txt
- group: auth
  href: https://artifacts.apis.io/maven-courses/well-known/maven-courses-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maven-courses-help-security.txt
- group: agent
  href: https://artifacts.apis.io/maven-courses/well-known/maven-courses-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maven-courses-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maven.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://maven.com/karinakarn/signuptosale
- group: auth
  title: ''
  type: Security
  url: https://maven.com/learn/engineering/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maven.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://maven.com/rob-litterst/pricing-for-saas-your-competitive-advantage
- group: other
  title: ''
  type: Leadership
  url: https://maven.com/learn/leadership
- group: company
  title: ''
  type: Blog
  url: https://maven.com/blog/embeddings
- group: docs
  title: ''
  type: Documentation
  url: https://help.maven.com/
- group: other
  href: https://artifacts.apis.io/maven-courses/hosts/maven-courses-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/maven-courses-hosts.yml
- group: other
  href: https://artifacts.apis.io/maven-courses/vendors/maven-courses-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/maven-courses-vendors.yml
- group: auth
  href: https://artifacts.apis.io/maven-courses/security/maven-courses-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maven-courses-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maven.com
coverage:
  checked: '2026-12-19'
  detail: No machine‑readable API specification was found on the provider's website.
  evidence:
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Maven Courses is an online learning platform offering live, instructor‑led courses across technology, business, and creative fields. Learners can join real‑time sessions with experts in AI, product management, leadership, design, data engineering, marketing, sales, and finance. The platform emphasizes interactive, hands‑on learning, career growth, and skill development, providing certificates upon completion and community support for professionals seeking to upskill or transition into new roles.
image: https://d3fe4umbwqdrlj.cloudfront.net/global/Maven_SocialShare_2026.jpg
layout: provider
modified: '2026-12-15'
name: Maven Courses
nav: Providers
network: true
overview: 'Maven Courses is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, E-Learning, Courses, Professional Development, and Technology.


  The Maven Courses catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Maven Courses'' developer surface includes signup flow, pricing, engineering blog, documentation, and 12 more developer resources.'
random_paper: 32
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 18.4
      score: 16.3
      weight: 0.15
    base: 28.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 24.8
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Maven Courses Domain Security
  slug: maven-courses-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maven-courses
tags:
- Education
- E-Learning
- Courses
- Professional Development
- Technology
website: https://maven.com
---
