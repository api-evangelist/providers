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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/superhuman/plans/superhuman-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superhuman-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.superhuman.com/rss/
- group: company
  title: ''
  type: Website
  url: https://superhuman.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://superhuman.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://superhuman.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://coda.io/developers/apis/v1
- group: agent
  href: https://artifacts.apis.io/superhuman/mcp/superhuman-mcp.yml
  title: Superhuman Mail & Docs MCP servers
  type: MCPServer
  url: mcp/superhuman-mcp.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.superhuman.com
- group: design
  href: https://artifacts.apis.io/superhuman/lifecycle/superhuman-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/superhuman-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/superhuman/security/superhuman-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/superhuman-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.superhuman.com
- group: auth
  href: https://artifacts.apis.io/superhuman/security/superhuman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superhuman-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.superhuman.com
- group: operate
  title: ''
  type: Support
  url: https://help.superhuman.com
- group: commercial
  title: ''
  type: Pricing
  url: https://superhuman.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://superhuman.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superhuman.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superhuman.com/legal/privacy-policy
- group: company
  title: ''
  type: Partners
  url: https://superhuman.com/partners
- group: commercial
  href: https://artifacts.apis.io/superhuman/terms/superhuman-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superhuman-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superhuman/privacy/superhuman-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superhuman-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superhuman/compliance/superhuman-compliance.yml
  title: ''
  type: Attestations
  url: compliance/superhuman-compliance.yml
- group: other
  href: https://artifacts.apis.io/superhuman/eligibility/superhuman-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superhuman-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/superhuman/ai-preferences/superhuman-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/superhuman-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/superhuman/data-license/superhuman-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/superhuman-data-license.yml
created: '2026-07-17'
description: 'Superhuman is an AI-native productivity platform built around a fast email client (Mail), collaborative documents (Docs, formerly Coda), a proactive AI assistant (Superhuman Go), the Grammarly writing assistant, Calendar, and Databases. Following the combination of Superhuman, Grammarly, and Coda, the company operates a developer platform: first-party Model Context Protocol (MCP) servers for Mail and Docs that let AI clients such as Claude, ChatGPT, and Cursor act on a user''s mail and document context; a Superhuman Agents SDK and Docs SDK for extending the surface; and REST APIs for Docs, Docs Admin, Grammarly, and audit logs. Security posture is published through a SafeBase trust center with SOC 2 Type 2 and ISO/IEC 27001/27017/27018/27701 attestations, and service health is tracked on a public Atlassian status page.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superhuman.png
layout: provider
mcp_servers:
- description: Remote MCP server at help.superhuman.com.
  name: Superhuman Mail & Docs MCP servers
  slug: superhuman-mail-docs-mcp-servers
modified: '2026-10-06'
name: Superhuman
nav: Providers
network: true
overview: 'Superhuman is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Productivity, Artificial Intelligence, and Email Client.


  Superhuman''s developer surface includes documentation, API reference, engineering blog, support, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Superhuman Plans Pricing
  plan_count: 4
  slug: superhuman-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 30.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.37
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 51.7
    operational_transparency: 14.3
  previous_composite: 30.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/superhuman/superhuman-2026-09-02T161236.png
security:
- kind: domain-security
  name: Superhuman Domain Security
  slug: superhuman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Superhuman Trust Center
  slug: superhuman-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
slug: superhuman
tags:
- Company
- Email
- Productivity
- Artificial Intelligence
- Email Client
- Documents
- MCP
- Agents
- Communications
website: https://superhuman.com
---
