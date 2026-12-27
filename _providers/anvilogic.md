---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Anvilogic MCP Server is the platform's Model Context Protocol surface, letting AI agents and MCP clients call Anvilogic platform tools against a customer's security graph, detections, searches, an
  name: Anvilogic MCP Server
  slug: mcp
- description: 'The OAuth 2.1 authorization surface for the Anvilogic platform, advertised at the RFC 8414 /.well-known/oauth-authorization-server document on secure.anvilogic.com. It supports the authorization_code '
  name: Anvilogic Platform Authorization API
  slug: authorization
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/anvilogic/plans/anvilogic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anvilogic-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.anvilogic.com/learn/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.anvilogic.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://public-docs.anvilogic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://public-docs.anvilogic.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://public-docs.anvilogic.com/get-started/onboarding-guide
- group: company
  title: ''
  type: Blog
  url: https://www.anvilogic.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anvilogic-forge
- group: start
  title: ''
  type: SignUp
  url: https://secure.anvilogic.com/login
- group: start
  title: ''
  type: Login
  url: https://secure.anvilogic.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://public-docs.anvilogic.com/get-started/ai-operating-system-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anvilogic.com/legal/msa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anvilogic.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.anvilogic.com/demo
- group: operate
  title: ''
  type: StatusPage
  url: https://status.anvilogic.com/
- group: auth
  href: https://artifacts.apis.io/anvilogic/security/anvilogic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anvilogic-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.anvilogic.com/
- group: agent
  href: https://artifacts.apis.io/anvilogic/well-known/anvilogic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anvilogic-well-known.yml
- group: agent
  href: https://artifacts.apis.io/anvilogic/mcp/anvilogic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anvilogic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/anvilogic/llms/anvilogic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anvilogic-llms.txt
- group: auth
  href: https://artifacts.apis.io/anvilogic/authentication/anvilogic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anvilogic-authentication.yml
- group: build
  href: https://artifacts.apis.io/anvilogic/packages/anvilogic-packages.yml
  title: ''
  type: Packages
  url: packages/anvilogic-packages.yml
- group: design
  href: https://artifacts.apis.io/anvilogic/conformance/anvilogic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anvilogic-conformance.yml
- group: design
  href: https://artifacts.apis.io/anvilogic/lifecycle/anvilogic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anvilogic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anvilogic/conventions/anvilogic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anvilogic-conventions.yml
- group: auth
  href: https://artifacts.apis.io/anvilogic/security/anvilogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anvilogic-domain-security.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/anvilogic_stock/
- group: commercial
  href: https://artifacts.apis.io/anvilogic/terms/anvilogic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anvilogic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anvilogic/privacy/anvilogic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anvilogic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anvilogic/compliance/anvilogic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/anvilogic-compliance.yml
- group: other
  href: https://artifacts.apis.io/anvilogic/eligibility/anvilogic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anvilogic-eligibility.yml
created: '2026-07-31'
description: Anvilogic is an Agentic SecOps platform founded in 2019 by former SOC practitioners. It runs AI automation across the security operations lifecycle — onboarding, federated search, detection engineering, and triage & investigation — on top of the SIEMs, data lakes, and storage services a security team already operates, without requiring data migration. An AI Operating System coordinates task-scoped agents over an enterprise security graph, and Blueprints chains those agents into repeatable, human-approved workflows. The platform integrates with Splunk, Snowflake, Databricks, Microsoft Sentinel, Elastic, CrowdStrike, Amazon S3, and dozens of EDR, SOAR, and workflow tools. Anvilogic exposes an OAuth 2.1 protected Model Context Protocol (MCP) server so agents and customer-configured MCP connectors can call platform tools directly.
image: https://cdn.prod.website-files.com/6a4cfd0a31bb60a376cd1ee9/6a68af2d3deeaa9baf085208_anvilogic-og-1c-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at secure.anvilogic.com over HTTP.
  name: Anvilogic MCP Server
  slug: anvilogic
modified: '2026-10-06'
name: Anvilogic
nav: Providers
network: true
overview: 'Anvilogic is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Security Operations, and Detection Engineering.


  Anvilogic''s developer surface includes documentation, getting-started guide, engineering blog, signup flow, pricing, support, authentication, and 24 more developer resources.'
plans:
- name: Anvilogic Plans Pricing
  plan_count: 10
  slug: anvilogic-plans-pricing
random_paper: 36
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 37.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.66
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 38.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anvilogic/anvilogic-2026-08-07T161428.png
security:
- kind: authentication
  name: Anvilogic Authentication
  slug: anvilogic-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Anvilogic Domain Security
  slug: anvilogic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Anvilogic Trust Center
  slug: anvilogic-trust-center
  summary_line: SOC 2, SOC 2 Type 2, ISO 27001, ISO/IEC 27001:2022, Data Privacy Framework, CSA AI Trustworthy Pledge
slug: anvilogic
tags:
- Company
- Security
- Cybersecurity
- Security Operations
- Detection Engineering
- SIEM
- Threat Detection
- Artificial Intelligence
- Agents
- MCP
- Data Lake
website: https://www.anvilogic.com/
---
