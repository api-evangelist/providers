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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/vegvis-ai/llms/vegvis-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vegvis-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vegvis-ai/well-known/vegvis-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vegvis-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vegvis-ai/hosts/vegvis-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vegvis-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vegvis-ai/vendors/vegvis-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vegvis-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://vegvis.ai/register/
- group: company
  title: ''
  type: Newsroom
  url: https://vegvis.ai/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://vegvis.ai/changelog/
- group: auth
  href: https://artifacts.apis.io/vegvis-ai/security/vegvis-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vegvis-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vegvis.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://vegvis.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://vegvis.ai/docs/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://vegvis.ai/docs/get-started/
- group: operate
  title: ''
  type: Support
  url: https://vegvis.ai/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vegvis.ai/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://vegvis.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://vegvis.ai/blog/
- group: other
  title: ''
  type: Ownership
  url: https://vegvis.ai/ownership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vegvisai/vegvisai
coverage:
  checked: '2026-11-28'
  detail: Documentation is available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://vegvis.ai/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: VegvisAI is a Norwegian‑based open‑source platform that helps businesses become discoverable by AI assistants without paying for rankings. It provides free tools, guides, and an AI‑readable business card that indexers can use to surface services, prices, and contact information. The service runs on a neutral, open‑source guide and offers developers open standards, schema.org markup, and MCP connectors for AI agents to interact with business data. VegvisAI emphasizes privacy, open licensing, and community‑driven development.
image: https://vegvis.ai/brand/og.png
layout: provider
modified: '2026-11-27'
name: VegvisAI
nav: Providers
network: true
overview: 'VegvisAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Open Source, Schema.org, AI Integration, and Public Services.


  VegvisAI''s developer surface includes signup flow, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 18.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VegvisAI Domain Security
  slug: vegvis-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vegvis-ai
tags:
- Open Source
- Schema.org
- AI Integration
- Public Services
website: https://vegvis.ai/
---
