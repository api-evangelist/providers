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
- group: other
  href: https://artifacts.apis.io/quippy/hosts/quippy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quippy-hosts.yml
- group: build
  href: https://artifacts.apis.io/quippy/integrations/quippy-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quippy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/quippy/vendors/quippy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quippy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quippy/security/quippy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quippy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quippyapp.com
- group: company
  title: ''
  type: Blog
  url: https://quippyapp.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://quippyapp.com/rss.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quippyapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quippyapp.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/quippyapp
- group: other
  title: ''
  type: X
  url: https://x.com/therealquippy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://quippyapp.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://quippyapp.com/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://quippyapp.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Quippy is a consumer iOS/Android social-skills practice app whose site (quippyapp.com) links only Mission, Blog, Careers, legal pages and app-store badges; developer paths such as /developers, /api and /docs return 404 and api.quippyapp.com answers 404 at its root.
  evidence:
  - status: 200
    url: https://quippyapp.com
  - status: 404
    url: https://quippyapp.com/developers
  - status: 404
    url: https://quippyapp.com/docs
  - status: 404
    url: https://quippyapp.com/api
  - status: 404
    url: https://api.quippyapp.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Quippy, from Quippy App, Inc., is a consumer mobile app for iOS and Android that bills itself as "the gym, but for your social life": a personalized daily curriculum of short, AI-driven practice conversations (by voice or text) with feedback and follow-up drills for hard social moments such as openers, invites, first dates and reconnecting. Backed by Y Combinator. Quippy publishes no public API, developer documentation or SDK; its machine-readable public surface is its website, blog RSS feed and legal pages.'
image: https://quippyapp.com/og/quippy-social-preview-v5.webp
layout: provider
modified: '2026-12-23'
name: Quippy
nav: Providers
network: true
overview: 'Quippy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Mobile App, Artificial Intelligence, and Social Skills.


  Quippy''s developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Quippy Plans Pricing
  plan_count: 0
  slug: quippy-plans-pricing
random_paper: 0
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 18.4
      score: 22.4
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.28
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quippy Domain Security
  slug: quippy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: quippy
tags:
- Company
- Consumer
- Mobile App
- Artificial Intelligence
- Social Skills
- Personal Development
- Education
website: https://quippyapp.com
---
