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
- group: agent
  href: https://artifacts.apis.io/relationship-hero/llms/relationship-hero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relationship-hero-llms.txt
- group: other
  href: https://artifacts.apis.io/relationship-hero/hosts/relationship-hero-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/relationship-hero-hosts.yml
- group: other
  href: https://artifacts.apis.io/relationship-hero/vendors/relationship-hero-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/relationship-hero-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RelationshipHero
- group: auth
  href: https://artifacts.apis.io/relationship-hero/security/relationship-hero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relationship-hero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relationshiphero.com
- group: company
  title: ''
  type: About
  url: https://relationshiphero.com/about
- group: operate
  title: ''
  type: Support
  url: https://relationshiphero.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://relationshiphero.com/faq
- group: company
  title: ''
  type: Blog
  url: https://relationshiphero.com/advice
- group: company
  title: ''
  type: Careers
  url: https://relationshiphero.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relationshiphero.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relationshiphero.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://relationshiphero.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Relationship Hero is a consumer relationship-coaching service whose site, llms.txt and FAQ document no developer program; api.relationshiphero.com is its private app backend (root answers only "Hello world") with no published contract, docs or GitHub repos.
  evidence:
  - status: 200
    url: https://relationshiphero.com/llms.txt
  - status: 200
    url: https://api.relationshiphero.com/
  - status: 200
    url: https://relationshiphero.com/faq
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Relationship Hero is a New York-based relationship coaching service, founded in 2017 and backed by Y Combinator, that connects people with vetted professional human coaches for one-on-one help with breakups, reconciliation, dating, marriage and long-term relationships. Coaching is delivered over text chat, phone and live video sessions, starting with a free text consultation. The company publishes no public developer program or API.
image: https://relationshiphero.com/images/rhThumb.png
layout: provider
modified: '2026-12-23'
name: Relationship Hero
nav: Providers
network: true
overview: 'Relationship Hero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Relationship Coaching, Coaching, Dating, and Consumer Services.


  Relationship Hero''s developer surface includes support, engineering blog, and 12 more developer resources.'
plans:
- name: Relationship Hero Plans Pricing
  plan_count: 0
  slug: relationship-hero-plans-pricing
random_paper: 13
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Relationship Hero Domain Security
  slug: relationship-hero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: relationship-hero
tags:
- Company
- Relationship Coaching
- Coaching
- Dating
- Consumer Services
- Y Combinator
website: https://relationshiphero.com
---
