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
- group: design
  href: https://artifacts.apis.io/timalens-com/conformance/timalens-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/timalens-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/timalens-com/llms/timalens-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timalens-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/timalens-com/well-known/timalens-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timalens-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/timalens-com/hosts/timalens-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timalens-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/timalens-com/vendors/timalens-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/timalens-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/timalens-com/security/timalens-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timalens-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timalens.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://video.timalens.com/login
- group: start
  title: ''
  type: Login
  url: https://video.timalens.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://video.timalens.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://video.timalens.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://video.timalens.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://video.timalens.com/terms
coverage:
  checked: '2026-11-26'
  detail: Provider documentation pages are HTML only with no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://video.timalens.com/login
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TimaLens provides an AI-powered whiteboard explainer video generator that transforms prompts, scripts, documents, and audio into clear, synchronized whiteboard videos with natural voiceover and scene‑by‑scene control. The platform enables creators to produce engaging explainer content quickly, leveraging AI to automate drawing, narration, and timing, suitable for marketing, education, and internal communications.
image: https://video.timalens.com/opengraph-image.png
layout: provider
modified: '2026-11-26'
name: TimaLens
nav: Providers
network: true
overview: 'TimaLens is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Explainer, Whiteboard, and Automation.


  TimaLens'' developer surface includes getting-started guide, pricing, support, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 18.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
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
  previous_composite: 18.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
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
security:
- kind: domain-security
  name: TimaLens Domain Security
  slug: timalens-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: timalens-com
tags:
- Artificial Intelligence
- Video
- Explainer
- Whiteboard
- Automation
website: https://timalens.com/
---
