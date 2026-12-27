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
api_count: 1
apis:
- description: GEOboom API provides endpoints for managing blurbs, deals and other resources.
  name: GEOboom API
  slug: geoboom-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/servicegraph-co/conformance/servicegraph-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/servicegraph-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/servicegraph-co/llms/servicegraph-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/servicegraph-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/servicegraph-co/well-known/servicegraph-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/servicegraph-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/servicegraph-co/hosts/servicegraph-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/servicegraph-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/servicegraph-co/vendors/servicegraph-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/servicegraph-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.geoboom.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geoboom.io/privacy
- group: start
  title: ''
  type: Login
  url: https://www.geoboom.io/signin
- group: docs
  title: ''
  type: Documentation
  url: https://www.geoboom.io/docs
- group: company
  title: ''
  type: Blog
  url: https://www.geoboom.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.geoboom.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/servicegraph-co/authentication/servicegraph-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/servicegraph-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/servicegraph-co/security/servicegraph-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servicegraph-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://servicegraph.co/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.geoboom.io/v1/openapi.json
  - status: 401
    url: https://api.geoboom.io/mcp
  - status: 401
    url: https://www.geoboom.io/api/mcp
  - status: 401
    url: https://api.geoboom.io/v1/graphql
  - status: 200
    url: https://servicegraph.co/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: GEOboom provides a platform that helps brands obtain website mentions on pages that AI‑generated answers cite. It automates outreach to publishers, prioritises editorial contacts, and tracks placement performance for in‑house SEO teams and SEO agencies seeking AI visibility. The service includes contact discovery, deal management, and monitoring of link position and anchor text.
image: https://www.geoboom.io/og.png
layout: provider
modified: '2026-11-24'
name: servicegraph-co
nav: Providers
network: true
overview: 'servicegraph-co is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO outreach, AI Visibility, Digital-PR, In‑house SEO, and SEO agencies.


  servicegraph-co''s developer surface includes documentation, engineering blog, API reference, authentication, and 10 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 19.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.31
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: servicegraph-co Authentication
  slug: servicegraph-co-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: servicegraph-co Domain Security
  slug: servicegraph-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: servicegraph-co
tags:
- SEO outreach
- AI Visibility
- Digital-PR
- In‑house SEO
- SEO agencies
website: https://servicegraph.co/
---
