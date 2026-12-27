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
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://ontora.com/blog
- group: auth
  href: https://artifacts.apis.io/ontora/security/ontora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ontora.com
- group: start
  title: ''
  type: SignUp
  url: https://app.ontora.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ontora.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ontora.com/privacy
- group: commercial
  href: https://artifacts.apis.io/ontora/terms/ontora-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ontora-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ontora/privacy/ontora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ontora-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ontora/eligibility/ontora-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ontora-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ontora/data-license/ontora-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ontora-data-license.yml
created: '2026-07-17'
description: Ontora is an AI operational-intelligence platform that runs parallel, voice-based AI-agent interviews with every employee to map how work actually gets done across operations, sales, finance, and change management. It synthesizes the roughly 80% of undocumented, tacit process knowledge that lives only in employees' heads into prioritized automation and cost-reduction roadmaps, compressing a discovery effort that traditionally takes a consulting firm months into a matter of hours. Founded in 2026 and backed by Y Combinator, Ontora targets mid-market companies of roughly 200-2,000 employees undergoing AI transformation. As of this profile the company publishes a product and app but no public API, SDK, or developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ontora.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.ontora.com over HTTP.
  name: Ontora MCP Server
  slug: ontora
modified: '2026-10-06'
name: Ontora
nav: Providers
network: true
overview: 'Ontora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Operational Intelligence, and Process Discovery.


  Ontora''s developer surface includes engineering blog, signup flow, and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.83
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/ontora/ontora-2026-08-07T190425.png
security:
- kind: domain-security
  name: Ontora Domain Security
  slug: ontora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ontora
tags:
- Company
- Artificial Intelligence
- AI Agents
- Operational Intelligence
- Process Discovery
- Enterprise
- Automation
- Y Combinator
website: https://ontora.com
---
