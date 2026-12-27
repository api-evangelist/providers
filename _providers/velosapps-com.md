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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/velosapps-com/llms/velosapps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/velosapps-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/velosapps-com/well-known/velosapps-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/velosapps-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/velosapps-com/hosts/velosapps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/velosapps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/velosapps-com/vendors/velosapps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/velosapps-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.velosapps.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.velosapps.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.velosapps.com/blog/
- group: auth
  href: https://artifacts.apis.io/velosapps-com/security/velosapps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/velosapps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://velosapps.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.velosapps.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.velosapps.com/api/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.velosapps.com/#pricing
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.velosapps.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Velos provides an AI-powered platform that creates consistent characters across video reels. Users can generate images, short clips, and Hinglish voiceovers that maintain the same appearance and sound for each character. The service offers a free tier with 20 credits and paid plans starting at $8 per month for additional credits, enabling creators to produce scalable video content without needing separate assets for each scene.
image: https://www.velosapps.com/og-characters.jpg
layout: provider
modified: '2026-11-27'
name: Velos
nav: Providers
network: true
overview: 'Velos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Content Creation, Software-as-a-Service, and Platform.


  Velos'' developer surface includes engineering blog, documentation, pricing, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Velos Domain Security
  slug: velosapps-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: velosapps-com
tags:
- Artificial Intelligence
- Video
- Content Creation
- Software-as-a-Service
- Platform
website: https://velosapps.com/
---
