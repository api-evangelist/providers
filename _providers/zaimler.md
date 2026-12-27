---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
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
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol endpoint on the zaimler Platform Documentation site, protected by OAuth 2.0 (authorization code with PKCE, client credentials, dynamic client registration) with the scope
  name: zaimler Documentation MCP
  slug: zaimler-documentation-mcp
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/zaimler/mcp/zaimler-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zaimler-mcp.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.zaimler.ai/
- group: auth
  href: https://artifacts.apis.io/zaimler/authentication/zaimler-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zaimler-authentication.yml
- group: agent
  href: https://artifacts.apis.io/zaimler/llms/zaimler-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zaimler-llms.txt
- group: agent
  href: https://artifacts.apis.io/zaimler/well-known/zaimler-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zaimler-well-known.yml
- group: other
  href: https://artifacts.apis.io/zaimler/hosts/zaimler-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zaimler-hosts.yml
- group: build
  href: https://artifacts.apis.io/zaimler/integrations/zaimler-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zaimler-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zaimler/vendors/zaimler-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zaimler-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zaimler/security/zaimler-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zaimler-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zaimler/security/zaimler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaimler-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zaimler.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.zaimler.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zaimler.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zaimler.ai/terms-of-service
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zaimler.ai/
- group: company
  title: ''
  type: About
  url: https://www.zaimler.ai/about
- group: company
  title: ''
  type: Careers
  url: https://www.zaimler.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.zaimler.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zaimler
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zaimler
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.zaimler.ai/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.zaimler.ai/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://docs.zaimler.ai/mcp
  - status: 401
    url: https://app.zaimler.ai/api/graphql
  - status: 401
    url: https://app.zaimler.ai/mcp
  - status: 200
    url: https://www.zaimler.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'zaimler (Zaimler, Inc., founded 2025, headquartered in San Mateo with engineering in Bangalore) builds an operational context layer for enterprise AI: it infers a governed ontology across a company''s existing data platforms such as Snowflake, Databricks and BigQuery, and lets people, applications and AI agents query it over a web console, API, SDK, CLI, JDBC or MCP, with role- and attribute-based policy enforced per request. The platform deploys inside the customer''s own VPC or on-prem, so its API and MCP surfaces are tenant-deployed; the public documentation site is access-code gated.'
image: https://www.zaimler.ai/og-image.webp
layout: provider
mcp_servers:
- description: 'zaimler advertises a remote MCP endpoint on its documentation host (docs.zaimler.ai/mcp), protected by an OAuth authorization server whose only published scope is mcp:search -- a documentation-search '
  name: zaimler MCP
  slug: zaimler-mcp
modified: '2026-12-24'
name: zaimler
nav: Providers
network: true
overview: 'zaimler is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Knowledge Graph, and Ontology.


  zaimler''s developer surface includes authentication, engineering blog, documentation, and 19 more developer resources.'
plans:
- name: zaimler Plans Pricing
  plan_count: 0
  slug: zaimler-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: zaimler Rate Limits
  slug: zaimler-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 15.1
      score: 25.3
      weight: 0.15
    base: 18.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: zaimler Authentication
  slug: zaimler-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: zaimler Domain Security
  slug: zaimler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: zaimler Trust Center
  slug: zaimler-trust-center
  summary_line: SOC 2 Type II, ISO 27001
slug: zaimler
tags:
- Company
- Artificial Intelligence
- AI Agents
- Knowledge Graph
- Ontology
- Data Governance
- MCP
- Enterprise Data
website: https://www.zaimler.ai/
---
