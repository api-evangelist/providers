---
access_model:
  confidence: high
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://metadata.io/pricing
  - https://metadata.io/mcp-server
  - https://metadata.io/developers/quickstart.html
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp-server.metadata.io
  baseurl_source: declared
  description: The Health API from Metadata — 1 operation(s) for health.
  name: Metadata Health API
  slug: metadata-health-api
- baseURL: https://mcp-server.metadata.io
  baseurl_source: declared
  description: The Mcp API from Metadata — 1 operation(s) for mcp.
  name: Metadata MCP API
  slug: metadata-mcp-api
artifact_total: 15
collections:
- collection_type: open
  name: MCP Metadata Server
  slug: open-metadata-mcp-server
common:
- group: commercial
  href: https://artifacts.apis.io/metadata/plans/metadata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metadata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/metadata/rate-limits/metadata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metadata-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://metadata.io/feed.xml
- group: other
  href: https://artifacts.apis.io/metadata/overlays/metadata-mcp-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/metadata-mcp-server-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/metadata/mcp/metadata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/metadata-mcp.yml
- group: agent
  href: https://artifacts.apis.io/metadata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://metadata.io
- group: operate
  title: ''
  type: Support
  url: https://help.metadata.io/
- group: company
  title: ''
  type: Blog
  url: https://metadata.io/resources/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://metadata.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://platform.metadata.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metadata.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metadata.io/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/metadata/security/metadata-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/metadata-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://metadata.io/trust-compliance
- group: auth
  href: https://artifacts.apis.io/metadata/security/metadata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metadata-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://metadata.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://metadata.io/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://metadata.io/developers/tools/
- group: start
  title: ''
  type: GettingStarted
  url: https://metadata.io/developers/quickstart.html
- group: operate
  title: ''
  type: StatusPage
  url: https://metadata.io/developers/status.html
- group: agent
  href: https://artifacts.apis.io/metadata/llms/metadata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metadata-llms.txt
- group: agent
  href: https://artifacts.apis.io/metadata/well-known/metadata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metadata-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/metadata/terms/metadata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/metadata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/metadata/privacy/metadata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metadata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/metadata/compliance/metadata-compliance.yml
  title: ''
  type: Attestations
  url: compliance/metadata-compliance.yml
- group: other
  href: https://artifacts.apis.io/metadata/eligibility/metadata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/metadata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/metadata/ai-preferences/metadata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/metadata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/metadata/data-license/metadata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/metadata-data-license.yml
created: '2026-07-17'
description: 'Metadata (metadata.io) is a B2B marketing automation and demand-generation platform that uses AI agents to plan, execute, and optimize paid advertising campaigns across LinkedIn, Meta (Facebook and Instagram), Google Search and Display, Reddit, and Bing. Its core products are Metadata Campaigns (automated full-funnel paid campaign execution), Metadata Audiences with the patented MetaMatch B2B audience engine for precision targeting, and Metadata Insights for real-time, revenue-focused performance analytics. The platform connects to ad channels, CRMs (Salesforce, HubSpot), and marketing automation platforms (Marketo, Pardot) to run multivariate campaign testing at scale and optimize for pipeline and revenue rather than lead volume. Backed by 500 Global and Partech. Metadata publishes no public REST API. Its developer surface is MCP-native: the MetadataONE MCP server at mcp-server.metadata.io/mcp exposes 141 documented tools across audiences, campaigns, creatives, offers, keywords,
  ad extensions, analytics and integrations, so an agent can build an audience, generate on-brand creative, assemble a campaign and launch real paid spend without a REST client or an SDK. Developer docs, a quickstart, an authentication and scopes reference and the full tool catalog are published at metadata.io/developers/.'
finops:
- has_sources: true
  method: derived
  name: Metadata Finops
  primary_unit: ''
  service_category: ''
  slug: metadata-finops
  template: true
image: https://metadata.io/wp-content/uploads/2025/06/IMG-20250618-WA0007.webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp-server.metadata.io; 141 tools listed.
  name: Metadata MCP Server (MetadataONE)
  slug: metadata-mcp-server-metadataone
modified: '2026-10-06'
name: Metadata
nav: Providers
network: true
overview: 'Metadata publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Health API and MCP API. Tagged areas include Company, Marketing, Marketing Automation, Demand Generation, and Advertising.


  The Metadata catalog on APIs.io includes 1 Spectral governance ruleset.


  Metadata''s developer surface includes support, engineering blog, pricing, documentation, API reference, getting-started guide, and 23 more developer resources.'
plans:
- name: Metadata Plans Pricing
  plan_count: 0
  slug: metadata-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Metadata Rate Limits
  slug: metadata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Metadata API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: metadata-rules
scopes:
- name: Metadata Scopes
  scope_count: 7
  slug: metadata-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 48.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.13
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 47.4
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 51.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/metadata/metadata-2026-08-07T172641.png
security:
- kind: authentication
  name: Metadata Authentication
  slug: metadata-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Metadata Domain Security
  slug: metadata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Metadata Trust Center
  slug: metadata-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001, ISO/IEC 27701, GDPR, CCPA, CSA STAR
skill_count: 3
skills:
- name: metadata-audience-build-and-estimate
  slug: metadata-audience-build-and-estimate
  url: https://artifacts.apis.io/metadata/skills/metadata-audience-build-and-estimate.md
- name: metadata-launch-multichannel-campaign
  slug: metadata-launch-multichannel-campaign
  url: https://artifacts.apis.io/metadata/skills/metadata-launch-multichannel-campaign.md
- name: metadata-performance-and-pipeline-reporting
  slug: metadata-performance-and-pipeline-reporting
  url: https://artifacts.apis.io/metadata/skills/metadata-performance-and-pipeline-reporting.md
slug: metadata
tags:
- Company
- Marketing
- Marketing Automation
- Demand Generation
- Advertising
- B2B
- Artificial Intelligence
- MCP
- AI Agents
- Paid Media
- Account Based Marketing
website: https://metadata.io
---
