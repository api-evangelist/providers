---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP endpoint of the Armorer Console, advertised by the OAuth protected-resource document at https://console.armorerlabs.com/.well-known/oauth-protected-resource (resource_name "Armorer Console", autho
  name: Armorer Console MCP
  slug: armorer-console-mcp
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/armorer-labs/plans/armorer-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/armorer-labs-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/armorer-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/armorer-labs/cli/armorer-labs-cli.yml
  title: ''
  type: CLI
  url: cli/armorer-labs-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://armorerlabs.com/trust
- group: auth
  href: https://artifacts.apis.io/armorer-labs/authentication/armorer-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/armorer-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/armorer-labs/conformance/armorer-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/armorer-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/armorer-labs/llms/armorer-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/armorer-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/armorer-labs/mcp/armorer-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/armorer-labs-mcp.yml
- group: auth
  href: https://artifacts.apis.io/armorer-labs/well-known/armorer-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/armorer-labs-security.txt
- group: agent
  href: https://artifacts.apis.io/armorer-labs/well-known/armorer-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/armorer-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/armorer-labs/hosts/armorer-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/armorer-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/armorer-labs/integrations/armorer-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/armorer-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/armorer-labs/vendors/armorer-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/armorer-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/armorer-labs/packages/armorer-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/armorer-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/armorer-labs/packages/armorer-labs-packages.yml
  title: ''
  type: Packages
  url: packages/armorer-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/armorer-labs/security/armorer-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/armorer-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/armorer-labs/security/armorer-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/armorer-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/armorer-labs/security/armorer-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armorer-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://armorerlabs.com
- group: company
  title: ''
  type: Blog
  url: https://armorerlabs.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArmorerLabs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://armorerlabs.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://armorerlabs.com/terms
- group: auth
  title: ''
  type: Security
  url: https://armorerlabs.com/security
- group: start
  title: ''
  type: Login
  url: https://console.armorerlabs.com
- group: other
  title: ''
  type: RSSFeed
  url: https://armorerlabs.com/rss.xml
created: '2026-12-09'
description: Armorer Labs makes security for apps, APIs and AI agents. Its Armorer platform assesses web apps, APIs, internal tools and AI agents the way an AI attacker would and writes fixes that engineers approve, while Armorer Guard, its runtime protection, blocks agent actions sent through it that break your rules. Founded in 2026 by Daniel Begimher (CEO) and Cristian Leo (CTO), who previously built and evaluated AI security systems at AWS, the company is backed by Y Combinator (F26), is an AWS Partner listed in AWS Marketplace, and offers a web console for customers.
image: https://armorerlabs.com/og/home.png
layout: provider
mcp_servers:
- description: MCP endpoint of the Armorer Console, advertised by the provider's own OAuth 2.0 protected-resource metadata document (RFC 9728). Armorer Labs publishes no documentation or tool list for it.
  name: Armorer Console
  slug: armorer-console
modified: '2026-12-09'
name: Armorer Labs
nav: Providers
network: true
overview: 'Armorer Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Application Security, API Security, and AI Agents.


  Armorer Labs'' developer surface includes CLI, authentication, engineering blog, and 23 more developer resources.'
plans:
- name: Armorer Labs Plans Pricing
  plan_count: 1
  slug: armorer-labs-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Armorer Labs Rate Limits
  slug: armorer-labs-rate-limits
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.36
      facet: regulatory
      mean: 15.1
      score: 37.5
      weight: 0.15
    base: 31.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.82
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Armorer Labs Authentication
  slug: armorer-labs-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Armorer Labs Domain Security
  slug: armorer-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Armorer Labs Vulnerability Disclosure
  slug: armorer-labs-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Armorer Labs Trust Center
  slug: armorer-labs-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: stand
  slug: armorer-labs-stand
  url: https://artifacts.apis.io/armorer-labs/skills/armorer-labs-stand.md
slug: armorer-labs
tags:
- Company
- Security
- Application Security
- API Security
- AI Agents
- AI Security
- Runtime Protection
website: https://armorerlabs.com
---
