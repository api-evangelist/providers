---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: other
  title: ''
  type: Leadership
  url: https://achilleshq.ai/leadership
- group: build
  href: https://artifacts.apis.io/credda-io/cli/credda-io-cli.yml
  title: ''
  type: CLI
  url: cli/credda-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/credda-io/lifecycle/credda-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/credda-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/credda-io/lifecycle/credda-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/credda-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/credda-io/mcp/credda-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/credda-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/credda-io/well-known/credda-io-achilleshq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/credda-io-achilleshq-security.txt
- group: agent
  href: https://artifacts.apis.io/credda-io/well-known/credda-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/credda-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/credda-io/hosts/credda-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/credda-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/credda-io/packages/credda-io-packages.yml
  title: ''
  type: SDKs
  url: packages/credda-io-packages.yml
- group: build
  href: https://artifacts.apis.io/credda-io/packages/credda-io-packages.yml
  title: ''
  type: Packages
  url: packages/credda-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://achilleshq.ai/trust
- group: auth
  title: ''
  type: Security
  url: https://achilleshq.ai/services/security
- group: auth
  href: https://artifacts.apis.io/credda-io/security/credda-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/credda-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/credda-io/security/credda-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credda-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://credda.io/
- group: docs
  title: ''
  type: Documentation
  url: https://achilleshq.ai/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/achilleshq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://achilleshq.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://achilleshq.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://achilleshq.ai/contact
- group: company
  title: ''
  type: About
  url: https://achilleshq.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/creddaai/
created: '2026-12-24'
description: 'Credda is the company behind the Credda Trust MCP server and SDKs, which exposed a verifiable, counterparty-confirmed trust score and signed W3C credentials to AI agents. Credda has since retired that trust-score product: api.credda.io now redirects to its website, and credda.io redirects to achilleshq.ai, where the same company (contact addresses at credda.io) presents Achilles, pre-release code security and quality software for teams shipping agent-written code, offered through a waitlist with a CLI, API, MCP and CI integration described but not yet public.'
image: https://achilleshq.ai/achilles-og-card.png
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 17 tools listed.
  name: Credda Trust MCP server
  slug: credda-trust-mcp-server
modified: '2026-12-24'
name: Credda
nav: Providers
network: true
overview: 'Credda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trust, Verifiable Credentials, MCP, and Code Security.


  Credda''s developer surface includes CLI, documentation, support, and 19 more developer resources.'
plans:
- name: Credda Plans Pricing
  plan_count: 0
  slug: credda-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Credda Rate Limits
  slug: credda-io-rate-limits
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 19.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.05
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 60.0
    operational_transparency: 21.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Credda Domain Security
  slug: credda-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Credda Vulnerability Disclosure
  slug: credda-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: credda-io
tags:
- Company
- Trust
- Verifiable Credentials
- MCP
- Code Security
- Developer Tools
- AI Agents
website: https://credda.io/
---
