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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides API access to image layering service as described in documentation.
  name: ImageLayered API
  slug: imagelayered-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/imagelayered-net/plans/imagelayered-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imagelayered-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/imagelayered-net/llms/imagelayered-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imagelayered-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/imagelayered-net/well-known/imagelayered-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imagelayered-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/imagelayered-net/hosts/imagelayered-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imagelayered-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/imagelayered-net/vendors/imagelayered-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imagelayered-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/imagelayered-net/security/imagelayered-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imagelayered-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imagelayered.net
- group: docs
  title: ''
  type: Documentation
  url: https://imagelayered.net/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://imagelayered.net/pricing
- group: start
  title: ''
  type: SignUp
  url: https://imagelayered.net/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imagelayered.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imagelayered.net/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://imagelayered.net/support
coverage:
  checked: '2026-12-13'
  detail: Documentation is provided as markdown (llms.txt) but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec is available.
  evidence:
  - status: 200
    url: https://imagelayered.net/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: ImageLayered.net provides a web‑based service that converts flat design images (JPG, PNG, WebP) into layered files such as PSD, SVG, PDF and PNG stacks. Users upload a design, the system extracts live editable text, cleans the background and separates objects into up to eight transparent layers. The service offers free credits for a single text‑only rebuild and paid plans for batch processing, with API keys and an MCP server for script integration.
image: https://imagelayered.net/og.jpg
layout: provider
modified: '2026-12-13'
name: imagelayered.net
nav: Providers
network: true
overview: 'imagelayered.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Image Processing, Design Tools, and Web Service.


  imagelayered.net''s developer surface includes documentation, pricing, signup flow, support, and 9 more developer resources.'
plans:
- name: imagelayered.net Plans Pricing
  plan_count: 9
  slug: imagelayered-net-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: imagelayered.net Domain Security
  slug: imagelayered-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imagelayered-net
tags:
- Company
- Image Processing
- Design Tools
- Web Service
website: https://imagelayered.net
---
