---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Hog platform, documented at the agents guide.
  name: Hog API
  slug: hog-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/tryhog-com/authentication/tryhog-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tryhog-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tryhog-com/llms/tryhog-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryhog-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tryhog-com/hosts/tryhog-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryhog-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryhog-com/vendors/tryhog-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryhog-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryhog.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryhog.com/privacy
- group: start
  title: ''
  type: Login
  url: https://tryhog.com/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://tryhog.com/agents
- group: auth
  href: https://artifacts.apis.io/tryhog-com/security/tryhog-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryhog-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryhog.com/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found despite probing known spec endpoints.
  evidence:
  - status: 404
    url: https://api.tryhog.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Hog provides pre‑call briefs for founders, automatically researching each prospect who books a sales call. It delivers a fact‑checked, cited brief within minutes, integrates with Calendly, MCP servers, and AI agents like Claude Code, helping sales teams understand why a prospect booked and who else is involved.
image: https://tryhog.com/opengraph-image?12e9dc8b0ec0239c
layout: provider
modified: '2026-11-27'
name: Hog
nav: Providers
network: true
overview: 'Hog is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sales, Artificial Intelligence, Automation, Prospecting, and Calendar.


  Hog''s developer surface includes authentication, getting-started guide, and 8 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 16.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 16.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hog Authentication
  slug: tryhog-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hog Domain Security
  slug: tryhog-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tryhog-com
tags:
- Sales
- Artificial Intelligence
- Automation
- Prospecting
- Calendar
website: https://tryhog.com/
---
