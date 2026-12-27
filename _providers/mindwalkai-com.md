---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MindWalk Agentic Access
  operation_count: 12
  slug: mindwalkai-com-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP, no authentication) published by MindWalk Holdings Corp. with tools for describing the company, its recent and indexed SEC filings, filed document
  name: MindWalk Investor Facts MCP Server
  slug: investor-facts-mcp
- baseURL: https://agent.mindwalkai.com
  baseurl_source: declared
  description: The Dataset.jsonld API from MindWalk, for dataset.jsonld.
  name: MindWalk Dataset.jsonld API
  slug: mindwalkai-com-dataset-jsonld-api
- baseURL: https://agent.mindwalkai.com
  baseurl_source: declared
  description: The Facts.json API from MindWalk, for facts.json.
  name: MindWalk Facts.json API
  slug: mindwalkai-com-facts-json-api
- baseURL: https://agent.mindwalkai.com
  baseurl_source: declared
  description: The Facts.md API from MindWalk, for facts.md.
  name: MindWalk Facts.md API
  slug: mindwalkai-com-facts-md-api
- baseURL: https://agent.mindwalkai.com
  baseurl_source: declared
  description: The Filings API from MindWalk, for filings.
  name: MindWalk Filings API
  slug: mindwalkai-com-filings-api
- baseURL: https://agent.mindwalkai.com
  baseurl_source: declared
  description: The Filings.json API from MindWalk, for filings.json.
  name: MindWalk Filings.json API
  slug: mindwalkai-com-filings-json-api
- baseURL: https://agent.mindwalkai.com
  baseurl_source: declared
  description: The Filings.md API from MindWalk, for filings.md.
  name: MindWalk Filings.md API
  slug: mindwalkai-com-filings-md-api
- baseURL: https://agent.mindwalkai.com
  baseurl_source: declared
  description: The Llms Full.txt API from MindWalk, for llms full.txt.
  name: MindWalk Llms Full.txt API
  slug: mindwalkai-com-llms-full-txt-api
- baseURL: https://agent.mindwalkai.com
  baseurl_source: declared
  description: The Llms.txt API from MindWalk, for llms.txt.
  name: MindWalk Llms.txt API
  slug: mindwalkai-com-llms-txt-api
- baseURL: https://agent.mindwalkai.com
  baseurl_source: declared
  description: The Metrics.json API from MindWalk, for metrics.json.
  name: MindWalk Metrics.json API
  slug: mindwalkai-com-metrics-json-api
- baseURL: https://agent.mindwalkai.com
  baseurl_source: declared
  description: The Organization.jsonld API from MindWalk, for organization.jsonld.
  name: MindWalk Organization.jsonld API
  slug: mindwalkai-com-organization-jsonld-api
- baseURL: https://agent.mindwalkai.com
  baseurl_source: declared
  description: The Sitemap.xml API from MindWalk, for sitemap.xml.
  name: MindWalk Sitemap.xml API
  slug: mindwalkai-com-sitemap-xml-api
- baseURL: https://agent.mindwalkai.com
  baseurl_source: declared
  description: The .well Known API from MindWalk, for .well known.
  name: MindWalk .well Known API
  slug: mindwalkai-com-well-known-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/mindwalkai-com/agentic-access/mindwalkai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mindwalkai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mindwalkai-com/plans/mindwalkai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mindwalkai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mindwalkai-com/rules/mindwalkai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mindwalkai-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/mindwalkai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/mindwalkai-com/changelog/mindwalkai-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mindwalkai-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/mindwalkai-com/conventions/mindwalkai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mindwalkai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mindwalkai-com/lifecycle/mindwalkai-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mindwalkai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mindwalkai-com/errors/mindwalkai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mindwalkai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mindwalkai-com/conformance/mindwalkai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mindwalkai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mindwalkai-com/llms/mindwalkai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mindwalkai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mindwalkai-com/a2a/mindwalkai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mindwalkai-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/mindwalkai-com/mcp/mindwalkai-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mindwalkai-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mindwalkai-com/mcp/mindwalkai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mindwalkai-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/mindwalkai-com/hosts/mindwalkai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mindwalkai-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/mindwalkai-com/integrations/mindwalkai-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mindwalkai-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mindwalkai-com/vendors/mindwalkai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mindwalkai-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/mindwalkai-com/packages/mindwalkai-com-packages.yml
  title: ''
  type: SDKs
  url: packages/mindwalkai-com-packages.yml
- group: build
  href: https://artifacts.apis.io/mindwalkai-com/packages/mindwalkai-com-packages.yml
  title: ''
  type: Packages
  url: packages/mindwalkai-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/mindwalkai-com/security/mindwalkai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindwalkai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mindwalkai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mindwalkai.com/connect-your-assistant
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mindwalkai.com/connect-your-assistant
- group: company
  title: ''
  type: Blog
  url: https://www.mindwalkai.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.mindwalkai.com/discovery-resources/news
- group: other
  title: ''
  type: Leadership
  url: https://www.mindwalkai.com/company/leadership
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mindwalkai.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mindwalkai.com/legal/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://www.mindwalkai.com/company/contact
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.mindwalkai.com/
- group: company
  title: ''
  type: Careers
  url: https://www.mindwalkai.com/company/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mindwalkai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/mindwalkai/ticker-visibility
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mindwalkcorp/
- group: other
  title: ''
  type: X
  url: https://x.com/mindwalkcorp
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@mindwalkAI
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.mindwalkai.com/legal/privacy
created: '2026-12-23'
description: 'MindWalk Holdings Corp. (Nasdaq: HYFT, formerly ImmunoPrecise Antibodies) is a Bio-Native AI company building BioIntelligence infrastructure for life sciences: its HYFT technology powers ReefIQ, a biological data substrate, and LensAI, a reasoning and application layer for drug and antibody discovery. For developers and AI agents it publishes MindWalk Investor Facts, a read-only, no-authentication service at agent.mindwalkai.com that serves the company''s public facts, SEC filings explained in plain language and filed documents word for word, over a plain JSON/markdown HTTP API with an OpenAPI description, a remote MCP server and a signed A2A agent card.'
image: https://www.mindwalkai.com/hubfs/Home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at agent.mindwalkai.com over streamable HTTP; 14 tools listed.
  name: MindWalk Investor Facts MCP Server
  slug: mindwalk-investor-facts
modified: '2026-12-23'
name: MindWalk
nav: Providers
network: true
overview: 'MindWalk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Dataset.jsonld API, Facts.json API, Facts.md API, and 10 more. Tagged areas include Company, Artificial Intelligence, Life Sciences, Drug Discovery, and Biotechnology.


  The MindWalk catalog on APIs.io includes 1 Spectral governance ruleset.


  MindWalk''s developer surface includes changelog, documentation, getting-started guide, engineering blog, support, YouTube channel, and 30 more developer resources.'
plans:
- name: MindWalk Plans Pricing
  plan_count: 1
  slug: mindwalkai-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: MindWalk Rate Limits
  slug: mindwalkai-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: MindWalk API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: mindwalkai-com-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 12.1
      score: 15.4
      weight: 0.15
    base: 39.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.88
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 46.9
    developer_ergonomics: 41.9
    discoverability: 78.3
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: MindWalk Domain Security
  slug: mindwalkai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: hyft-investor-facts
  slug: mindwalkai-com-hyft-investor-facts
  url: https://artifacts.apis.io/mindwalkai-com/skills/mindwalkai-com-hyft-investor-facts.md
slug: mindwalkai-com
tags:
- Company
- Artificial Intelligence
- Life Sciences
- Drug Discovery
- Biotechnology
- Investor Relations
- SEC Filings
- MCP
- A2A
website: https://www.mindwalkai.com/
---
