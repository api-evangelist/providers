---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/volantio/conformance/volantio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/volantio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/volantio/well-known/volantio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/volantio-well-known.yml
- group: other
  href: https://artifacts.apis.io/volantio/hosts/volantio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/volantio-hosts.yml
- group: build
  href: https://artifacts.apis.io/volantio/integrations/volantio-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/volantio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/volantio/vendors/volantio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/volantio-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.volantio.com/
- group: auth
  href: https://artifacts.apis.io/volantio/security/volantio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volantio-domain-security.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.volantio.com/news/
- group: company
  title: ''
  type: About
  url: https://www.volantio.com/company/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.volantio.com/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.volantio.com/gdpr-subprocessors/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.volantio.com/gdpr/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/volantio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/volantio-inc-/
- group: other
  title: ''
  type: X
  url: https://x.com/volantio
coverage:
  checked: '2026-12-24'
  detail: Volantio's homepage says airlines can connect Vector to their own LLM via Volantio's MCP server, but no endpoint, tool list or developer documentation is public (/docs/, /developers/, /mcp and /llms.txt all 404) and the only route in is the Request a demo / sales@volantio.com path.
  evidence:
  - status: 200
    url: https://www.volantio.com/
  - status: 404
    url: https://www.volantio.com/docs/
  - status: 404
    url: https://www.volantio.com/developers/
  - status: 404
    url: https://www.volantio.com/mcp
  - status: 404
    url: https://www.volantio.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-12-24'
description: Volantio is an Atlanta-based airline technology company, founded in 2014, that builds Vector, an agentic AI platform for demand reallocation in the post-booking window. Vector agents connect to an airline's passenger service system (Navitaire, Amadeus, Sabre) to identify oversell, disruption and revenue opportunities and move flexible passengers onto alternative flights with targeted offers. Volantio says airlines can also connect Vector to their own LLM via its MCP server, but publishes no public API or MCP documentation; access runs through a sales demo.
image: https://www.volantio.com/og-image.jpg
layout: provider
modified: '2026-12-24'
name: Volantio
nav: Providers
network: true
overview: Volantio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Airlines, Travel, Artificial Intelligence, and Revenue Management.
plans:
- name: Volantio Plans Pricing
  plan_count: 0
  slug: volantio-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Volantio Rate Limits
  slug: volantio-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 9.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Volantio Domain Security
  slug: volantio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: volantio
tags:
- Company
- Airlines
- Travel
- Artificial Intelligence
- Revenue Management
- Agents
- MCP
website: https://www.volantio.com/
---
