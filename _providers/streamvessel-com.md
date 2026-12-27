---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/streamvessel-com/plans/streamvessel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/streamvessel-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/streamvessel-com/conformance/streamvessel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/streamvessel-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/streamvessel-com/hosts/streamvessel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/streamvessel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/streamvessel-com/vendors/streamvessel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/streamvessel-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://streamvessel.com/blog
- group: auth
  href: https://artifacts.apis.io/streamvessel-com/security/streamvessel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamvessel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://streamvessel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://streamvessel.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://streamvessel.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streamvessel.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streamvessel.com/tos
coverage:
  checked: '2026-11-26'
  detail: The provider's documentation pages (e.g., https://streamvessel.com/guides) are public but contain no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://streamvessel.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Stream Vessel provides a unified S3-compatible storage browser and file manager with AI‑assisted features. Users can access buckets across AWS S3, Cloudflare R2, Backblaze B2, Wasabi, MinIO and other S3‑compatible endpoints via a web UI, Chrome extension, desktop app and upcoming self‑hosted deployment. The platform offers secure key handling, sharing, role‑based access, and integration with AI tools for code and data assistance, all without requiring a separate server.
image: https://streamvessel.com/images/screens/03-clipboard.png
layout: provider
modified: '2026-11-25'
name: Stream Vessel
nav: Providers
network: true
overview: 'Stream Vessel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Storage, File Management, S3 Compatibility, AI Integration, and Cloud.


  Stream Vessel''s developer surface includes engineering blog, documentation, pricing, and 8 more developer resources.'
plans:
- name: Stream Vessel Plans Pricing
  plan_count: 4
  slug: streamvessel-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 19.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.42
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 19.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stream Vessel Domain Security
  slug: streamvessel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: streamvessel-com
tags:
- Storage
- File Management
- S3 Compatibility
- AI Integration
- Cloud
website: https://streamvessel.com/
---
