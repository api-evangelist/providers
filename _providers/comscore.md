---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/comscore/mcp/comscore-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comscore-mcp.yml
- group: agent
  href: https://artifacts.apis.io/comscore/well-known/comscore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comscore-well-known.yml
- group: other
  href: https://artifacts.apis.io/comscore/hosts/comscore-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/comscore-hosts.yml
- group: build
  href: https://artifacts.apis.io/comscore/integrations/comscore-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/comscore-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/comscore/vendors/comscore-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/comscore-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.comscore.com/about/security
- group: other
  title: ''
  type: Leadership
  url: https://www.comscore.com/about/leadership
- group: auth
  href: https://artifacts.apis.io/comscore/security/comscore-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/comscore-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/comscore/security/comscore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comscore-domain-security.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.comscore.com/
- group: company
  title: ''
  type: Website
  url: https://www.comscore.com
- group: company
  title: ''
  type: Blog
  url: https://www.comscore.com/Insights/Blog
- group: operate
  title: ''
  type: Support
  url: https://www.comscore.com/layout/set/popup/Request/Contact/Contact-Us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/comscore
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.comscore.com/About/Privacy-Policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.comscore.com/About/Terms-of-Service
- group: build
  href: https://artifacts.apis.io/comscore/packages/comscore-packages.yml
  title: ''
  type: Packages
  url: packages/comscore-packages.yml
- group: build
  href: https://artifacts.apis.io/comscore/packages/comscore-packages.yml
  title: ''
  type: SDKs
  url: packages/comscore-packages.yml
- group: commercial
  href: https://artifacts.apis.io/comscore/terms/comscore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comscore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comscore/privacy/comscore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comscore-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comscore/eligibility/comscore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comscore-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/comscore/ai-preferences/comscore-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/comscore-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/comscore/data-license/comscore-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comscore-data-license.yml
coverage:
  checked: '2026-12-21'
  detail: Comscore does not expose a public self‑serve API or developer portal
  evidence:
  - status: 200
    url: https://www.comscore.com
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Comscore is a cross-platform media measurement and audience analytics company that provides a trusted, independent currency for planning, transacting, and evaluating media across digital, social, television, streaming/CTV, movies, and programmatic advertising. Its products measure audiences, brands, and consumer behavior for media buyers and sellers, spanning advertising effectiveness, CTV and video measurement, programmatic targeting (Proximic by Comscore), social intelligence, and box-office tracking. Comscore publishes first-party audience- measurement SDKs for Android, iOS/tvOS, and Flutter used to instrument content and apps, and maintains an ISO/IEC 27001-certified trust and security program. It does not currently expose a public self-serve REST API or developer portal.
image: https://logo.clearbit.com/comscore.com
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.comscore.com over HTTP.
  name: Comscore MCP Server
  slug: comscore
modified: '2026-07-18'
name: Comscore
nav: Providers
network: true
overview: 'Comscore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Saas, Media Measurement, Audience Analytics, and Advertising.


  Comscore''s developer surface includes engineering blog, support, and 21 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 19.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.64
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 60.0
    operational_transparency: 14.3
  previous_composite: 18.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/comscore/comscore-2026-07-25T210208.png
security:
- kind: domain-security
  name: Comscore Domain Security
  slug: comscore-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Comscore Trust Center
  slug: comscore-trust-center
  summary_line: ISO 27001
slug: comscore
tags:
- Company
- Cloud Saas
- Media Measurement
- Audience Analytics
- Advertising
- Programmatic
- Streaming
- Cross-Platform Measurement
website: https://www.comscore.com
---
