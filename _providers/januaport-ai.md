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
    auth_clarity: bearer
    cli: three_quarters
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Login-free remote MCP server that serves the read-only JanuaPort installation and setup guides to AI assistants: list, read by section and search the guides. It reads or changes nothing on a customer '
  name: JanuaPort Docs MCP
  slug: januaport-docs-mcp
- description: Self-hosted MCP gateway delivered as the container image ghcr.io/januaport/januaport. Each installation exposes a tool endpoint at /mcp, curated team endpoints at /mcp/v/{slug} and an Admin-MCP at /ad
  name: JanuaPort Gateway
  slug: januaport-gateway
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/januaport-ai/plans/januaport-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/januaport-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/januaport-ai/cli/januaport-ai-cli.yml
  title: ''
  type: CLI
  url: cli/januaport-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/januaport-ai/changelog/januaport-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/januaport-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/januaport-ai/conventions/januaport-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/januaport-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/januaport-ai/security/januaport-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/januaport-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/januaport-ai/authentication/januaport-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/januaport-ai-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://januaport.ai/docs/stufenweg
- group: design
  href: https://artifacts.apis.io/januaport-ai/lifecycle/januaport-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/januaport-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/januaport-ai/llms/januaport-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/januaport-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/januaport-ai/well-known/januaport-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/januaport-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/januaport-ai/well-known/januaport-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/januaport-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/januaport-ai/hosts/januaport-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/januaport-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/januaport-ai/integrations/januaport-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/januaport-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/januaport-ai/vendors/januaport-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/januaport-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/januaport-ai/packages/januaport-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/januaport-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/januaport-ai/packages/januaport-ai-packages.yml
  title: ''
  type: Packages
  url: packages/januaport-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/januaport-ai/security/januaport-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/januaport-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/januaport-ai/security/januaport-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/januaport-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://januaport.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://januaport.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://januaport.ai/docs/starten
- group: commercial
  title: ''
  type: Pricing
  url: https://januaport.ai/preise
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://januaport.ai/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://januaport.ai/lizenz
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JanuaPort
created: '2026-12-24'
description: JanuaPort GmbH (Darmstadt, Germany) makes JanuaPort, a self-hosted, AI-native automation platform for small and mid-sized companies built around an MCP gateway. It runs as one Docker container on the customer's own server and gives AI clients such as Claude, ChatGPT and Codex governed access to ERP, accounting, mailbox, file shares and databases, with deny-by-default permissions per person, tool and action, an encrypted credential vault, field pseudonymisation and a complete audit log. There is no licence fee for an installation; the company sells fixed-price build sprints and support. A public, login-free docs MCP server serves the setup guides to AI assistants.
image: https://januaport.ai/og/start
layout: provider
mcp_servers:
- description: Remote MCP server at docs-mcp.januaport.ai over streamable HTTP; 3 tools listed.
  name: JanuaPort MCP servers
  slug: jnpt-docs
modified: '2026-12-24'
name: JanuaPort
nav: Providers
network: true
overview: 'JanuaPort is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, MCP Gateway, AI Agents, and Automation.


  JanuaPort''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, and 19 more developer resources.'
plans:
- name: JanuaPort Plans Pricing
  plan_count: 3
  slug: januaport-ai-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: JanuaPort Rate Limits
  slug: januaport-ai-rate-limits
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 33.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.97
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 85.0
    operational_transparency: 35.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: JanuaPort Authentication
  slug: januaport-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: JanuaPort Domain Security
  slug: januaport-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JanuaPort Vulnerability Disclosure
  slug: januaport-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: januaport-ai
tags:
- Company
- MCP
- MCP Gateway
- AI Agents
- Automation
- Self-Hosted
- Governance
- Germany
website: https://januaport.ai/
---
