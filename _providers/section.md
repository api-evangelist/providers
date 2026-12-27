---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sectionai.com/pricing
- group: commercial
  href: https://artifacts.apis.io/section/plans/section-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/section-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/section/security/section-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/section-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sectionai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sectionai.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.sectionai.com
- group: start
  title: ''
  type: SignUp
  url: https://www.sectionai.com/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://app.sectionai.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sectionai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sectionai.com/privacy
- group: commercial
  href: https://artifacts.apis.io/section/terms/section-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/section-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/section/privacy/section-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/section-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/section/eligibility/section-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/section-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/section/ai-preferences/section-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/section-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/section/data-license/section-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/section-data-license.yml
created: '2026-07-17'
description: Section AI (formerly Section School) is an enterprise AI training and adoption platform that helps large organizations turn AI investment into measurable workforce transformation and ROI. Its two products are Section HQ, a command center for Heads of AI to track usage, measure "AI fitness," surface real-time insights, and manage transformation roadmaps; and Section Coach, personalized AI coaching that delivers skills training, certification programs, and workflow identification to employees and teams. Section also runs AI transformation planning, leadership coaching, AI strategy support, workflow automation, and agentic AI workshops for enterprises of 100+ employees, with customers including Johnson & Johnson, Nike, Okta, Unilever, Mercer, and Publicis. Backed by General Catalyst and led by founder Greg Shove. As of this profile the company exposes a web/app product surface (app.sectionai.com) but publishes no public developer API, OpenAPI, or documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/section.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sectionai.com over HTTP.
  name: Section AI MCP Server
  slug: section
modified: '2026-07-21'
name: Section AI
nav: Providers
network: true
overview: 'Section AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Training, Enterprise Software, and Learning and Development.


  Section AI''s developer surface includes pricing, engineering blog, support, signup flow, and 11 more developer resources.'
plans:
- name: Section AI Plans Pricing
  plan_count: 10
  slug: section-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 21.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.13
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 21.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/section/section-2026-09-02T154714.png
security:
- kind: domain-security
  name: Section AI Domain Security
  slug: section-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: section
tags:
- Company
- Artificial Intelligence
- AI Training
- Enterprise Software
- Learning and Development
- Upskilling
- Workforce Transformation
- Software-as-a-Service
website: https://www.sectionai.com/
---
