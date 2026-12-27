---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Two Minute Warning Agentic Access
  operation_count: 121
  slug: 2mw-io-agentic-access
  summary_line: 121 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: TAXII 2.1 server exposing STIX 2.1 collections (malware families, indicators, ransomware, first-party C2 and malware-config) with the same API key and quota as the REST API, plus signed webhook subscr
  name: Two Minute Warning TAXII 2.1
  slug: taxii
- description: Hosted remote MCP server (Streamable HTTP, JSON-RPC 2.0, stateless) exposing the threat intelligence API as tools, authenticated with the caller's own API key; the same tools also ship as the @2mw/mcp
  name: Two Minute Warning MCP Server
  slug: mcp
- baseURL: https://2mw.io
  baseurl_source: declared
  description: Community+ and up.
  name: Two Minute Warning Account API
  slug: 2mw-io-account-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: 'Lookalike-domain (typosquat) monitoring for your own brands, on every paid plan from Analyst. Add a brand and its official domains with POST /typosquat/brands, confirm you control a domain, then read '
  name: Two Minute Warning Brand protection API
  slug: 2mw-io-brand-protection-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: Data Feed and OEM. Cursor-paginated full pulls and change feeds, plus the licence table for redistribution.
  name: Two Minute Warning Bulk and provenance API
  slug: 2mw-io-bulk-and-provenance-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: One call for everything we hold on a CVE, and one call that puts our record next to the fields a named vendor publicly documents. Analyst and up.
  name: Two Minute Warning Composite record and compare API
  slug: 2mw-io-composite-record-and-compare-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: Team and up.
  name: Two Minute Warning Deltas API
  slug: 2mw-io-deltas-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: Business and up. Everything under /data/intel/ comes from our own analysis of malware samples. Records state outcomes; they never name a method, tool, environment or vendor product.
  name: Two Minute Warning First-party analysis API
  slug: 2mw-io-first-party-analysis-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: Analyst and up. Needs a key.
  name: Two Minute Warning Graph API
  slug: 2mw-io-graph-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: Scored indicators, certificates, C2 candidates and reputation profiles. Analyst and up; IP and domain profiles from Team.
  name: Two Minute Warning Indicators and infrastructure API
  slug: 2mw-io-indicators-and-infrastructure-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: Entity lookups included on every plan, Community included (the free tier returns 50 results per page).
  name: Two Minute Warning Lookups API
  slug: 2mw-io-lookups-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: Analyst and up.
  name: Two Minute Warning Ransomware and news API
  slug: 2mw-io-ransomware-and-news-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: Public, no key.
  name: Two Minute Warning Resolve and identifiers API
  slug: 2mw-io-resolve-and-identifiers-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: STIX 2.1 collections at https://2mw.io/taxii2/api1/.
  name: Two Minute Warning TAXII 2.1 API
  slug: 2mw-io-taxii-2-1-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: Self-serve multi-user management for Team, Business, Data Feed and OEM plans. Served from https://f1tym1.com and authenticated with the dashboard session, not an API key. Admins only.
  name: Two Minute Warning Team API
  slug: 2mw-io-team-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: The correlation endpoints. Analyst and up.
  name: Two Minute Warning Vulnerability intelligence API
  slug: 2mw-io-vulnerability-intelligence-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: Watch a CVE, actor, malware family, ransomware group, sector or brand and get an email or a signed webhook once a day when something new matches. Listing and removing work on every plan; adding a watc
  name: Two Minute Warning Watchlist alerts API
  slug: 2mw-io-watchlist-alerts-api
- baseURL: https://2mw.io
  baseurl_source: declared
  description: Push notifications for TAXII collections. Team and up.
  name: Two Minute Warning Webhooks API
  slug: 2mw-io-webhooks-api
artifact_total: 36
asyncapis:
- description: ''
  name: 2Mw Io Webhooks Catalog
  slug: 2mw-io-webhooks-catalog
common:
- group: start
  href: https://artifacts.apis.io/2mw-io/sandbox/2mw-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/2mw-io-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/2mw-io/agentic-access/2mw-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/2mw-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/2mw-io/rate-limits/2mw-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/2mw-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/2mw-io/plans/2mw-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/2mw-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/2mw-io/rules/2mw-io-rules.yml
  title: ''
  type: Spectral
  url: rules/2mw-io-rules.yml
- group: design
  href: https://artifacts.apis.io/2mw-io/json-ld/2mw-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/2mw-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/2mw-io/vocabulary/2mw-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/2mw-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/2mw-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/2mw-io/asyncapi/2mw-io-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/2mw-io-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/2mw-io/data-model/2mw-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/2mw-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/2mw-io/conventions/2mw-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/2mw-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/2mw-io/conventions/2mw-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/2mw-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/2mw-io/lifecycle/2mw-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/2mw-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/2mw-io/lifecycle/2mw-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/2mw-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/2mw-io/errors/2mw-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/2mw-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/2mw-io/errors/2mw-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/2mw-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/2mw-io/conformance/2mw-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/2mw-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/2mw-io/mcp/2mw-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/2mw-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/2mw-io/hosts/2mw-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/2mw-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/2mw-io/integrations/2mw-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/2mw-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/2mw-io/vendors/2mw-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/2mw-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/2mw-io/packages/2mw-io-packages.yml
  title: ''
  type: SDKs
  url: packages/2mw-io-packages.yml
- group: build
  href: https://artifacts.apis.io/2mw-io/packages/2mw-io-packages.yml
  title: ''
  type: Packages
  url: packages/2mw-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/2mw-io/authentication/2mw-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/2mw-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://2mw.io/
- group: docs
  title: ''
  type: Documentation
  url: https://2mw.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://2mw.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://2mw.io/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://2mw.io/signup
- group: start
  title: ''
  type: Login
  url: https://2mw.io/signin.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://2mw.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://2mw.io/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://2mw.io/contact-us.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/f1tym1
- group: company
  title: ''
  type: Blog
  url: https://2mw.io/research/
- group: auth
  href: https://artifacts.apis.io/2mw-io/security/2mw-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/2mw-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://2mw.io/privacy.html
- group: other
  title: ''
  type: Subprocessors
  url: https://2mw.io/privacy.html
- group: operate
  title: ''
  type: IncidentNotification
  url: https://2mw.io/privacy.html
created: '2026-12-24'
description: 'Two Minute Warning (2MW), operated by Two Minute Warning LLC and described as a paid data product by f1tym1, sells curated threat intelligence for security teams and AI agents: vulnerabilities with KEV, EPSS and exploitation evidence, indicators and infrastructure, ransomware and actor tracking, brand typosquat monitoring and first-party malware analysis. It is delivered through one API key over a JSON REST API, a TAXII 2.1 server and a hosted MCP server, with tiered plans from a free Community key up to Data Feed and OEM redistribution licences.'
image: https://2mw.io/assets/og-card.png
json_schemas:
- name: BrandChallenge
  property_count: 6
  slug: 2mw-io-brand-challenge
- name: ListEnvelope
  property_count: 5
  slug: 2mw-io-list-envelope
- name: MitreAttribution
  property_count: 5
  slug: 2mw-io-mitre-attribution
- name: MonitoredBrand
  property_count: 9
  slug: 2mw-io-monitored-brand
- name: Watch
  property_count: 8
  slug: 2mw-io-watch
- name: WatchlistSecret
  property_count: 4
  slug: 2mw-io-watchlist-secret
jsonld:
- class_count: 9
  name: 2Mw Io Context
  property_count: 42
  slug: 2mw-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at 2mw.io over streamable HTTP requiring an API key; 92 tools listed.
  name: Two Minute Warning MCP Server
  slug: two-minute-warning
modified: '2026-12-24'
name: Two Minute Warning
nav: Providers
network: true
overview: 'Two Minute Warning publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Brand protection API, Bulk and provenance API, and 15 more. Tagged areas include Company, Threat Intelligence, Cybersecurity, Vulnerabilities, and MCP.


  The Two Minute Warning catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Two Minute Warning''s developer surface includes sandbox, authentication, documentation, API reference, pricing, signup flow, support, and 32 more developer resources.'
plans:
- name: Two Minute Warning Plans Pricing
  plan_count: 6
  slug: 2mw-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 11
  name: Two Minute Warning Rate Limits
  slug: 2mw-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Two Minute Warning API Rules
  rule_count: 64
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 11
  slug: 2mw-io-rules
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.4
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 50.6
    discoverability: 68.3
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Two Minute Warning Authentication
  slug: 2mw-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Two Minute Warning Domain Security
  slug: 2mw-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: enrich-indicator
  slug: 2mw-io-enrich-indicator
  url: https://artifacts.apis.io/2mw-io/skills/2mw-io-enrich-indicator.md
- name: monitor-brand-and-changes
  slug: 2mw-io-monitor-brand-and-changes
  url: https://artifacts.apis.io/2mw-io/skills/2mw-io-monitor-brand-and-changes.md
- name: prioritize-exploited-cves
  slug: 2mw-io-prioritize-exploited-cves
  url: https://artifacts.apis.io/2mw-io/skills/2mw-io-prioritize-exploited-cves.md
slug: 2mw-io
tags:
- Company
- Threat Intelligence
- Cybersecurity
- Vulnerabilities
- MCP
- TAXII
- Malware Analysis
- Ransomware
website: https://2mw.io/
---
