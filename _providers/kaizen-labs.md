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
- group: company
  title: ''
  type: Blog
  url: https://www.kaizenlabs.co/press/
- group: auth
  title: ''
  type: Security
  url: https://www.kaizenlabs.co/security-compliance/
- group: auth
  href: https://artifacts.apis.io/kaizen-labs/security/kaizen-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaizen-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kaizenlabs.co/
- group: company
  title: ''
  type: About
  url: https://www.kaizenlabs.co/about/
- group: company
  title: ''
  type: Careers
  url: https://www.kaizenlabs.co/careers/
- group: other
  title: ''
  type: CustomerStories
  url: https://www.kaizenlabs.co/customer-stories/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kaizenlabs.co/working-with-kaizen/
- group: start
  title: ''
  type: SignUp
  url: https://www.kaizenlabs.co/book-a-demo/
- group: operate
  title: ''
  type: Support
  url: https://www.kaizenlabs.co/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kaizenlabs.co/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-kaizen-labs
- group: company
  title: ''
  type: Twitter
  url: https://x.com/thekaizenlabs
- group: agent
  href: https://artifacts.apis.io/kaizen-labs/llms/kaizen-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaizen-labs-llms.txt
- group: auth
  href: https://artifacts.apis.io/kaizen-labs/security/kaizen-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kaizen-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kaizen-labs/security/kaizen-labs-trust-center.yml
  title: ''
  type: Compliance
  url: security/kaizen-labs-trust-center.yml
created: '2026-07-17'
description: Kaizen Labs is a New York City based govtech company founded in 2022 that builds modern, AI-native software for America's essential public services. Its modular SaaS platform helps local, state, and federal agencies replace legacy systems and deliver resident-facing digital services across recreation and facility reservations, permitting and licensing, DMV and licensing workflows, parking management, tolls, public transportation fare collection, e-billing and tax payments, citations, and judicial court services. The platform is a single, hyper-configurable framework reported to reach more than 40 million residents across 50+ agencies in 17 states. Kaizen Labs is backed by NEA, Andreessen Horowitz (a16z), Accel, 776, and Carpenter Capital. This profile was surfaced as an a16z portfolio company and enriched by the API Evangelist pipeline; Kaizen Labs delivers bespoke integrations to public-sector customers and does not publish a public developer API program at this time.
image: https://www.kaizenlabs.co/favicon.ico
layout: provider
modified: '2026-10-06'
name: Kaizen Labs
nav: Providers
network: true
overview: 'Kaizen Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GovTech, Public Sector, Government, and Civic Technology.


  Kaizen Labs'' developer surface includes engineering blog, pricing, signup flow, support, and 12 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 13.3
      score: 11.3
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaizen-labs/kaizen-labs-2026-07-25T223421.png
security:
- kind: domain-security
  name: Kaizen Labs Domain Security
  slug: kaizen-labs-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Kaizen Labs Trust Center
  slug: kaizen-labs-trust-center
  summary_line: SOC 2 Type II, HIPAA
slug: kaizen-labs
tags:
- Company
- GovTech
- Public Sector
- Government
- Civic Technology
- Public Services
- Permitting
- Licensing
- Recreation
- Payments
website: https://www.kaizenlabs.co/
---
