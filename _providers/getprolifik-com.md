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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Operate Prolifik without the dashboard, manage brands, content sources, AI Studio media, influencers, clipping, and publishing.
  name: Prolifik Public API
  slug: prolifik-public-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/getprolifik-com/vendors/getprolifik-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getprolifik-com-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/getprolifik-com/plans/getprolifik-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getprolifik-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getprolifik-com/vocabulary/getprolifik-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getprolifik-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getprolifik-com/conformance/getprolifik-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getprolifik-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getprolifik-com/llms/getprolifik-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getprolifik-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getprolifik-com/well-known/getprolifik-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getprolifik-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getprolifik-com/hosts/getprolifik-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getprolifik-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getprolifik.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getprolifik.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getprolifik.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://getprolifik.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://getprolifik.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://getprolifik.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://getprolifik.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/getprolifik-com/security/getprolifik-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getprolifik-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getprolifik.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.getprolifik.com/mcp
  - status: 200
    url: https://getprolifik.com/
  reason: partner-login
  state: gated
created: '2026-11-10'
description: Prolifik offers AI-powered short-form video creation for platforms like TikTok, Instagram Reels, and YouTube Shorts. Users can input a link or script, and the service automatically generates, captions, edits, and posts videos across multiple formats. Features include AI Clipper, scheduling, faceless reels, and various video formats, with a free trial and paid plans starting at €15 per month.
image: https://getprolifik.com/og-image-v2.jpg
layout: provider
modified: '2026-11-10'
name: Prolifik
nav: Providers
network: true
overview: 'Prolifik is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Automation, Short-form, and Marketing.


  Prolifik''s developer surface includes pricing, documentation, engineering blog, getting-started guide, API reference, and 11 more developer resources.'
plans:
- name: Prolifik Plans Pricing
  plan_count: 4
  slug: getprolifik-com-plans-pricing
random_paper: 28
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 26.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.72
  coverage:
    artifact_dirs: 15
    catalog_earned: 50.3
    catalog_earned_first_party: 12.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 26.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getprolifik-com/getprolifik-com-2026-12-08T212144.png
security:
- kind: domain-security
  name: Prolifik Domain Security
  slug: getprolifik-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getprolifik-com
tags:
- Artificial Intelligence
- Video
- Automation
- Short-form
- Marketing
- Company
website: https://getprolifik.com/
---
