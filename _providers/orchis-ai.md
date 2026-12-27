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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 3
  name: Orchis.ai LLC Agentic Access
  operation_count: 97
  slug: orchis-ai-agentic-access
  summary_line: 97 operations · 49 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://foundry.orchis.ai/v1
  baseurl_source: declared
  description: The Me API from Orchis.ai LLC — 16 operation(s) for me.
  name: Orchis.ai LLC Me API
  slug: orchis-ai-me-api
- baseURL: https://foundry.orchis.ai/v1
  baseurl_source: declared
  description: The Pulls API from Orchis.ai LLC — 1 operation(s) for pulls.
  name: Orchis.ai LLC Pulls API
  slug: orchis-ai-pulls-api
- baseURL: https://foundry.orchis.ai/v1
  baseurl_source: declared
  description: The Repos API from Orchis.ai LLC — 50 operation(s) for repos.
  name: Orchis.ai LLC Repos API
  slug: orchis-ai-repos-api
- baseURL: https://foundry.orchis.ai/v1
  baseurl_source: declared
  description: The Search API from Orchis.ai LLC — 4 operation(s) for search.
  name: Orchis.ai LLC Search API
  slug: orchis-ai-search-api
- baseURL: https://foundry.orchis.ai/v1
  baseurl_source: declared
  description: The Stream API from Orchis.ai LLC — 1 operation(s) for stream.
  name: Orchis.ai LLC Stream API
  slug: orchis-ai-stream-api
- baseURL: https://foundry.orchis.ai/v1
  baseurl_source: declared
  description: The Users API from Orchis.ai LLC — 1 operation(s) for users.
  name: Orchis.ai LLC Users API
  slug: orchis-ai-users-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/orchis-ai/capabilities/orchis-ai-capability-edges.yml
  title: Orchis.ai LLC Business Capability Map
  type: CapabilityMap
  url: capabilities/orchis-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/orchis-ai/agentic-access/orchis-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orchis-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/orchis-ai/rules/orchis-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/orchis-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/orchis-ai/errors/orchis-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orchis-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orchis-ai/conformance/orchis-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orchis-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orchis-ai/llms/orchis-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orchis-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/orchis-ai/well-known/orchis-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orchis-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/orchis-ai/hosts/orchis-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orchis-ai-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Orchis-ai-LLC/Konnect-EDA/releases
- group: auth
  href: https://artifacts.apis.io/orchis-ai/authentication/orchis-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orchis-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orchis-ai/security/orchis-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orchis-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orchis.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orchis.ai/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Orchis-ai-LLC
created: '2026-11-20'
description: Orchis.ai LLC builds infrastructure and developer tools that connect AI systems to real hardware and research backends. Their products include Konnect-EDA, a KiCad MCP server that lets AI design PCBs, and Nimrod, a web‑based AI research assistant. All tools run on the user’s computer with no telemetry, and the company emphasizes privacy, open‑source development, and flexible licensing.
layout: provider
modified: '2026-11-20'
name: Orchis.ai LLC
nav: Providers
network: true
overview: 'Orchis.ai LLC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Me API, Pulls API, Repos API, and 3 more. Tagged areas include Artificial Intelligence, Infrastructure, Developer Tools, Open Source, and Privacy.


  The Orchis.ai LLC catalog on APIs.io includes 1 Spectral governance ruleset.


  Orchis.ai LLC''s developer surface includes changelog, authentication, and 12 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Orchis.ai LLC API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: orchis-ai-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 48.7
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 19.0
  previous_composite: 26.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Orchis.ai LLC Authentication
  slug: orchis-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Orchis.ai LLC Domain Security
  slug: orchis-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orchis-ai
tags:
- Artificial Intelligence
- Infrastructure
- Developer Tools
- Open Source
- Privacy
website: https://orchis.ai/
---
