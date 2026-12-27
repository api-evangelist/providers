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
api_count: 1
apis:
- description: Moxtra's REST API for building embedded collaboration experiences, covering users, binders (workspaces), pages, messages, files, meetings, todos, signatures, and webhooks. Authentication uses OAuth 2.
  name: Moxtra REST API
  slug: rest-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/moxtra/security/moxtra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moxtra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moxtra/security/moxtra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moxtra-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Moxtra
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moxtra
- group: company
  title: ''
  type: Website
  url: https://www.moxo.com
- group: company
  title: ''
  type: Legacy Website
  url: https://www.moxtra.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.moxtra.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.moxo.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://developer.moxtra.com/
- group: company
  title: ''
  type: Blog
  url: https://www.moxo.com/blog
- group: other
  href: https://artifacts.apis.io/moxtra/compliance/moxtra-compliance.yml
  title: ''
  type: Attestations
  url: compliance/moxtra-compliance.yml
created: '2026-05-11'
description: Moxtra (now operating as Moxo) is a contextual collaboration and customer engagement platform that lets businesses embed chat, video meetings, voice calls, file sharing, e-signature, digital workflows, and binder-based collaboration into their own mobile and web applications via SDKs and REST APIs. The Moxtra Developer Portal exposes 200+ REST API endpoints for managing users, binders (workspaces), messages, files, meetings, todos, and notifications. Authentication uses OAuth 2.0 access tokens issued against the Moxtra (or self-branded GroupHour) authorization server.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moxtra.png
layout: provider
modified: '2026-05-11'
name: Moxtra
nav: Providers
network: true
overview: 'Moxtra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Customer Engagement, Messaging, Video Conferencing, and Workflows.


  Moxtra''s developer surface includes documentation, pricing, signup flow, engineering blog, and 7 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.85
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moxtra/moxtra-2026-06-20T185836.png
security:
- kind: domain-security
  name: Moxtra Domain Security
  slug: moxtra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Moxtra Trust Center
  slug: moxtra-trust-center
  summary_line: GDPR, SOC 2
slug: moxtra
tags:
- Collaboration
- Customer Engagement
- Messaging
- Video Conferencing
- Workflows
- Embedded SDK
- Communications
website: https://www.moxo.com
---
