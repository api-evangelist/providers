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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Transportli Agentic Access
  operation_count: 5
  slug: transportli-com-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://app.transportli.com
  baseurl_source: declared
  description: The Estimates API from Transportli — 1 operation(s) for estimates.
  name: Transportli Estimates API
  slug: transportli-com-estimates-api
- baseURL: https://app.transportli.com
  baseurl_source: declared
  description: The Requests API from Transportli — 4 operation(s) for requests.
  name: Transportli Requests API
  slug: transportli-com-requests-api
artifact_total: 7
asyncapis:
- description: ''
  name: Transportli Com Webhooks
  slug: transportli-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/transportli-com/capabilities/transportli-com-capability-edges.yml
  title: Transportli Business Capability Map
  type: CapabilityMap
  url: capabilities/transportli-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/transportli-com/agentic-access/transportli-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transportli-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/transportli-com/rules/transportli-com-rules.yml
  title: ''
  type: Spectral
  url: rules/transportli-com-rules.yml
- group: design
  href: https://artifacts.apis.io/transportli-com/asyncapi/transportli-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/transportli-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/transportli-com/conventions/transportli-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/transportli-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/transportli-com/conventions/transportli-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/transportli-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/transportli-com/errors/transportli-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transportli-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transportli-com/conformance/transportli-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transportli-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transportli-com/llms/transportli-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transportli-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/transportli-com/well-known/transportli-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transportli-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/transportli-com/hosts/transportli-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transportli-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transportli.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transportli.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.transportli.com/login
- group: company
  title: ''
  type: Blog
  url: https://transportli.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/transportli
- group: auth
  href: https://artifacts.apis.io/transportli-com/authentication/transportli-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transportli-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/transportli-com/security/transportli-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transportli-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transportli.com
- group: docs
  title: ''
  type: Documentation
  url: https://transportli.com/auto-transport/car-shipping-api/
created: '2026-11-24'
description: Transportli is a freight marketplace serving automotive businesses, offering live pricing and carrier bidding for LTL freight, auto transport, and expedited shipments across the United States. The API provides price estimates without a key and, with an API key, enables creation of shipping requests that carriers bid on, supporting booking and payment workflows.
image: https://transportli.com/wp-content/uploads/2026/10/transportli-social-share.jpg
layout: provider
modified: '2026-11-24'
name: Transportli
nav: Providers
network: true
overview: 'Transportli publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Estimates API and Requests API. Tagged areas include Freight, Automotive, Shipping, and LTL.


  The Transportli catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Transportli''s developer surface includes engineering blog, authentication, documentation, and 17 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Transportli API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: transportli-com-rules
score:
  band: thin
  composite: 36.7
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
    base: 36.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.73
  coverage:
    artifact_dirs: 19
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 61.2
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
  name: Transportli Authentication
  slug: transportli-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Transportli Domain Security
  slug: transportli-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transportli-com
tags:
- Freight
- Automotive
- Shipping
- LTL
website: https://transportli.com
---
