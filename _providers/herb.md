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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://herb.co
- group: company
  title: ''
  type: About
  url: https://herb.co/about-us
- group: company
  title: ''
  type: Blog
  url: https://herb.co/blog
- group: operate
  title: ''
  type: Support
  url: https://herb.co/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://herb.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://herb.co/tos
- group: agent
  href: https://artifacts.apis.io/herb/llms/herb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/herb-llms.txt
- group: auth
  href: https://artifacts.apis.io/herb/security/herb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/herb-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/herb/terms/herb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/herb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/herb/privacy/herb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/herb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/herb/eligibility/herb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/herb-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/herb/ai-preferences/herb-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/herb-ai-preferences.yml
created: '2026-07-17'
description: Herb (herb.co) is a leading digital media and e-commerce platform dedicated to cannabis culture, education, and lifestyle. It publishes cannabis news, strain databases, product reviews, dispensary and brand guides, deals, recipes, and city-level legalization guides, and operates the "Herb Agency" offering branding and marketing services to cannabis companies. The consumer site is built on Gatsby (React) with a GraphQL data layer, Algolia search, and a Firebase/serverless backend hosted on Netlify. Herb is backed by Bullpen Capital and was added to the API Evangelist network from that portfolio; the company exposes no public developer API program at this time, so this profile captures its published web, content, and discovery surface (llms.txt, domain security posture, and identity/link properties) rather than API artifacts.
image: https://images.herb.co/herb_share.png?w=1000
layout: provider
modified: '2026-07-19'
name: Herb
nav: Providers
network: true
overview: 'Herb is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cannabis, Media, Content, and E-Commerce.


  Herb''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/herb/herb-2026-07-25T221016.png
security:
- kind: domain-security
  name: Herb Domain Security
  slug: herb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: herb
tags:
- Company
- Cannabis
- Media
- Content
- E-Commerce
- Marketplace
- Education
- Lifestyle
website: https://herb.co
---
