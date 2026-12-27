---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Signatoro Agentic Access
  operation_count: 1
  slug: signatoro-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Fetch saved email signatures for individuals, AI assistants, or company agents.
  name: Signatoro Signature API
  slug: signatoro-signature-api
artifact_total: 8
asyncapis:
- description: ''
  name: Signatoro Com Webhooks
  slug: signatoro-com-webhooks
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://signatoro.com/docs/install-signature/agent
- group: agent
  href: https://artifacts.apis.io/signatoro-com/agentic-access/signatoro-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signatoro-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/signatoro-com/plans/signatoro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signatoro-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signatoro-com/rules/signatoro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/signatoro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/signatoro-com/asyncapi/signatoro-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/signatoro-com-webhooks.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/BlastraIO/signatoro-mcp-plugin/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/signatoro-com/conformance/signatoro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signatoro-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signatoro-com/llms/signatoro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signatoro-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/signatoro-com/mcp/signatoro-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signatoro-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/signatoro-com/well-known/signatoro-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signatoro-com-security.txt
- group: agent
  href: https://artifacts.apis.io/signatoro-com/well-known/signatoro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signatoro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/signatoro-com/hosts/signatoro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signatoro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/signatoro-com/vendors/signatoro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signatoro-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/signatoro-com/security/signatoro-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signatoro-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signatoro-com/security/signatoro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signatoro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signatoro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://signatoro.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://signatoro.com/email-signature-api
- group: operate
  title: ''
  type: Support
  url: https://signatoro.com/contact
- group: company
  title: ''
  type: Blog
  url: https://signatoro.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://signatoro.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://signatoro.com/auth/sign-up?next=/home/create-team
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signatoro.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signatoro.com/privacy-policy
created: '2026-11-24'
description: Signatoro provides AI‑enhanced email signature solutions that let businesses create, manage, and deploy dynamic signatures across teams. The platform supports signatures for humans and AI agents, integrates with major email providers, and offers a marketplace of templates. Signatoro aims to improve brand consistency, compliance, and analytics for email communications.
image: https://signatoro.com/en/opengraph-image?bb334619f739484f
layout: provider
mcp_servers:
- description: Remote MCP server at signatoro.com.
  name: Signatoro MCP Server
  slug: signatoro-com-mcp-yml
modified: '2026-11-24'
name: Signatoro
nav: Providers
network: true
overview: 'Signatoro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Artificial Intelligence, Signature, Software-as-a-Service, and Marketing.


  The Signatoro catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Signatoro''s developer surface includes getting-started guide, documentation, API reference, support, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Signatoro Plans Pricing
  plan_count: 4
  slug: signatoro-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Signatoro API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: signatoro-com-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 41.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.13
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Signatoro Domain Security
  slug: signatoro-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Signatoro Vulnerability Disclosure
  slug: signatoro-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: signatoro-com
tags:
- Email
- Artificial Intelligence
- Signature
- Software-as-a-Service
- Marketing
website: https://signatoro.com/
---
