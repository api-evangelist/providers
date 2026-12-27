---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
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
    auth_clarity: open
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
  score: 12.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public, read-only remote MCP server (streamable HTTP, no authentication) published by CashPlanet Limited for searching African Living Memory editorial entries, Kweku Anansi Herbarium botanical identit
  name: Kweku Anansi MCP Server
  slug: kweku-anansi-mcp
- description: Read-only plug-in tools that AI assistants such as ChatGPT or Claude can call without an account, each its own MCP server over streamable HTTP under kwekuanansi.ai/mcp/. They include Africa Contacts (
  name: KwekuAnansi.ai Plug-in MCP Servers
  slug: plug-ins
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/kwekuanansi-ai/plans/kwekuanansi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kwekuanansi-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kwekuanansi-ai/changelog/kwekuanansi-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kwekuanansi-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/kwekuanansi-ai/conventions/kwekuanansi-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kwekuanansi-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kwekuanansi-ai/authentication/kwekuanansi-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kwekuanansi-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/kwekuanansi-ai/llms/kwekuanansi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kwekuanansi-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/kwekuanansi-ai/hosts/kwekuanansi-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kwekuanansi-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/kwekuanansi-ai/integrations/kwekuanansi-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kwekuanansi-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kwekuanansi-ai/vendors/kwekuanansi-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kwekuanansi-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kwekuanansi-ai/security/kwekuanansi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kwekuanansi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kwekuanansi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://kwekuanansi.ai/plugins
- group: commercial
  title: ''
  type: Pricing
  url: https://kwekuanansi.ai/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kwekuanansi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kwekuanansi.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CashPlanet-Limited
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://kwekuanansi.ai/privacy
created: '2026-12-24'
description: 'KwekuAnansi.ai is an AI companion for people in Ghana, published by CashPlanet Limited, that answers by text and voice in English and, as they are built, in Ghanaian languages. For AI assistants and agents it publishes a set of read-only, no-sign-in Model Context Protocol servers over streamable HTTP: a hosted Kweku Anansi connection for African Living Memory, Herbarium botanical records, Ga/Twi lexical entries, reviewed opportunities and PrepMaster exam practice, plus plug-in tools such as Africa Contacts (customer-care, complaints and emergency numbers of organisations in Kenya and Nigeria, each read on the organisation''s own website), Ghana Contacts, Ghana and Africa Scam Check, Ghana in Numbers, Ghana Pay and Tax, Africa Take-Home Pay, Money Sums, Exam Grades and Entry, Work Abroad Check, Ghana Gov Guide, Ghana Translate, Akan Proverbs, Akan Day Names and the Kweku Anansi Herbarium.'
image: https://kwekuanansi.ai/characters/kweku-anansi/conversation-avatar-share.jpg
layout: provider
mcp_servers:
- description: ''
  name: KwekuAnansi.ai MCP Server
  slug: mcp
- description: ''
  name: KwekuAnansi.ai MCP Server
  slug: africa-contacts
modified: '2026-12-24'
name: KwekuAnansi.ai
nav: Providers
network: true
overview: 'KwekuAnansi.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, Ghana, and Africa.


  KwekuAnansi.ai''s developer surface includes changelog, authentication, documentation, pricing, and 12 more developer resources.'
plans:
- name: KwekuAnansi.ai Plans Pricing
  plan_count: 1
  slug: kwekuanansi-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: KwekuAnansi.ai Rate Limits
  slug: kwekuanansi-ai-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 22.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.2
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: KwekuAnansi.ai Authentication
  slug: kwekuanansi-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: KwekuAnansi.ai Domain Security
  slug: kwekuanansi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: kwekuanansi-ai
tags:
- Company
- Artificial Intelligence
- MCP
- Ghana
- Africa
- Kenya
- Nigeria
- Public Information
- Fraud Prevention
- Language
website: https://kwekuanansi.ai/
---
