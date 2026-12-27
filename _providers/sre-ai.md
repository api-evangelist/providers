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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SRE.ai API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: SRE.ai API
  slug: sre-ai-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/sre-ai/rules/sre-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sre-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sre-ai/vocabulary/sre-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sre-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sre-ai/conformance/sre-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sre-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sre-ai/llms/sre-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sre-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/sre-ai/mcp/sre-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sre-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sre-ai/well-known/sre-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sre-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sre-ai/hosts/sre-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sre-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/sre-ai/integrations/sre-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sre-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sre-ai/vendors/sre-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sre-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.laminar.com/flow/quickstart
- group: auth
  href: https://artifacts.apis.io/sre-ai/security/sre-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sre-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sre.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sre.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.sre.ai/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sre.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sre.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sre.ai/legal/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/sreai_team
created: '2026-12-22'
description: SRE.ai builds an AI-native enterprise delivery platform for teams building on Salesforce, ServiceNow and Oracle. Its Command Center unifies DevOps workflows, deployments, change tracking and system health monitoring, while Agent Assist provides AI teammates that document, build, test, release, monitor and protect enterprise systems. The company announced a $7.2M seed round led by Salesforce Ventures. As of December 2026 its Technical Docs link (docs.sre.ai) redirects to docs.laminar.com, documentation for the Laminar platform.
image: https://cdn.prod.website-files.com/685c646acccf79d50578ca46/689e3d11ca032d07b37a4bfe_SREai_favicon-large.png
layout: provider
mcp_servers:
- description: The only MCP server SRE.ai advertises is a GitBook-hosted documentation MCP server for its technical docs. SRE.ai's "Technical Docs" link (docs.sre.ai) redirects to docs.laminar.com, whose llms.txt ad
  name: SRE.ai (Laminar) Docs MCP Server
  slug: docs-laminar-com-gitbook-mcp
modified: '2026-12-24'
name: SRE.ai
nav: Providers
network: true
overview: 'SRE.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DevOps, Salesforce, AI Agents, and Deployment Automation.


  The SRE.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  SRE.ai''s developer surface includes getting-started guide, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: SRE.ai Plans Pricing
  plan_count: 0
  slug: sre-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: SRE.ai Rate Limits
  slug: sre-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: SRE.ai API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: sre-ai-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 21.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.69
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SRE.ai Domain Security
  slug: sre-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sre-ai
tags:
- Company
- DevOps
- Salesforce
- AI Agents
- Deployment Automation
- Release Management
- Enterprise Software
website: https://www.sre.ai/
---
