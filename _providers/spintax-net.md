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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: spintax-net Agentic Access
  operation_count: 41
  slug: spintax-net-agentic-access
  summary_line: 41 operations · 24 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Spintax MCP server provides tools for validating, rendering, and analyzing spintax templates via JSON-RPC.
  name: spintax-mcp
  slug: spintax-mcp
- baseURL: https://clx.cx
  baseurl_source: declared
  description: The Accounts API from spintax-net — 5 operation(s) for accounts.
  name: spintax-net Accounts API
  slug: spintax-net-accounts-api
- baseURL: https://clx.cx
  baseurl_source: declared
  description: The Billing API from spintax-net — 5 operation(s) for billing.
  name: spintax-net Billing API
  slug: spintax-net-billing-api
- baseURL: https://clx.cx
  baseurl_source: declared
  description: The Keys API from spintax-net — 2 operation(s) for keys.
  name: spintax-net Keys API
  slug: spintax-net-keys-api
- baseURL: https://clx.cx
  baseurl_source: declared
  description: The Link Hosts API from spintax-net — 2 operation(s) for link hosts.
  name: spintax-net Link Hosts API
  slug: spintax-net-link-hosts-api
- baseURL: https://clx.cx
  baseurl_source: declared
  description: The Links API from spintax-net — 4 operation(s) for links.
  name: spintax-net Links API
  slug: spintax-net-links-api
- baseURL: https://clx.cx
  baseurl_source: declared
  description: The Me API from spintax-net — 2 operation(s) for me.
  name: spintax-net Me API
  slug: spintax-net-me-api
- baseURL: https://clx.cx
  baseurl_source: declared
  description: The Partner API from spintax-net — 3 operation(s) for partner.
  name: spintax-net Partner API
  slug: spintax-net-partner-api
- baseURL: https://clx.cx
  baseurl_source: declared
  description: The Sites API from spintax-net — 4 operation(s) for sites.
  name: spintax-net Sites API
  slug: spintax-net-sites-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/spintax-net/capabilities/spintax-net-capability-edges.yml
  title: spintax-net Business Capability Map
  type: CapabilityMap
  url: capabilities/spintax-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spintax-net/agentic-access/spintax-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spintax-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/spintax-net/rules/spintax-net-rules.yml
  title: ''
  type: Spectral
  url: rules/spintax-net-rules.yml
- group: design
  href: https://artifacts.apis.io/spintax-net/json-ld/spintax-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spintax-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/spintax-net/vocabulary/spintax-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spintax-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spintax-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spintax-net/data-model/spintax-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spintax-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/spintax-net/errors/spintax-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spintax-net-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/spintax-net/llms/spintax-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spintax-net-llms.txt
- group: build
  href: https://artifacts.apis.io/spintax-net/mcp/spintax-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/spintax-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/spintax-net/mcp/spintax-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spintax-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spintax-net/well-known/spintax-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spintax-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/spintax-net/hosts/spintax-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spintax-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/spintax-net/vendors/spintax-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spintax-net-vendors.yml
- group: build
  href: https://artifacts.apis.io/spintax-net/packages/spintax-net-packages.yml
  title: ''
  type: SDKs
  url: packages/spintax-net-packages.yml
- group: build
  href: https://artifacts.apis.io/spintax-net/packages/spintax-net-packages.yml
  title: ''
  type: Packages
  url: packages/spintax-net-packages.yml
- group: auth
  href: https://artifacts.apis.io/spintax-net/security/spintax-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spintax-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spintax.net/
- group: docs
  title: ''
  type: Documentation
  url: https://spintax.net/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://spintax.net/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://spintax.net/docs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spintax.net/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/investblog/spintax
- group: other
  href: https://artifacts.apis.io/spintax-net/privacy/spintax-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spintax-net-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://spintax.net/.well-known/agent-skills/index.json
created: '2026-10-31'
description: Spintax provides a modern spintax engine, offering an open-source library and a web-based playground for generating unique content variants. The platform supports enumerations, permutations, variables, conditionals, and plurals, enabling template-based dynamic content creation at near-zero cost. Documentation includes a comprehensive syntax reference, guides for AI-assisted template authoring, and integrations for JavaScript, PHP, Python, and .NET. Users can explore examples, edit templates online, and leverage AI to craft content efficiently.
image: https://spintax.net/og-image.png
jsonld:
- class_count: 12
  name: Spintax Net Context
  property_count: 75
  slug: spintax-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at spintax.net.
  name: spintax-net MCP Server
  slug: spintax-net-mcp-yml
modified: '2026-10-31'
name: spintax-net
nav: Providers
network: true
overview: 'spintax-net publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Billing API, Keys API, and 6 more. Tagged areas include Spintax, Content Generation, Template Engine, and Open Source.


  The spintax-net catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  spintax-net''s developer surface includes documentation, API reference, getting-started guide, and 22 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: spintax-net API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 2
  slug: spintax-net-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.28
  coverage:
    artifact_dirs: 32
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 17.4
    contract_quality: 61.9
    developer_ergonomics: 41.2
    discoverability: 76.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    conformance: unknown
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spintax-net/spintax-net-2026-11-03T143635.png
security:
- kind: authentication
  name: spintax-net Authentication
  slug: spintax-net-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: spintax-net Domain Security
  slug: spintax-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spintax-net
tags:
- Spintax
- Content Generation
- Template Engine
- Open Source
website: https://spintax.net/
---
