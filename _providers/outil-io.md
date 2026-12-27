---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that gives AI assistants access to an Outil project - pages, contacts, campaigns, sales, courses, videos and workflows - within the role granted.
  name: Outil.io MCP Server
  slug: outil-io-mcp-server
- description: Inbound data paths into an Outil project - external-form endpoints (JSON, form-encoded or multipart up to 64 KB, secret in URL or header) that create or update contacts, and workflow webhooks that acc
  name: Outil.io API and Webhooks
  slug: outil-io-api-and-webhooks
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/outil-io/rate-limits/outil-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/outil-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/outil-io/conventions/outil-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/outil-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/outil-io/conventions/outil-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/outil-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/outil-io/authentication/outil-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/outil-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/outil-io/llms/outil-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outil-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/outil-io/mcp/outil-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/outil-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/outil-io/well-known/outil-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outil-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/outil-io/hosts/outil-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/outil-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/outil-io/integrations/outil-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/outil-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/outil-io/packages/outil-io-packages.yml
  title: ''
  type: SDKs
  url: packages/outil-io-packages.yml
- group: build
  href: https://artifacts.apis.io/outil-io/packages/outil-io-packages.yml
  title: ''
  type: Packages
  url: packages/outil-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/outil-io/security/outil-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outil-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outil.io/
- group: docs
  title: ''
  type: Documentation
  url: https://outil.io/api-webhooks
- group: docs
  title: ''
  type: MCPServerDocumentation
  url: https://outil.io/serveur-mcp
- group: build
  title: ''
  type: Integrations
  url: https://outil.io/integrations
- group: agent
  title: ''
  type: LLMsTxt
  url: https://outil.io/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://outil.io/support
- group: start
  title: ''
  type: SignUp
  url: https://outil.io/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outil.io/conditions
- group: commercial
  title: ''
  type: LegalNotice
  url: https://outil.io/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outil.io/confidentialite
created: '2026-12-25'
description: Outil.io is a French-language all-in-one marketing platform for entrepreneurs, published by REPHI CONSULTING SAS (Chilly-Mazarin, France). One account bundles website and landing-page building (including cloning an existing site), a CRM with unified inbox and prospecting, email/SMS/WhatsApp/Telegram campaigns, booking calendar, video meetings and webinars, online courses, slides, a video studio, quotes and invoices, payments (Stripe, PayPal, Mobile Money), workflows and AI agents. Developers can push data in through external-form endpoints and webhooks, and AI assistants can drive a project through Outil's remote MCP server (Streamable HTTP, OAuth or API key).
image: https://outil.io/brand/outil-symbol.png
json_schemas:
- name: Outil Io Mcp Tools List
  property_count: 0
  slug: outil-io-mcp-tools-list
layout: provider
mcp_servers:
- description: 'Official remote MCP server (Streamable HTTP) operated by Outil.io. https://outil.io/mcp exposes the whole project; eight focused servers expose subsets. Auth by OAuth (scope mcp) or a project API key '
  name: Outil.io MCP Server
  slug: outil-io-mcp-server
modified: '2026-12-25'
name: Outil.io
nav: Providers
network: true
overview: 'Outil.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, CRM, Website Builder, and Email Marketing.


  Outil.io''s developer surface includes authentication, documentation, support, signup flow, and 18 more developer resources.'
plans:
- name: Outil.io Plans Pricing
  plan_count: 0
  slug: outil-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Outil.io Rate Limits
  slug: outil-io-rate-limits
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 23.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.66
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.4
    catalog_earned_first_party: 8.0
    catalog_gap: 69.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 32.6
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Outil.io Authentication
  slug: outil-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Outil.io Domain Security
  slug: outil-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: outil-io
tags:
- Company
- Marketing
- CRM
- Website Builder
- Email Marketing
- Marketing Automation
- Payments
- MCP
- Webhook
- French
website: https://outil.io/
---
