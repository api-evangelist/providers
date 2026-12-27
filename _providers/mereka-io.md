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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A public remote MCP server (streamable HTTP, no sign-in) run by Reka, Mereka's AI front desk. Tools search Mereka's reviewed public knowledge with source URLs and as-of dates, list programmes, spaces,
  name: Mereka front desk (Reka) MCP server
  slug: mereka-front-desk-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/mereka-io/llms/mereka-io-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mereka-io-website-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mereka-io/plans/mereka-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mereka-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mereka-io/changelog/mereka-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mereka-io-changelog.yml
- group: agent
  href: https://artifacts.apis.io/mereka-io/llms/mereka-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mereka-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mereka-io/llms/mereka-io-ailab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mereka-io-ailab-llms.txt
- group: agent
  href: https://artifacts.apis.io/mereka-io/mcp/mereka-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mereka-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mereka-io/well-known/mereka-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mereka-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mereka-io/hosts/mereka-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mereka-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mereka-io/integrations/mereka-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mereka-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mereka-io/vendors/mereka-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mereka-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mereka-io/security/mereka-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mereka-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mereka.io/
- group: company
  title: ''
  type: Blog
  url: https://mereka.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.mereka.io/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://help.mereka.io/
- group: start
  title: ''
  type: Login
  url: https://app.mereka.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://hubs.mereka.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.mereka.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mereka.io/terms/
- group: company
  title: ''
  type: Newsroom
  url: https://mereka.io/collection/news/
- group: other
  title: ''
  type: Leadership
  url: https://mereka.io/our-team
- group: operate
  title: ''
  type: Contact
  url: https://mereka.io/contact/
- group: company
  title: ''
  type: About
  url: https://mereka.io/about-us/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://legal.mereka.io/privacy-policy/
- group: other
  title: ''
  type: AITransparency
  url: https://contact.mereka.io/llms.txt
created: '2026-12-25'
description: Mereka is a talent development ecosystem based in Kuala Lumpur, Malaysia, running Mereka Academy (learning programmes and online courses), Mereka Connect (a marketplace of experts, experiences, hubs, spaces and jobs), Mereka AI Lab (hands-on AI training for companies, operated by Mereka Innovative Education Sdn. Bhd., part of the Biji-biji group) and the Mereka @ Publika creative hub. Its programmatic surface is Reka, Mereka's AI front desk, published as a public remote MCP server (io.mereka.contact/front-desk in the official MCP Registry) that searches Mereka's reviewed public knowledge, lists offerings and starts enquiries with the team, with no sign-in.
layout: provider
mcp_servers:
- description: Mereka's public front desk for AI assistants -- search Mereka's reviewed public knowledge, list its spaces with prices, programmes, corporate services and courses, and start an enquiry with the Mereka
  name: Mereka front desk (Reka) MCP server
  slug: mereka-front-desk-reka-mcp-server
- description: ''
  name: Mereka MCP Server
  slug: mcp-json
modified: '2026-12-25'
name: Mereka
nav: Providers
network: true
overview: 'Mereka is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Training, Marketplace, and MCP.


  Mereka''s developer surface includes changelog, engineering blog, getting-started guide, support, pricing, and 20 more developer resources.'
plans:
- name: Mereka Plans Pricing
  plan_count: 3
  slug: mereka-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Mereka Rate Limits
  slug: mereka-io-rate-limits
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 18.4
      score: 16.9
      weight: 0.15
    base: 27.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mereka Domain Security
  slug: mereka-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mereka-io
tags:
- Company
- Education
- Training
- Marketplace
- MCP
- Artificial Intelligence
- Malaysia
- Talent Development
website: https://mereka.io/
---
