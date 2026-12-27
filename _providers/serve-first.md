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
  type: Website
  url: https://servefirst.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://servefirst.co.uk/blog/
- group: company
  title: ''
  type: News
  url: https://servefirst.co.uk/news/
- group: operate
  title: ''
  type: Support
  url: https://servefirst.co.uk/contact-us/
- group: start
  title: ''
  type: Login
  url: https://app.servefirst.co.uk/user/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://servefirst.co.uk/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://servefirst.co.uk/cookies-policy/
- group: auth
  href: https://artifacts.apis.io/serve-first/security/serve-first-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/serve-first-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.sprinto.com/trust-center/view/4a60de1c-ac87-4d00-8e80-344d8351c126
- group: auth
  href: https://artifacts.apis.io/serve-first/security/serve-first-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serve-first-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/serve-first/llms/serve-first-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serve-first-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/serve-first-cx
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/servefirstcx
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/servefirstcx/
- group: other
  href: https://artifacts.apis.io/serve-first/privacy/serve-first-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/serve-first-privacy-policy.yml
created: '2026-07-17'
description: Serve First is a UK-based AI-driven customer experience (CX) platform that unifies reviews, surveys, receipts, in-location feedback terminals, operational audits, and mystery shopping into a single dashboard. It turns real-time customer feedback into role-based, actionable insight, with sentiment analysis and unified reporting across retail, hospitality, facilities management, health & wellness, and franchise businesses. Serve First also provides Client Connect journey/workflow automation and Martyn's Law public-protection compliance management. Serve First does not currently publish a public developer API or OpenAPI specification; this profile captures company identity plus verified security and compliance posture (SOC 2 and ISO 27001 via a Sprinto-hosted trust center).
image: https://servefirst.co.uk/wp-content/uploads/2025/10/Untitled-design-23.png
layout: provider
modified: '2026-07-21'
name: Serve First
nav: Providers
network: true
overview: 'Serve First is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Experience, Customer Feedback, Voice of the Customer, and Mystery Shopping.


  Serve First''s developer surface includes engineering blog, product news, support, and 12 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 12.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.42
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/serve-first/serve-first-2026-10-11T193246.png
security:
- kind: domain-security
  name: Serve First Domain Security
  slug: serve-first-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Serve First Trust Center
  slug: serve-first-trust-center
  summary_line: SOC 2, ISO 27001
slug: serve-first
tags:
- Company
- Customer Experience
- Customer Feedback
- Voice of the Customer
- Mystery Shopping
- Surveys
- Analytics
- Artificial Intelligence
- Retail
- Hospitality
website: https://servefirst.co.uk/
---
