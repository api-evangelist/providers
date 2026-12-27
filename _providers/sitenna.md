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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sitenna/security/sitenna-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sitenna-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sitenna/security/sitenna-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sitenna-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/sitenna/integrations/sitenna-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sitenna-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/sitenna/conformance/sitenna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sitenna-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sitenna/llms/sitenna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitenna-llms.txt
- group: auth
  href: https://artifacts.apis.io/sitenna/well-known/sitenna-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sitenna-app-security.txt
- group: agent
  href: https://artifacts.apis.io/sitenna/well-known/sitenna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sitenna-well-known.yml
- group: other
  href: https://artifacts.apis.io/sitenna/hosts/sitenna-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sitenna-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sitenna/security/sitenna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitenna-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitenna.com/
- group: start
  title: ''
  type: Login
  url: https://app.sitenna.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sitenna.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://sitenna.com/news/
- group: operate
  title: ''
  type: Support
  url: https://sitenna.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sitenna/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sitenna.com/privacy-policy/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://app.sitenna.com/mcp
  - status: 200
    url: http://www.sitenna.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sitenna (Satara Technologies, Inc., dba Sitenna, with UK and Irish subsidiaries) provides an infrastructure project and asset management platform for telecom, tower, fiber, energy, EV charging and utility teams, covering site acquisition, site control, project management, asset management, site marketing and leasing operations in one system of record. In November 2026 it launched the Sitenna MCP Connector, a hosted OAuth connector that lets Claude, ChatGPT, Gemini, Copilot and other MCP-ready AI tools query and update a customer's Sitenna program data within each user's role; it is available to Enterprise customers and its endpoint and tools are not publicly documented. Sitenna publishes no public REST API reference.
image: https://sitenna.com/wp-content/uploads/2026/04/BAnner.avif
layout: provider
modified: '2026-12-23'
name: Sitenna
nav: Providers
network: true
overview: 'Sitenna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Infrastructure Management, Asset Management, Project Management, Telecommunications, and Energy.


  Sitenna''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 13.2
      score: 26.1
      weight: 0.15
    base: 15.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sitenna Domain Security
  slug: sitenna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sitenna Vulnerability Disclosure
  slug: sitenna-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sitenna
tags:
- Infrastructure Management
- Asset Management
- Project Management
- Telecommunications
- Energy
- Utilities
- Leasing Operations
- Site Acquisition
- MCP
- Y Combinator
website: https://sitenna.com/
---
