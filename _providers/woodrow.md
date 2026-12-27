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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.woodrow.ai/security
- group: other
  href: https://artifacts.apis.io/woodrow/hosts/woodrow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/woodrow-hosts.yml
- group: build
  href: https://artifacts.apis.io/woodrow/integrations/woodrow-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/woodrow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/woodrow/vendors/woodrow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/woodrow-vendors.yml
- group: auth
  href: https://artifacts.apis.io/woodrow/security/woodrow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/woodrow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/woodrow/security/woodrow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/woodrow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.woodrow.ai/
- group: start
  title: ''
  type: Login
  url: https://agent.woodrow.ai/new
- group: start
  title: ''
  type: SignUp
  url: https://www.woodrow.ai/request-access
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.woodrow.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.woodrow.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.woodrow.ai/security
- group: build
  title: ''
  type: Integrations
  url: https://www.woodrow.ai/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/woodrow-ai/
- group: company
  title: ''
  type: About
  url: https://www.woodrow.ai/company
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.woodrow.ai/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.woodrow.ai/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.woodrow.ai/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Woodrow sells a login-gated AI agent web app (agent.woodrow.ai redirects to an Auth0 login at auth.subscript.com); its Webflow site and sitemap carry no developer docs, API reference, llms.txt or spec, and api.woodrow.ai does not resolve.
  evidence:
  - status: 200
    url: https://www.woodrow.ai/
  - status: 200
    url: https://www.woodrow.ai/sitemap.xml
  - status: 404
    url: https://www.woodrow.ai/docs
  - status: 404
    url: https://www.woodrow.ai/llms.txt
  - status: 200
    url: https://agent.woodrow.ai/new
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Woodrow (Woodrow AI) builds AI agents for repetitive finance, accounting and operations work: a customer describes a process and Woodrow builds, tests, runs and monitors the agent, rewriting recurring steps as code (TrueRun), logging every action for audit, and pausing for human review where configured. It connects to ERP, CRM, banking, document and communication tools and can drive websites without APIs (Navigator). Woodrow is SOC 2 Type II compliant and backed by First Round Capital. It publishes no public developer API; the product is a login-gated web application.'
image: https://cdn.prod.website-files.com/6973dcd88cbec9ab0e5830ee/699d9240f9ade2e0988f5147_cbec5f944f218528e8a760124ac33e48_open%20graph%20image%402x.png
layout: provider
modified: '2026-12-24'
name: Woodrow
nav: Providers
network: true
overview: 'Woodrow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Finance Automation, Accounting, and Workflow Automation.


  Woodrow''s developer surface includes signup flow and 17 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.51
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Woodrow Domain Security
  slug: woodrow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Woodrow Trust Center
  slug: woodrow-trust-center
  summary_line: SOC 2 Type II
slug: woodrow
tags:
- Company
- AI Agents
- Finance Automation
- Accounting
- Workflow Automation
- Reconciliation
website: https://www.woodrow.ai/
---
