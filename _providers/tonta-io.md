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
    mcp_server: documented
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: File upload API allowing multipart uploads with API key, image variant generation, CDN URLs, and embeddable widget.
  name: Upload API
  slug: upload-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/tonta-io/plans/tonta-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tonta-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tonta-io/llms/tonta-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tonta-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/tonta-io/mcp/tonta-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tonta-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tonta-io/well-known/tonta-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tonta-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tonta-io/hosts/tonta-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tonta-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tonta-io/vendors/tonta-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tonta-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://tonta.io/support/
- group: auth
  title: ''
  type: Security
  url: https://tonta.io/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tonta.io/changelog/
- group: auth
  href: https://artifacts.apis.io/tonta-io/security/tonta-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tonta-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tonta-io/security/tonta-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tonta-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tonta.io
- group: docs
  title: ''
  type: Documentation
  url: https://tonta.io/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://tonta.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://tonta.io/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tonta.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tonta.io/terms/
coverage:
  checked: '2026-12-07'
  detail: Docs page loads a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://hub.tonta.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-07'
description: Tonta provides Devani CDN, an upload infrastructure service that lets developers add file uploads to their sites with automatic image resizing, watermarking, WebP conversion, XMP metadata handling, and global CDN delivery without managing storage buckets. The platform offers multipart upload support with API keys, image variant generation, and embeddable widgets. A free plan is available, and the service includes a dashboard for managing uploaders, domain allow‑lists, and security settings.
layout: provider
mcp_servers:
- description: Remote MCP server at hub.tonta.io.
  name: Tonta MCP Server
  slug: tonta-io-mcp-yml
modified: '2026-12-07'
name: Tonta
nav: Providers
network: true
overview: 'Tonta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CDN and Upload Infrastructure.


  Tonta''s developer surface includes support, changelog, documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Tonta Plans Pricing
  plan_count: 6
  slug: tonta-io-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 22.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tonta Domain Security
  slug: tonta-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tonta Vulnerability Disclosure
  slug: tonta-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: tonta-io
tags:
- CDN
- Upload Infrastructure
website: https://tonta.io
---
