---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: PrismClip Agentic Access
  operation_count: 33
  slug: prismclip-com-agentic-access
  summary_line: 33 operations · 18 acting
api_count: 1
apis:
- baseURL: https://prismclip.com
  baseurl_source: declared
  description: Search owned recordings and retrieve bounded transcript and visual evidence with source-relative timing.
  name: PrismClip Evidence API
  slug: prismclip-com-evidence-api
- baseURL: https://prismclip.com
  baseurl_source: declared
  description: Read durable asynchronous workflow state.
  name: PrismClip Jobs API
  slug: prismclip-com-jobs-api
- baseURL: https://prismclip.com
  baseurl_source: declared
  description: Find and create evidence-backed moments in owned projects.
  name: PrismClip Moments API
  slug: prismclip-com-moments-api
- baseURL: https://prismclip.com
  baseurl_source: declared
  description: List and inspect projects owned by the API-key account.
  name: PrismClip Projects API
  slug: prismclip-com-projects-api
- baseURL: https://prismclip.com
  baseurl_source: declared
  description: Queue cloud renders and retrieve durable output state and media.
  name: PrismClip Rendering API
  slug: prismclip-com-rendering-api
- baseURL: https://prismclip.com
  baseurl_source: declared
  description: Create projects and ingest source media through bounded uploads or authorized providers.
  name: PrismClip Sources API
  slug: prismclip-com-sources-api
- baseURL: https://prismclip.com
  baseurl_source: declared
  description: The Submissions API from PrismClip — 2 operation(s) for submissions.
  name: PrismClip Submissions API
  slug: prismclip-com-submissions-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/prismclip-com/agentic-access/prismclip-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prismclip-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/prismclip-com/rules/prismclip-com-rules.yml
  title: ''
  type: Spectral
  url: rules/prismclip-com-rules.yml
- group: design
  href: https://artifacts.apis.io/prismclip-com/vocabulary/prismclip-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prismclip-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prismclip-com/conventions/prismclip-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/prismclip-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/prismclip-com/conventions/prismclip-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prismclip-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/prismclip-com/errors/prismclip-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prismclip-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prismclip-com/conformance/prismclip-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prismclip-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prismclip-com/well-known/prismclip-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prismclip-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/prismclip-com/hosts/prismclip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prismclip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/prismclip-com/vendors/prismclip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prismclip-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://prismclip.com/developers/api
- group: auth
  href: https://artifacts.apis.io/prismclip-com/authentication/prismclip-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prismclip-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prismclip-com/security/prismclip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prismclip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prismclip.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://prismclip.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://prismclip.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://prismclip.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prismclip.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prismclip.com/privacy
created: '2026-11-21'
description: PrismClip provides a platform to create short video clips from long recordings. It uses natural‑language search to find specific moments in audio and video, offers framing, captions, and multiple output formats. Users can review complete passages, extract highlights, and generate share‑ready clips with customizable dimensions and captions. The service aims to streamline content repurposing for creators, educators, and marketers, delivering fast, searchable video editing directly in the browser.
image: https://prismclip.com/social/prismclip-og-v2.png
layout: provider
modified: '2026-11-21'
name: PrismClip
nav: Providers
network: true
overview: 'PrismClip publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Evidence API, Jobs API, Moments API, and 4 more. Tagged areas include Video Editing, AI Search, Content Creation, Software-as-a-Service, and Media.


  The PrismClip catalog on APIs.io includes 1 Spectral governance ruleset.


  PrismClip''s developer surface includes API reference, authentication, documentation, pricing, and 15 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: PrismClip API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: prismclip-com-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.29
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PrismClip Authentication
  slug: prismclip-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PrismClip Domain Security
  slug: prismclip-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prismclip-com
tags:
- Video Editing
- AI Search
- Content Creation
- Software-as-a-Service
- Media
website: https://prismclip.com/
---
