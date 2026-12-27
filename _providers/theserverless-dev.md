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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/theserverless-dev/llms/theserverless-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theserverless-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/theserverless-dev/well-known/theserverless-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theserverless-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/theserverless-dev/hosts/theserverless-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theserverless-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/theserverless-dev/vendors/theserverless-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theserverless-dev-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theserverlessdev
- group: docs
  title: ''
  type: Documentation
  url: https://theserverless.dev/guides/page/1
- group: company
  title: ''
  type: Blog
  url: https://theserverless.dev/blog/page/1
- group: start
  title: ''
  type: GettingStarted
  url: https://theserverless.dev/guides/intro
- group: auth
  href: https://artifacts.apis.io/theserverless-dev/security/theserverless-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theserverless-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theserverless.dev/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found on the provider's site.
  evidence:
  - status: 404
    url: https://theserverless.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TheServerless.Dev provides expert consulting and development services for Cloudflare Workers, D1, R2, KV, and related serverless technologies. Their site offers deep‑dive guides, cost calculators, demos, and portfolio projects to help teams build, optimize, and scale edge‑first applications on the Cloudflare platform.
image: https://theserverless.dev/images/og-image.png
layout: provider
modified: '2026-11-26'
name: TheServerless.Dev
nav: Providers
network: true
overview: 'TheServerless.Dev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloudflare Workers, Serverless, Consulting, Guides, and Cost Calculators.


  TheServerless.Dev''s developer surface includes documentation, engineering blog, getting-started guide, and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 11.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.8
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TheServerless.Dev Domain Security
  slug: theserverless-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: theserverless-dev
tags:
- Cloudflare Workers
- Serverless
- Consulting
- Guides
- Cost Calculators
website: https://theserverless.dev/
---
