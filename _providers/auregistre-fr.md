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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://auregistre.fr/api
  baseurl_source: declared
  description: 'Read-only access by SIREN. There is deliberately no search endpoint: see the documentation for why.'
  name: Auregistre Company API
  slug: auregistre-fr-company-api
- baseURL: https://auregistre.fr/api
  baseurl_source: declared
  conformant_ops: 2
  description: Aggregate counts of insolvency openings, over the scopes the website already publishes as pages.
  name: Auregistre Insolvency API
  slug: auregistre-fr-insolvency-api
- baseURL: https://auregistre.fr/api
  baseurl_source: declared
  description: What the gazette published on companies you already track. It takes identifiers, never criteria, so it is not a search either.
  name: Auregistre Watch API
  slug: auregistre-fr-watch-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/auregistre-fr/capabilities/auregistre-fr-capability-edges.yml
  title: Auregistre Business Capability Map
  type: CapabilityMap
  url: capabilities/auregistre-fr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/auregistre-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/auregistre-fr/llms/auregistre-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auregistre-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/auregistre-fr/mcp/auregistre-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/auregistre-fr-mcp.yml
- group: other
  href: https://artifacts.apis.io/auregistre-fr/hosts/auregistre-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auregistre-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/auregistre-fr/vendors/auregistre-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auregistre-fr-vendors.yml
- group: build
  href: https://artifacts.apis.io/auregistre-fr/packages/auregistre-fr-packages.yml
  title: ''
  type: SDKs
  url: packages/auregistre-fr-packages.yml
- group: build
  href: https://artifacts.apis.io/auregistre-fr/packages/auregistre-fr-packages.yml
  title: ''
  type: Packages
  url: packages/auregistre-fr-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/auregistre
- group: auth
  href: https://artifacts.apis.io/auregistre-fr/security/auregistre-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auregistre-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auregistre.fr/
created: '2026-11-02'
description: Auregistre provides historical data on French companies from the official commercial register. Users can search for any enterprise, view changes in directors, headquarters, financial statements, and procedural events since its creation or from 2008 for older records. The service aggregates official bulletins and the Sirene directory under an open licence, offering alerts via email for updates on monitored entities.
image: https://auregistre.fr/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at auregistre.fr.
  name: Auregistre MCP Server
  slug: auregistre-fr-mcp-yml
modified: '2026-11-02'
name: Auregistre
nav: Providers
network: true
overview: 'Auregistre publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Company API, Insolvency API, and Watch API. Tagged areas include Company, Data, French, Registry, and Historical.'
random_paper: 24
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 24.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.42
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 57.3
    developer_ergonomics: 8.7
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/auregistre-fr/auregistre-fr-2026-12-08T193313.png
security:
- kind: domain-security
  name: Auregistre Domain Security
  slug: auregistre-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: company-timeline
  slug: auregistre-fr-company-timeline
  url: https://artifacts.apis.io/auregistre-fr/skills/auregistre-fr-company-timeline.md
slug: auregistre-fr
tags:
- Company
- Data
- French
- Registry
- Historical
website: https://auregistre.fr/
---
