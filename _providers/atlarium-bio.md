---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public read‑only MCP server providing structured aquarium and terrarium data and tools.
  name: Atlarium Habitat Database MCP
  slug: atlarium-habitat-database-mcp
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/atlarium-bio/llms/atlarium-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atlarium-bio-llms.txt
- group: agent
  href: https://artifacts.apis.io/atlarium-bio/mcp/atlarium-bio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atlarium-bio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/atlarium-bio/well-known/atlarium-bio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atlarium-bio-well-known.yml
- group: other
  href: https://artifacts.apis.io/atlarium-bio/hosts/atlarium-bio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlarium-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlarium-bio/vendors/atlarium-bio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlarium-bio-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://atlarium.bio/en/press
- group: auth
  href: https://artifacts.apis.io/atlarium-bio/security/atlarium-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlarium-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlarium.bio/
- group: docs
  title: ''
  type: Documentation
  url: https://atlarium.bio/en/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://atlarium.bio/en/guide
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atlarium.bio/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atlarium.bio/en/privacy
- group: start
  title: ''
  type: Login
  url: https://atlarium.bio/en/login
- group: commercial
  href: https://artifacts.apis.io/atlarium-bio/terms/atlarium-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlarium-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlarium-bio/privacy/atlarium-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlarium-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atlarium-bio/eligibility/atlarium-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atlarium-bio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atlarium-bio/ai-preferences/atlarium-bio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atlarium-bio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atlarium-bio/data-license/atlarium-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atlarium-bio-data-license.yml
created: '2026-11-01'
description: Atlarium is an online atlas for aquariums and terrariums, offering species profiles for fish, plants, amphibians, reptiles, and invertebrates, along with practical guides, tools, and a community for hobbyists. The platform provides a searchable catalog, detailed care parameters, equipment recommendations, and community‑driven content to help enthusiasts create and maintain healthy aquatic and terrarium habitats.
image: https://atlarium.bio/api/img/img-wm-v11/thumbnail-w128-q70.webp?src=%2Fimages%2Fbrand%2Fatlarium-logo-horizontal-v3.png&v=img-wm-v11&w=128&q=70&f=webp&p=thumbnail
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.atlarium.bio.
  name: Atlarium MCP Server
  slug: atlarium-bio-mcp-yml
modified: '2026-11-02'
name: Atlarium
nav: Providers
network: true
overview: 'Atlarium is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Aquariums, Terrariums, Species, Guides, and Community.


  Atlarium''s developer surface includes documentation, getting-started guide, and 16 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    conformance: unknown
    mcp: first-party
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
screenshot: https://apis.io/screenshots/atlarium-bio/atlarium-bio-2026-12-08T193142.png
security:
- kind: authentication
  name: Atlarium Authentication
  slug: atlarium-bio-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Atlarium Domain Security
  slug: atlarium-bio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: atlarium-bio
tags:
- Aquariums
- Terrariums
- Species
- Guides
- Community
website: https://atlarium.bio/
---
