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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: MarleyFetch Agentic Access
  operation_count: 1
  slug: marleyfetch-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.marleyfetch.com/v1
  baseurl_source: declared
  description: Send a single email now, or queue it for background delivery.
  name: MarleyFetch Email API
  slug: marleyfetch-com-email-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/marleyfetch-com/capabilities/marleyfetch-com-capability-edges.yml
  title: MarleyFetch Business Capability Map
  type: CapabilityMap
  url: capabilities/marleyfetch-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/marleyfetch-com/agentic-access/marleyfetch-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marleyfetch-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/marleyfetch-com/plans/marleyfetch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marleyfetch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/marleyfetch-com/rules/marleyfetch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/marleyfetch-com-rules.yml
- group: design
  href: https://artifacts.apis.io/marleyfetch-com/vocabulary/marleyfetch-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marleyfetch-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/marleyfetch-com/authentication/marleyfetch-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marleyfetch-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/marleyfetch-com/conformance/marleyfetch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marleyfetch-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marleyfetch-com/llms/marleyfetch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marleyfetch-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/marleyfetch-com/mcp/marleyfetch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marleyfetch-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/marleyfetch-com/well-known/marleyfetch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marleyfetch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/marleyfetch-com/hosts/marleyfetch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marleyfetch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/marleyfetch-com/vendors/marleyfetch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marleyfetch-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/marleyfetch-com/packages/marleyfetch-com-packages.yml
  title: ''
  type: SDKs
  url: packages/marleyfetch-com-packages.yml
- group: build
  href: https://artifacts.apis.io/marleyfetch-com/packages/marleyfetch-com-packages.yml
  title: ''
  type: Packages
  url: packages/marleyfetch-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.marleyfetch.com/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.marleyfetch.com`
- group: auth
  href: https://artifacts.apis.io/marleyfetch-com/security/marleyfetch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marleyfetch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marleyfetch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.marleyfetch.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.marleyfetch.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://marleyfetch.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marleyfetch.com/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marleyfetch.com/terms
created: '2026-11-17'
description: MarleyFetch provides an email sending service tailored for AI agents. It lets developers connect Gmail, Microsoft 365, Amazon SES, SendGrid or any SMTP account and send email through a simple HTTPS API. The platform handles credential encryption, rate‑limiting, retries and delivery logs, ensuring that emails are sent as the user without exposing credentials. MarleyFetch offers a free tier and paid plans with unlimited SMTP connections, templates, and API tokens, targeting API‑first teams that need reliable, scalable email delivery integrated with AI workflows.
image: https://marleyfetch.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.marleyfetch.com.
  name: MarleyFetch MCP Server
  slug: marleyfetch-com-mcp-yml
modified: '2026-11-17'
name: MarleyFetch
nav: Providers
network: true
overview: 'MarleyFetch publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Email API. Tagged areas include Email, Artificial Intelligence, Software-as-a-Service, and Automation.


  The MarleyFetch catalog on APIs.io includes 1 Spectral governance ruleset.


  MarleyFetch''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: MarleyFetch Plans Pricing
  plan_count: 2
  slug: marleyfetch-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: MarleyFetch API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: marleyfetch-com-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.03
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 49.3
    developer_ergonomics: 51.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/marleyfetch-com/marleyfetch-com-2026-12-08T230234.png
security:
- kind: authentication
  name: MarleyFetch Authentication
  slug: marleyfetch-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MarleyFetch Domain Security
  slug: marleyfetch-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: marleyfetch-com
tags:
- Email
- Artificial Intelligence
- Software-as-a-Service
- Automation
website: https://marleyfetch.com/
---
