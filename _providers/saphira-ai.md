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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Token-authenticated HTTP API of the Saphira platform used by the first-party saphira Python client to fetch requirement parameter values, upload artifacts, update test status, add requirements and sav
  name: Saphira Platform API
  slug: saphira-platform-api
- description: Remote Model Context Protocol server on the Mintlify-hosted Saphira documentation site that lets an MCP client search the docs. It is protected by OAuth 2.0 (scope mcp:search) advertised through prote
  name: Saphira Documentation MCP Server
  slug: saphira-docs-mcp
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/saphira-ai/integrations/saphira-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/saphira-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/saphira-ai/cli/saphira-ai-cli.yml
  title: ''
  type: CLI
  url: cli/saphira-ai-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.saphira.ai/security-compliance
- group: auth
  href: https://artifacts.apis.io/saphira-ai/security/saphira-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/saphira-ai-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/saphira-ai/well-known/saphira-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saphira-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/saphira-ai/hosts/saphira-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/saphira-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/saphira-ai/vendors/saphira-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/saphira-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/saphira-ai/packages/saphira-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/saphira-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/saphira-ai/packages/saphira-ai-packages.yml
  title: ''
  type: Packages
  url: packages/saphira-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/saphira-ai/security/saphira-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saphira-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saphira.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.saphira.ai
- group: company
  title: ''
  type: Blog
  url: https://www.saphira.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.saphira.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saphira.ai/terms
- group: start
  title: ''
  type: Login
  url: https://prod.saphira.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/saphira-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/saphira_ai
- group: other
  title: ''
  type: CaseStudies
  url: https://www.saphira.ai/case-studies
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.saphira.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.saphira.ai/security-compliance
coverage:
  checked: '2026-12-23'
  detail: docs.saphira.ai (Mintlify) redirects every page, including /llms.txt, to /login, and its docs MCP answers 401 with an OAuth challenge, so the only public description of the token API at prod.saphira.ai is the README of the saphira client on PyPI.
  evidence:
  - status: 302
    url: https://docs.saphira.ai/
  - status: 302
    url: https://docs.saphira.ai/llms.txt
  - status: 401
    url: https://docs.saphira.ai/mcp
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Saphira AI builds AI agents for engineering complex physical systems such as robots, autonomous vehicles and industrial machinery. The platform investigates failures, reasons across system evidence, and turns risks into traceable requirements and validation plans, covering FMEA, HARA/TARA safety and security analysis, change impact and test planning, with in-house safety engineers reviewing generated analyses. It deploys on-premises, in a customer VPC or as SaaS. Developer documentation at docs.saphira.ai is behind a customer login; a first-party Python client (saphira on PyPI) reads and updates requirement parameters and test status against prod.saphira.ai with an account API token.
image: https://www.saphira.ai/images/Logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.saphira.ai requiring OAuth; 1 tool listed.
  name: Saphira documentation MCP (Mintlify)
  slug: saphira-documentation-mcp-mintlify
modified: '2026-12-23'
name: Saphira AI
nav: Providers
network: true
overview: 'Saphira AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Robotics, and Safety Engineering.


  Saphira AI''s developer surface includes CLI, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Saphira AI Plans Pricing
  plan_count: 0
  slug: saphira-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Saphira AI Rate Limits
  slug: saphira-ai-rate-limits
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 15.1
      score: 25.3
      weight: 0.15
    base: 22.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.34
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 0.0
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
  name: Saphira AI Authentication
  slug: saphira-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Saphira AI Domain Security
  slug: saphira-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Saphira AI Trust Center
  slug: saphira-ai-trust-center
  summary_line: SOC 2 Type II
slug: saphira-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Robotics
- Safety Engineering
- Requirements Management
- Validation
- Systems Engineering
website: https://saphira.ai
---
