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
  type: BlogRSS
  url: https://ellipsus.com/blog/atom.xml
- group: company
  title: ''
  type: Website
  url: https://ellipsus.com
- group: start
  title: ''
  type: SignUp
  url: https://account.ellipsus.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://write.ellipsus.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://ellipsus.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://ellipsus.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.ellipsus.com
- group: operate
  title: ''
  type: Support
  url: mailto:support@ellipsus.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ellipsus.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ellipsus.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ellipsus.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/ellipsus/security/ellipsus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ellipsus-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ellipsus/terms/ellipsus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ellipsus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ellipsus/privacy/ellipsus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ellipsus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ellipsus/eligibility/ellipsus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ellipsus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ellipsus/ai-preferences/ellipsus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ellipsus-ai-preferences.yml
created: '2026-07-17'
description: Ellipsus is a collaborative writing platform built for creative and fiction writers, combining a modern text editor with granular, Git-style version control so authors can draft, branch, share, and merge work together across devices. Founded in 2022 and operated by a small distributed team across Berlin (Germany), Madrid (Spain), and Szczecin (Poland), the product threads collaboration through every stage of writing — organizing drafts, discussing feedback, tracking changes, and preserving public version history — with a writers-first, artist-ownership, anti-AI-generated-content stance. Ellipsus offers a free tier and a paid Plus license, and is backed by Speedinvest. It is added to the API Evangelist network as a company profile; no public developer API surface was found during enrichment.
image: https://ellipsus.com/share-image.jpg
layout: provider
modified: '2026-10-06'
name: Ellipsus
nav: Providers
network: true
overview: 'Ellipsus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaborative Writing, Writing Tools, Content Creation, and Version Control.


  Ellipsus'' developer surface includes signup flow, pricing, engineering blog, support, and 12 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ellipsus/ellipsus-2026-07-25T213152.png
security:
- kind: domain-security
  name: Ellipsus Domain Security
  slug: ellipsus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ellipsus
tags:
- Company
- Collaborative Writing
- Writing Tools
- Content Creation
- Version Control
- Productivity
- Software-as-a-Service
website: https://ellipsus.com
---
