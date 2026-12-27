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
    agent_skills: documented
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI email knowledge-recovery service. Captured company email is optimized and stored in an isolated per-tenant vector database, then exposed to AI agents through an official MCP server (email_search to
  name: mxHERO Mail2Cloud Advanced (AI Email Knowledge)
  slug: mxhero-mail2cloud-advanced-ai-email-knowledge
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/mxhero/plans/mxhero-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mxhero-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://mxhero.com
- group: other
  title: ''
  type: Products
  url: https://www.mxhero.com/products
- group: docs
  title: ''
  type: Documentation
  url: https://mxhero.helpjuice.com/en_US/mxhero-ai
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.mxhero.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://web-new.mxhero.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www2.mxhero.com/products-pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mxhero.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mxhero.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mxaiorg
- group: agent
  href: https://artifacts.apis.io/mxhero/mcp/mxhero-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mxhero-mcp.yml
- group: build
  href: https://artifacts.apis.io/mxhero/packages/mxhero-packages.yml
  title: ''
  type: Packages
  url: packages/mxhero-packages.yml
- group: auth
  href: https://artifacts.apis.io/mxhero/authentication/mxhero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mxhero-authentication.yml
- group: agent
  href: https://artifacts.apis.io/mxhero/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mxhero/llms/mxhero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mxhero-llms.txt
- group: auth
  href: https://artifacts.apis.io/mxhero/security/mxhero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mxhero-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mxhero/terms/mxhero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mxhero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mxhero/privacy/mxhero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mxhero-privacy-policy.yml
created: '2026-07-17'
description: 'mxHERO Inc. is the pioneer of email-to-cloud content management, based in San Francisco and a long-time Box partner. Its Mail2Cloud platform is a bridge that intelligently captures email and attachments (in-flight or at-rest) over SMTP/S and IMAP/S and routes them, bi-directionally, into cloud content platforms such as Box, Egnyte, Microsoft OneDrive, Google Drive, and Dropbox — without retaining the content itself. Mail2Cloud Advanced adds an AI email-knowledge layer: captured email is deduplicated, metadata-preserved, and stored in an isolated per-tenant vector database that an official Model Context Protocol (MCP) server exposes to AI agents for secure email search and knowledge recovery, with a V3 REST API for dataset and S/MIME management.'
image: https://mxhero.com/wp-content/uploads/2021/03/mxhero-logo.png
layout: provider
mcp_servers:
- description: Official mxHERO Mail2Cloud Advanced MCP server. Provides AI agents with secure, multi-account email search and knowledge recovery over a company's captured email data, stored in an isolated per-tenant
  name: mxHero MCP Server
  slug: mxhero-mcp-server
modified: '2026-07-20'
name: mxHero
nav: Providers
network: true
overview: 'mxHero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Cloud Storage, Content Management, and Email to Cloud.


  mxHero''s developer surface includes documentation, engineering blog, pricing, authentication, and 14 more developer resources.'
plans:
- name: mxHero Plans Pricing
  plan_count: 12
  slug: mxhero-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 21.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.07
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.8
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.1
  provenance:
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mxhero/mxhero-2026-08-07T184502.png
security:
- kind: authentication
  name: mxHero Authentication
  slug: mxhero-authentication
  summary_line: token/apiKey · 2 schemes
- kind: domain-security
  name: mxHero Domain Security
  slug: mxhero-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Search company email knowledge with mxHERO
  slug: mxhero-email-knowledge-search
  url: https://artifacts.apis.io/mxhero/skills/mxhero-email-knowledge-search.md
slug: mxhero
tags:
- Company
- Email
- Cloud Storage
- Content Management
- Email to Cloud
- Artificial Intelligence
- MCP
- Email Search
- Compliance
- Collaboration
website: https://mxhero.com
---
