---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    mcp_registry_listing: listed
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://deployit.ai/security
- group: agent
  href: https://artifacts.apis.io/deployit-ai/llms/deployit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deployit-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/deployit-ai/mcp/deployit-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deployit-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/deployit-ai/well-known/deployit-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deployit-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/deployit-ai/hosts/deployit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deployit-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/deployit-ai/vendors/deployit-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deployit-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://deployit.ai/security
- group: auth
  href: https://artifacts.apis.io/deployit-ai/security/deployit-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/deployit-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/deployit-ai/security/deployit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deployit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deployit.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://app.deployit.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.deployit.ai/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://app.deployit.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: https://app.deployit.ai/support
- group: company
  title: ''
  type: Blog
  url: https://deployit.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deployit
- group: commercial
  title: ''
  type: Pricing
  url: https://deployit.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deployit.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deployit.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/deployit-ai/terms/deployit-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deployit-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deployit-ai/privacy/deployit-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deployit-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deployit-ai/compliance/deployit-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/deployit-ai-compliance.yml
- group: docs
  href: https://artifacts.apis.io/deployit-ai/ai-preferences/deployit-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deployit-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/deployit-ai/data-license/deployit-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deployit-ai-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Public website and app subdomains return HTML but no machine‑readable API specification or docs.
  evidence:
  - status: 200
    url: https://app.deployit.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: DeployIt provides a read‑only, AI‑enhanced analytics dashboard that connects to GitHub, GitLab, and Bitbucket to track developer and AI agent contributions, presenting weekly, monthly and quarterly dev‑day reports, highlighting blocked work, and offering a no‑code, quick‑setup solution for non‑technical founders and project leaders. The platform aggregates commit metadata, detects AI‑generated code, and delivers insights without installing any tools, ensuring GDPR‑compliant EU hosting and transparent privacy.
image: https://deployit.ai/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.deployit.ai.
  name: deployit-ai MCP Server
  slug: deployit-ai-mcp-yml
modified: '2026-10-30'
name: deployit-ai
nav: Providers
network: true
overview: 'deployit-ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, DevOps, Analytics, and Dashboards.


  deployit-ai''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 19.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.87
  coverage:
    artifact_dirs: 24
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deployit-ai/deployit-ai-2026-11-03T130534.png
security:
- kind: authentication
  name: deployit-ai Authentication
  slug: deployit-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: deployit-ai Domain Security
  slug: deployit-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: deployit-ai Trust Center
  slug: deployit-ai-trust-center
  summary_line: GDPR
slug: deployit-ai
tags:
- Company
- Artificial Intelligence
- DevOps
- Analytics
- Dashboards
website: https://deployit.ai/
---
