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
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP, beta) for Doply''s Google Play closed testing service. Without a key it answers FAQ search, requirements, service information and contact; with an Authorization: Bea'
  name: Doply MCP Server
  slug: doply-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/doply-io/plans/doply-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doply-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/doply-io/conventions/doply-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doply-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/doply-io/authentication/doply-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doply-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/doply-io/llms/doply-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doply-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/doply-io/well-known/doply-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doply-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/doply-io/hosts/doply-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/doply-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/doply-io/integrations/doply-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/doply-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/doply-io/vendors/doply-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/doply-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://doply.io/
- group: auth
  href: https://artifacts.apis.io/doply-io/security/doply-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doply-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.doply.io/en/dashboard/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.doply.io/en/dashboard
- group: operate
  title: ''
  type: Support
  url: https://www.doply.io/en/dashboard/faq
- group: company
  title: ''
  type: Blog
  url: https://www.doply.io/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.doply.io/en/dashboard/pricing-policy
- group: start
  title: ''
  type: Login
  url: https://www.doply.io/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doply.io/en/dashboard/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doply.io/en/dashboard/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.doply.io/en/dashboard/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.doply.io/en/dashboard/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.doply.io/en/dashboard/privacy-policy
created: '2026-12-24'
description: 'Doply, operated by KyuLabs in South Korea, is a done-for-you Google Play closed testing service for Android developers: it runs the closed test Google requires of new personal developer accounts on real Samsung Galaxy devices with 14-16 testers for 18 days. Doply exposes a remote, read-only MCP server (beta) so AI agents can answer FAQ and requirements questions anonymously and, with a Doply MCP key, report a customer''s test progress, daily launches, installed versions, crashes, screenshots and production access survey answers.'
image: https://www.doply.io/og-image.png?v=20261121b
layout: provider
mcp_servers:
- description: Remote MCP server at www.doply.io over streamable HTTP requiring an API key; 12 tools listed.
  name: Doply MCP Server
  slug: doply
modified: '2026-12-25'
name: Doply
nav: Providers
network: true
overview: 'Doply is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Android, Google Play, App Testing, and Mobile.


  Doply''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Doply Plans Pricing
  plan_count: 1
  slug: doply-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Doply Rate Limits
  slug: doply-io-rate-limits
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 26.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.89
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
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
  name: Doply Authentication
  slug: doply-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Doply Domain Security
  slug: doply-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: doply-io
tags:
- Company
- Android
- Google Play
- App Testing
- Mobile
- MCP
- Developer Tools
website: https://doply.io/
---
