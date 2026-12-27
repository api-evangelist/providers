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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cuevr's API v1 and webhooks connect the proposal software to CRMs and automation tools (Make, n8n, Zapier). Requests are authenticated with organization access keys prefixed cuevr_ and scoped (clients
  name: Cuevr API v1
  slug: cuevr-api-v1
- description: Public, read-only MCP server (Streamable HTTP) advertised in www.cuevr.com/llms.txt; no key or account needed. It lets AI agents search cuevr.com, see plans, price a quote and read the user documentat
  name: Cuevr Public MCP Server
  slug: cuevr-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/cuevr-com/plans/cuevr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cuevr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cuevr-com/conventions/cuevr-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cuevr-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/cuevr-com/conventions/cuevr-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cuevr-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cuevr-com/authentication/cuevr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cuevr-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cuevr-com/scopes/cuevr-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cuevr-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/cuevr-com/lifecycle/cuevr-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cuevr-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/cuevr-com/llms/cuevr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cuevr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cuevr-com/mcp/cuevr-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cuevr-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cuevr-com/well-known/cuevr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cuevr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cuevr-com/hosts/cuevr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cuevr-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cuevr-com/integrations/cuevr-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cuevr-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cuevr-com/vendors/cuevr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cuevr-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cuevr-com/security/cuevr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuevr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cuevr.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cuevr.com/getting-started
- group: build
  title: ''
  type: Integrations
  url: https://www.cuevr.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cuevr.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.cuevr.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.cuevr.com/press
- group: operate
  title: ''
  type: Contact
  url: https://www.cuevr.com/contact-us
- group: company
  title: ''
  type: AboutUs
  url: https://www.cuevr.com/about-us
- group: start
  title: ''
  type: Demo
  url: https://www.cuevr.com/demo
- group: other
  title: ''
  type: Accessibility
  url: https://www.cuevr.com/accessibility
- group: start
  title: ''
  type: Login
  url: https://app.cuevr.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cuevr.com/cgv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cuevr.com/privacy-policy
- group: commercial
  title: ''
  type: LegalNotices
  url: https://www.cuevr.com/legal-notices
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cuevr
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cuevr
- group: other
  title: ''
  type: X
  url: https://x.com/cuevr
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@cuevr
- group: commercial
  href: https://artifacts.apis.io/cuevr-com/terms/cuevr-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cuevr-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cuevr-com/privacy/cuevr-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cuevr-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cuevr-com/eligibility/cuevr-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cuevr-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cuevr-com/ai-preferences/cuevr-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cuevr-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cuevr-com/data-license/cuevr-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cuevr-com-data-license.yml
created: '2026-11-04'
description: Cuevr is AI-assisted sales proposal software covering deal qualification, an on-brand proposal builder, RFP responses, interactive web proposals, built-in e-signature and proposal tracking, with team templates and an API and webhooks for CRM integration. It also exposes an MCP server at www.cuevr.com/mcp for AI agents. The cuevr.com website and the Cuevr application (app.cuevr.com) are published by Aetherly, a French société par actions simplifiée registered in Nantes (RCS 941 153 561), based in Basse-Goulaine, France.
image: https://www.cuevr.com/medias/site/partage/cuevr-partage-en.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.cuevr.com; 13 tools listed.
  name: Cuevr Public MCP Server
  slug: cuevr-public-mcp-server
modified: '2026-11-04'
name: Cuevr
nav: Providers
network: true
overview: 'Cuevr is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Proposals, E-Signature, RFP, and Sales Enablement.


  Cuevr''s developer surface includes authentication, getting-started guide, pricing, engineering blog, YouTube channel, and 31 more developer resources.'
plans:
- name: Cuevr Plans Pricing
  plan_count: 2
  slug: cuevr-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Cuevr Rate Limits
  slug: cuevr-com-rate-limits
scopes:
- name: Cuevr Scopes
  scope_count: 7
  slug: cuevr-com-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 29.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.36
  coverage:
    artifact_dirs: 22
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 78.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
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
security:
- kind: authentication
  name: Cuevr Authentication
  slug: cuevr-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cuevr Domain Security
  slug: cuevr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cuevr-com
tags:
- Company
- Sales Proposals
- E-Signature
- RFP
- Sales Enablement
- Artificial Intelligence
- MCP
- Webhook
website: https://www.cuevr.com/
---
