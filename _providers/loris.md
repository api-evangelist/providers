---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://loris.ai/'', ''status'': 301, ''note'': ''declared website redirects to https://contentsquare.com/platform/conversation-intelligence/ — a different registrable domain (loris.ai -> contentsquare.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: other
  title: Contentsquare
  type: ParentCompany
  url: https://apis.io/providers/contentsquare/
- group: auth
  href: https://artifacts.apis.io/loris/security/loris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loris.ai/
- group: other
  title: ''
  type: Acquirer
  url: https://contentsquare.com/platform/conversation-intelligence/
created: '2026-07-17'
description: Loris was an AI-powered customer service and conversation intelligence platform that analyzed voice, chat, and email interactions to surface contact drivers, sentiment shifts, and quality signals for support teams. Originally a Techstars-backed startup, Loris was acquired by Contentsquare and its product has been folded into the Contentsquare Conversation Intelligence offering. The standalone loris.ai property now 301-redirects to contentsquare.com and the company no longer publishes an independent public developer API, developer portal, or API documentation surface. This profile is retained in the API Evangelist network as an acquired-company record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loris.png
layout: provider
modified: '2026-07-20'
name: Loris
nav: Providers
network: true
overview: Loris is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Service, Conversation Intelligence, Customer Experience, and Artificial Intelligence.
random_paper: 33
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.02
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loris/loris-2026-07-25T225551.png
security:
- kind: domain-security
  name: Loris Domain Security
  slug: loris-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: loris
tags:
- Company
- Customer Service
- Conversation Intelligence
- Customer Experience
- Artificial Intelligence
- Contact Center
- Acquired
website: https://loris.ai/
---
