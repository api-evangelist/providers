---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    mcp_registry_listing: listed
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API for integrating custovox.ai''s customer-feedback analysis (sentiment, emotions, topics, churn and escalation signals) directly into a customer''s systems, available on the Scale and Enterprise '
  name: custovox.ai REST API
  slug: custovox-ai-rest-api
- description: Open-source (MIT) Model Context Protocol servers from custovox.ai, each installed locally from PyPI and run over stdio, for customer sentiment, emotion detection, support ticket scoring, review analys
  name: custovox.ai MCP Servers
  slug: custovox-ai-mcp-servers
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/custovox-ai/plans/custovox-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/custovox-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/custovox-ai/conformance/custovox-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/custovox-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/custovox-ai/llms/custovox-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/custovox-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/custovox-ai/mcp/custovox-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/custovox-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/custovox-ai/hosts/custovox-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/custovox-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/custovox-ai/integrations/custovox-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/custovox-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/custovox-ai/vendors/custovox-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/custovox-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/custovox-ai/packages/custovox-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/custovox-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/custovox-ai/packages/custovox-ai-packages.yml
  title: ''
  type: Packages
  url: packages/custovox-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/custovox-ai/security/custovox-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/custovox-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://custovox.ai/
- group: company
  title: ''
  type: Blog
  url: https://custovox.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://custovox.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://custovox.ai/privacy
- group: build
  title: ''
  type: Integrations
  url: https://custovox.ai/integrations
- group: operate
  title: ''
  type: FAQ
  url: https://custovox.ai/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jeremdecustovox
- group: other
  title: ''
  type: DataResidency
  url: https://custovox.ai/security-gdpr
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://custovox.ai/privacy
created: '2026-12-24'
description: custovox.ai is a French Voice of Customer analytics service, published by Corpstxt (SASU, Wambrechies, France), that analyzes customer reviews, support tickets, emails, calls and customer photos to detect sentiment, emotions, recurring topics, escalation risk and churn risk in five native languages, with data hosted in France. It offers a REST API on its Scale and Enterprise plans (documentation on request) and publishes a family of open-source local MCP servers on PyPI for sentiment, emotion, ticket scoring, review analysis, churn signals, customer photo triage and call analysis.
image: https://custovox.ai/images/linkedin_icon.png
layout: provider
mcp_servers:
- description: MCP server; 14 tools listed.
  name: custovox.ai MCP servers
  slug: custovox-ai-mcp-servers
modified: '2026-12-24'
name: custovox.ai
nav: Providers
network: true
overview: 'custovox.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Experience, Voice of Customer, Sentiment Analysis, and Churn Prediction.


  custovox.ai''s developer surface includes engineering blog, pricing, FAQ, and 16 more developer resources.'
plans:
- name: custovox.ai Plans Pricing
  plan_count: 4
  slug: custovox-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: custovox.ai Rate Limits
  slug: custovox-ai-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 19.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 63.3
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: custovox.ai Domain Security
  slug: custovox-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: custovox-ai
tags:
- Company
- Customer Experience
- Voice of Customer
- Sentiment Analysis
- Churn Prediction
- Natural Language Processing
- MCP
website: https://custovox.ai/
---
