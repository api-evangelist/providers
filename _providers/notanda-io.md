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
    auth_clarity: false
    cli: full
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local stdio MCP server distributed on PyPI as notanda-mcp. It exposes search_literature (search OpenAlex open-access works with a DOI and persist the request, provider observation, result and hashes u
  name: Notanda MCP Server (local stdio, beta)
  slug: notanda-mcp-server
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/notanda-io/cli/notanda-io-cli.yml
  title: ''
  type: CLI
  url: cli/notanda-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/notanda-io/changelog/notanda-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/notanda-io-changelog.yml
- group: agent
  href: https://artifacts.apis.io/notanda-io/mcp/notanda-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/notanda-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/notanda-io/well-known/notanda-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notanda-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/notanda-io/hosts/notanda-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/notanda-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/notanda-io/integrations/notanda-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/notanda-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/notanda-io/vendors/notanda-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/notanda-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/notanda-io/packages/notanda-io-packages.yml
  title: ''
  type: SDKs
  url: packages/notanda-io-packages.yml
- group: build
  href: https://artifacts.apis.io/notanda-io/packages/notanda-io-packages.yml
  title: ''
  type: Packages
  url: packages/notanda-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://notanda.io/
- group: auth
  href: https://artifacts.apis.io/notanda-io/security/notanda-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notanda-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/RudiRegenwurm/Open-Access-API-Harvester#readme
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/RudiRegenwurm/Open-Access-API-Harvester
- group: operate
  title: ''
  type: Support
  url: https://github.com/RudiRegenwurm/Open-Access-API-Harvester/issues
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notanda.io/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@notanda
- group: other
  title: ''
  type: X
  url: https://x.com/notandaresearch
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://notanda.io/privacy.html
created: '2026-12-25'
description: Notanda Research is an independent evidence-infrastructure project for scientific research, built by Rudolf Kiechle, an independent developer in Germany. Its MIT-licensed Python tool (the notanda package, CLI binary harvester) searches OpenAlex, Europe PMC and Unpaywall, downloads only lawfully open-access full texts, fingerprints every file with SHA-256 and appends every request, answer and failure to a local evidence ledger kept on the researcher's own machine. A separate beta package, notanda-mcp, listed in the MCP Registry as Notanda (Beta), is a local stdio MCP server that lets an AI assistant search OpenAlex through Notanda and store each search under a verifiable evidence ID. There is no hosted API or service.
image: https://notanda.io/notanda_avatar_180.png
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 2 tools listed.
  name: Notanda (Beta) local MCP server
  slug: notanda-beta
modified: '2026-12-25'
name: Notanda Research
nav: Providers
network: true
overview: 'Notanda Research is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Open Access, Scholarly Literature, and Provenance.


  Notanda Research''s developer surface includes CLI, changelog, documentation, support, engineering blog, and 13 more developer resources.'
plans:
- name: Notanda Research Plans Pricing
  plan_count: 0
  slug: notanda-io-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 16.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 56.7
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Notanda Research Domain Security
  slug: notanda-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: notanda-io
tags:
- Company
- Research
- Open Access
- Scholarly Literature
- Provenance
- MCP
- Python
- CLI
- Open Source
website: https://notanda.io/
---
