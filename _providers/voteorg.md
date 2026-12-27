---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agentic_commerce: platform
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
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 9.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/voteorg/mcp/voteorg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voteorg-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/voteorg/plans/voteorg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voteorg-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voteorg/components/voteorg-components.yml
  title: ''
  type: Components
  url: components/voteorg-components.yml
- group: agent
  href: https://artifacts.apis.io/voteorg/llms/voteorg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voteorg-llms.txt
- group: agent
  href: https://artifacts.apis.io/voteorg/well-known/voteorg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voteorg-well-known.yml
- group: other
  href: https://artifacts.apis.io/voteorg/hosts/voteorg-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voteorg-hosts.yml
- group: other
  href: https://artifacts.apis.io/voteorg/vendors/voteorg-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voteorg-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.vote.org/team/
- group: company
  title: ''
  type: Website
  url: https://www.vote.org/
- group: auth
  href: https://artifacts.apis.io/voteorg/security/voteorg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voteorg-domain-security.yml
- group: docs
  title: Free civic engagement tools (embed code)
  type: Documentation
  url: https://www.vote.org/technology/
- group: commercial
  title: Vote.org+ Tools features
  type: Pricing
  url: https://www.tools.vote.org/features
- group: start
  title: Request a demo of Vote.org+ Tools
  type: SignUp
  url: https://www.tools.vote.org/sign-up
- group: operate
  title: ''
  type: Support
  url: https://www.vote.org/contact/
- group: company
  title: Vote.org in the news / press
  type: Newsroom
  url: https://www.vote.org/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/votedotorg
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vote.org/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vote.org/terms/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.vote.org/privacy/
created: '2026-12-24'
description: Vote.org is a 501(c)(3) nonpartisan nonprofit that uses technology to simplify political engagement and increase turnout, especially among young people and voters of color. It runs voter tools for all 50 states and D.C. -- register to vote, verify registration, vote by mail, ballot information, election reminders, pledge to register, polling place and drop box locators -- and offers them to partner organizations as free iframe embeds or through the paid Vote.org+ premium suite with a partner dashboard and CSV data export. Vote.org does not publish a public API, SDK or machine-readable contract; its integration surface is the embeddable tools.
image: https://www.vote.org/img/og-www-default.png
layout: provider
mcp_servers:
- description: Remote MCP endpoint advertised by Vote.org's merchandise store at shop.vote.org (its llms.txt and /.well-known/ucp). The store runs on Shopify and the server (serverInfo universal-commerce 0.1.0) is S
  name: Vote.org shop (Shopify Universal Commerce Protocol) MCP server
  slug: vote-org-shop-shopify-universal-commerce-protocol-mcp-server
modified: '2026-12-24'
name: Vote.org
nav: Providers
network: true
overview: 'Vote.org is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Civic Technology, Voting, and Elections.


  Vote.org''s developer surface includes documentation, pricing, signup flow, support, and 15 more developer resources.'
plans:
- name: Vote.org Plans Pricing
  plan_count: 2
  slug: voteorg-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Vote.org Rate Limits
  slug: voteorg-rate-limits
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 13.3
      score: 15.6
      weight: 0.15
    base: 20.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 61.7
    operational_transparency: 4.8
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vote.org Domain Security
  slug: voteorg-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: voteorg
tags:
- Company
- Non-Profit
- Civic Technology
- Voting
- Elections
- Voter Registration
- Embed
website: https://www.vote.org/
---
