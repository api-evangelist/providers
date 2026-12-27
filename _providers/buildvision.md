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
  url: https://www.buildvision.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.buildvision.io/help
- group: operate
  title: ''
  type: Support
  url: https://www.buildvision.io/help
- group: company
  title: ''
  type: Blog
  url: https://www.buildvision.io/blog
- group: start
  title: ''
  type: Login
  url: https://app.buildvision.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.buildvision.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.buildvision.io/terms-of-service
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/buildvision/trust/k1bpvqksk594v6u1f1fbm8
- group: auth
  title: ''
  type: Compliance
  url: https://app.vanta.com/buildvision/trust/k1bpvqksk594v6u1f1fbm8
- group: auth
  href: https://artifacts.apis.io/buildvision/security/buildvision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildvision-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/buildvision/well-known/buildvision-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buildvision-well-known.yml
- group: agent
  href: https://artifacts.apis.io/buildvision/llms/buildvision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buildvision-llms.txt
- group: other
  href: https://artifacts.apis.io/buildvision/compliance/buildvision-compliance.yml
  title: ''
  type: Attestations
  url: compliance/buildvision-compliance.yml
created: '2026-07-17'
description: BuildVision is an AI bid-management and equipment-procurement platform for the construction industry. It monitors email inboxes and construction plan rooms for incoming bids, extracts equipment specifications from construction documents, matches them against a company's line card, and drafts quotes with automatic conflict detection and RFI generation. Products span bid triage automation, a "spec memory" of historical engineer data, equipment quoting, and channel intelligence for OEMs. BuildVision integrates with Microsoft Outlook and BuildingConnected and offers direct API / browser-agent integration to selection software by request, but publishes no public developer API, OpenAPI, or SDK. Surfaced as a portfolio company of Norwest Venture Partners and enriched by the API Evangelist pipeline from BuildVision's public surface.
image: https://www.buildvision.io/og-image-home.svg
layout: provider
modified: '2026-07-18'
name: Buildvision
nav: Providers
network: true
overview: 'Buildvision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Technology, Procurement, and Bid Management.


  Buildvision''s developer surface includes documentation, support, engineering blog, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance: null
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
screenshot: https://apis.io/screenshots/buildvision/buildvision-2026-07-25T204052.png
security:
- kind: domain-security
  name: Buildvision Domain Security
  slug: buildvision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Buildvision Trust Center
  slug: buildvision-trust-center
  summary_line: SOC 2 Type 2
slug: buildvision
tags:
- Company
- Construction
- Construction Technology
- Procurement
- Bid Management
- Equipment
- Artificial Intelligence
website: https://www.buildvision.io/
---
