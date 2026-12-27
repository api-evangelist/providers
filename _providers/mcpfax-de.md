---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: mcpfax Agentic Access
  operation_count: 9
  slug: mcpfax-de-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://mcpfax.de/api/v1
  baseurl_source: declared
  description: The Balance API from mcpfax, for balance.
  name: mcpfax Balance API
  slug: mcpfax-de-balance-api
- baseURL: https://mcpfax.de/api/v1
  baseurl_source: declared
  description: The Contacts API from mcpfax, for contacts.
  name: mcpfax Contacts API
  slug: mcpfax-de-contacts-api
- baseURL: https://mcpfax.de/api/v1
  baseurl_source: declared
  description: The Fax API from mcpfax, for fax.
  name: mcpfax Fax API
  slug: mcpfax-de-fax-api
- baseURL: https://mcpfax.de/api/v1
  baseurl_source: declared
  description: The Faxes API from mcpfax, for faxes.
  name: mcpfax Faxes API
  slug: mcpfax-de-faxes-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/mcpfax-de/agentic-access/mcpfax-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mcpfax-de-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mcpfax-de/plans/mcpfax-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcpfax-de-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcpfax-de/rules/mcpfax-de-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpfax-de-rules.yml
- group: agent
  href: https://artifacts.apis.io/mcpfax-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mcpfax-de/conventions/mcpfax-de-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mcpfax-de-conventions.yml
- group: design
  href: https://artifacts.apis.io/mcpfax-de/conventions/mcpfax-de-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mcpfax-de-conventions.yml
- group: start
  href: https://artifacts.apis.io/mcpfax-de/sandbox/mcpfax-de-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mcpfax-de-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/mcpfax-de/security/mcpfax-de-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mcpfax-de-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/mcpfax-de/lifecycle/mcpfax-de-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mcpfax-de-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mcpfax-de/lifecycle/mcpfax-de-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mcpfax-de-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mcpfax-de/errors/mcpfax-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mcpfax-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mcpfax-de/conformance/mcpfax-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpfax-de-conformance.yml
- group: other
  href: https://artifacts.apis.io/mcpfax-de/overlays/mcpfax-de-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mcpfax-de-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mcpfax-de/llms/mcpfax-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpfax-de-llms.txt
- group: build
  href: https://artifacts.apis.io/mcpfax-de/mcp/mcpfax-de-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mcpfax-de-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mcpfax-de/mcp/mcpfax-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mcpfax-de-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mcpfax-de/well-known/mcpfax-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpfax-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpfax-de/hosts/mcpfax-de-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mcpfax-de-hosts.yml
- group: build
  href: https://artifacts.apis.io/mcpfax-de/integrations/mcpfax-de-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mcpfax-de-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/mcpfax-de/packages/mcpfax-de-packages.yml
  title: ''
  type: SDKs
  url: packages/mcpfax-de-packages.yml
- group: build
  href: https://artifacts.apis.io/mcpfax-de/packages/mcpfax-de-packages.yml
  title: ''
  type: Packages
  url: packages/mcpfax-de-packages.yml
- group: auth
  href: https://artifacts.apis.io/mcpfax-de/scopes/mcpfax-de-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mcpfax-de-scopes.yml
- group: auth
  href: https://artifacts.apis.io/mcpfax-de/authentication/mcpfax-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcpfax-de-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://mcpfax.de
- group: docs
  title: ''
  type: Documentation
  url: https://mcpfax.de/connect.php?lang=en
- group: docs
  title: ''
  type: APIReference
  url: https://mcpfax.de/api.php
- group: start
  title: ''
  type: GettingStarted
  url: https://mcpfax.de/guide.php
- group: operate
  title: ''
  type: FAQ
  url: https://mcpfax.de/faq.php
- group: build
  title: ''
  type: Integrations
  url: https://mcpfax.de/integrations.php
- group: commercial
  title: ''
  type: Pricing
  url: https://mcpfax.de/pricing.php
- group: start
  title: ''
  type: SignUp
  url: https://mcpfax.de/register.php
- group: start
  title: ''
  type: Login
  url: https://mcpfax.de/login.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpfax.de/legal.php?p=agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpfax.de/legal.php?p=datenschutz
- group: commercial
  title: ''
  type: LegalNotice
  url: https://mcpfax.de/legal.php?p=impressum
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Ploetzeneder/mcpfax
- group: operate
  title: ''
  type: Support
  url: mailto:support@mcpfax.de
- group: auth
  href: https://artifacts.apis.io/mcpfax-de/security/mcpfax-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcpfax-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcpfax-de/security/mcpfax-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpfax-de-domain-security.yml
created: '2026-12-24'
description: mcpfax (mcpfax.de) is an online fax service operated by PIT Webservices GmbH of Groß-Enzersdorf, Austria. It sends faxes to international destinations from AI assistants such as Claude and ChatGPT through a hosted Model Context Protocol (MCP) server, from a REST API with code examples, from a browser, and through Zapier, Make and n8n integrations. Billing is prepaid per page with no subscription.
image: https://mcpfax.de/assets/og.jpg
layout: provider
mcp_servers:
- description: Hosted remote MCP server (Streamable HTTP) operated by PIT Webservices GmbH for sending outbound faxes, quoting prices, checking status, and managing a fax address book. The provider states there is n
  name: mcpfax MCP server
  slug: mcpfax-mcp-server
modified: '2026-12-24'
name: mcpfax
nav: Providers
network: true
overview: 'mcpfax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Balance API, Contacts API, Fax API, and 1 more. Tagged areas include Company, Fax, Online Fax, MCP, and Messaging.


  The mcpfax catalog on APIs.io includes 1 Spectral governance ruleset.


  mcpfax''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, FAQ, pricing, and 32 more developer resources.'
plans:
- name: mcpfax Plans Pricing
  plan_count: 4
  slug: mcpfax-de-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: mcpfax Rate Limits
  slug: mcpfax-de-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: mcpfax API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: mcpfax-de-rules
scopes:
- name: mcpfax Scopes
  scope_count: 1
  slug: mcpfax-de-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.84
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 54.1
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: mcpfax Authentication
  slug: mcpfax-de-authentication
  summary_line: oauth2/http-bearer-api-key · 2 schemes
- kind: domain-security
  name: mcpfax Domain Security
  slug: mcpfax-de-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: mcpfax Vulnerability Disclosure
  slug: mcpfax-de-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: address-book
  slug: mcpfax-de-address-book
  url: https://artifacts.apis.io/mcpfax-de/skills/mcpfax-de-address-book.md
- name: manage-faxes
  slug: mcpfax-de-manage-faxes
  url: https://artifacts.apis.io/mcpfax-de/skills/mcpfax-de-manage-faxes.md
- name: send-fax
  slug: mcpfax-de-send-fax
  url: https://artifacts.apis.io/mcpfax-de/skills/mcpfax-de-send-fax.md
slug: mcpfax-de
tags:
- Company
- Fax
- Online Fax
- MCP
- Messaging
- Communications
- Austria
website: https://mcpfax.de
---
