---
access_model:
  confidence: high
  label: Paid — sales-gated API key
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://runalphaloops.com/pricing
  - https://runalphaloops.com/mcp
  - https://runalphaloops.com/fmcsa-api/docs
  trial: true
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote Model Context Protocol server exposing 2.7M U.S. motor carriers as tools for LLM clients (Claude Desktop/Code, Cursor, Windsurf, VS Code Copilot, Clay). Advertises 30+ tools across six c
  name: AlphaLoops MCP Server
  slug: alphaloops-mcp-server
- baseURL: https://mcp-freight.runalphaloops.com
  baseurl_source: declared
  description: The Carriers API from AlphaLoops FMCSA Carrier Data API — 19 operation(s) for carriers.
  name: AlphaLoops FMCSA Carrier Data API Carriers API
  phrasing_intents:
  - id: getCarrierByDot
    intent: Look up a carrier by DOT number
    question: How do I get a carrier's full profile from its USDOT number?
  - id: getCarrierByMc
    intent: Look up a carrier by MC or MX docket number
    question: How do I get the FMCSA profile of a motor carrier by its MC number?
  - id: searchCarriers
    intent: Match a company to a carrier by name
    question: How do I find a carrier that matches a company name?
  - id: getCarrierAuthority
    intent: Get a carrier's operating authority history
    question: Has a carrier's operating authority been revoked or reinstated?
  - id: getCarrierTrucks
    intent: Get a carrier's truck fleet
    question: What trucks does a carrier have registered?
  - id: getCarrierTrailers
    intent: Get a carrier's trailer fleet
    question: Which trailers does a carrier operate?
  - id: getCarrierInspections
    intent: Get a carrier's roadside inspection history
    question: How many roadside inspections has a carrier had?
  - id: getCarrierCrashes
    intent: Get a carrier's crash history
    question: How many crashes has a carrier reported?
  phrasing_ops: 22
  slug: alphaloops-carriers-api
- baseURL: https://mcp-freight.runalphaloops.com
  baseurl_source: declared
  description: The Contacts API from AlphaLoops FMCSA Carrier Data API — 2 operation(s) for contacts.
  name: AlphaLoops FMCSA Carrier Data API Contacts API
  phrasing_intents:
  - id: searchContacts
    intent: Find decision-maker contacts at a carrier
    question: Who is the safety director at a carrier with a DOT number?
  - id: enrichContact
    intent: Enrich a contact profile with verified details
    question: How do I get a verified email and phone for a carrier contact?
  phrasing_ops: 2
  slug: alphaloops-contacts-api
- baseURL: https://mcp-freight.runalphaloops.com
  baseurl_source: declared
  description: The Inspections API from AlphaLoops FMCSA Carrier Data API — 2 operation(s) for inspections.
  name: AlphaLoops FMCSA Carrier Data API Inspections API
  phrasing_intents:
  - id: getInspectionViolations
    intent: List violations from a roadside inspection
    question: What violations were found in a specific roadside inspection?
  - id: getVinInspectionHistory
    intent: Look up inspection history for a VIN
    question: Which DOT numbers has a given VIN been inspected under?
  phrasing_ops: 2
  slug: alphaloops-inspections-api
- baseURL: https://mcp-freight.runalphaloops.com
  baseurl_source: declared
  description: The Vins API from AlphaLoops FMCSA Carrier Data API — 1 operation(s) for vins.
  name: AlphaLoops FMCSA Carrier Data API Vins API
  phrasing_intents:
  - id: lookupVins
    intent: Look up VIN inspection and DOT history
    question: Has a particular VIN been inspected by FMCSA?
  - id: lookupVinsBatch
    intent: Batch look up VIN inspection and DOT history
    question: Can I look up many VINs in one request?
  phrasing_ops: 2
  slug: alphaloops-vins-api
- baseURL: https://mcp-freight.runalphaloops.com
  baseurl_source: declared
  description: The Custom Data API from AlphaLoops FMCSA Carrier Data API — 3 operation(s) for custom data.
  name: AlphaLoops FMCSA Carrier Data API Custom Data API
  phrasing_intents:
  - id: getCustomDataFields
    intent: Check custom data availability and schema
    question: Is custom data enabled for my account?
  - id: listCustomData
    intent: List custom data records
    question: Which carriers have custom data records?
  - id: lookupCustomData
    intent: Look up custom data for DOT numbers
    question: Can I fetch custom data for a batch of DOT numbers?
  phrasing_ops: 3
  slug: alphaloops-custom-data-api
- baseURL: https://mcp-freight.runalphaloops.com
  baseurl_source: declared
  description: The Mc Sale Listings API from AlphaLoops FMCSA Carrier Data API — 1 operation(s) for mc sale listings.
  name: AlphaLoops FMCSA Carrier Data API Mc Sale Listings API
  phrasing_intents:
  - id: listMcSaleListings
    intent: Browse authority-for-sale listings
    question: Which MC authority-for-sale listings are posted in a given state?
  phrasing_ops: 1
  slug: alphaloops-mc-sale-listings-api
- baseURL: https://mcp-freight.runalphaloops.com
  baseurl_source: declared
  description: The Mc Sales API from AlphaLoops FMCSA Carrier Data API — 1 operation(s) for mc sales.
  name: AlphaLoops FMCSA Carrier Data API Mc Sales API
  phrasing_intents:
  - id: listMcSales
    intent: List authority-for-sale records
    question: Which motor carriers have their authority for sale?
  phrasing_ops: 1
  slug: alphaloops-mc-sales-api
- baseURL: https://mcp-freight.runalphaloops.com
  baseurl_source: declared
  description: The Peer Groups API from AlphaLoops FMCSA Carrier Data API — 1 operation(s) for peer groups.
  name: AlphaLoops FMCSA Carrier Data API Peer Groups API
  phrasing_intents:
  - id: listPeerGroups
    intent: List safety-benchmark peer groups
    question: What peer groups can I benchmark carrier safety against?
  phrasing_ops: 1
  slug: alphaloops-peer-groups-api
artifact_total: 22
collections:
- collection_type: open
  name: AlphaLoops FMCSA Carrier Data API
  slug: open-alphaloops-fmcsa-carrier-data-api
common:
- group: other
  href: https://artifacts.apis.io/alphaloops/capabilities/alphaloops-capability-edges.yml
  title: AlphaLoops FMCSA Carrier Data API Business Capability Map
  type: CapabilityMap
  url: capabilities/alphaloops-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/alphaloops/plans/alphaloops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alphaloops-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alphaloops/rate-limits/alphaloops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alphaloops-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://runalphaloops.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.runalphaloops.com/
- group: other
  href: https://artifacts.apis.io/alphaloops/overlays/alphaloops-fmcsa-carrier-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alphaloops-fmcsa-carrier-data-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/alphaloops/security/alphaloops-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alphaloops-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/alphaloops/security/alphaloops-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alphaloops-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alphaloops/security/alphaloops-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/alphaloops-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alphaloops/security/alphaloops-trust-center.yml
  title: ''
  type: Compliance
  url: security/alphaloops-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/alphaloops/security/alphaloops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphaloops-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/alphaloops/authentication/alphaloops-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alphaloops-authentication.yml
- group: build
  href: https://artifacts.apis.io/alphaloops/packages/alphaloops-packages.yml
  title: ''
  type: Packages
  url: packages/alphaloops-packages.yml
- group: build
  href: https://artifacts.apis.io/alphaloops/packages/alphaloops-packages.yml
  title: ''
  type: SDKs
  url: packages/alphaloops-packages.yml
- group: build
  href: https://artifacts.apis.io/alphaloops/cli/alphaloops-cli.yml
  title: ''
  type: CLI
  url: cli/alphaloops-cli.yml
- group: agent
  href: https://artifacts.apis.io/alphaloops/well-known/alphaloops-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alphaloops-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alphaloops/mcp/alphaloops-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alphaloops-mcp.yml
- group: build
  href: https://artifacts.apis.io/alphaloops/mcp/alphaloops-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/alphaloops-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alphaloops/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/alphaloops/llms/alphaloops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alphaloops-llms.txt
- group: design
  href: https://artifacts.apis.io/alphaloops/conformance/alphaloops-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alphaloops-conformance.yml
- group: design
  href: https://artifacts.apis.io/alphaloops/conventions/alphaloops-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alphaloops-conventions.yml
- group: design
  href: https://artifacts.apis.io/alphaloops/lifecycle/alphaloops-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alphaloops-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/alphaloops/lifecycle/alphaloops-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/alphaloops-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.runalphaloops.com
- group: operate
  href: https://artifacts.apis.io/alphaloops/lifecycle/alphaloops-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/alphaloops-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/alphaloops/changelog/alphaloops-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alphaloops-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://runalphaloops.com/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://runalphaloops.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://runalphaloops.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RunAlphaLoop
- group: start
  title: ''
  type: Login
  url: https://alphafreight.runalphaloops.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runalphaloops.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runalphaloops.com/privacy
- group: build
  title: ''
  type: Integrations
  url: https://runalphaloops.com/integrations
- group: commercial
  href: https://artifacts.apis.io/alphaloops/terms/alphaloops-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alphaloops-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alphaloops/privacy/alphaloops-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alphaloops-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alphaloops/compliance/alphaloops-compliance.yml
  title: ''
  type: Attestations
  url: compliance/alphaloops-compliance.yml
- group: other
  href: https://artifacts.apis.io/alphaloops/eligibility/alphaloops-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alphaloops-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alphaloops/ai-preferences/alphaloops-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alphaloops-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alphaloops/data-license/alphaloops-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alphaloops-data-license.yml
created: '2026-07-07'
description: The carrier data layer for freight — FMCSA motor-carrier intelligence covering carrier profiles, authority & insurance history, VIN-level fleet data, roadside inspections, crashes, corporate connections, decision-maker contacts, and risk/watchlist monitoring. Exposes a REST API, a live OpenAPI 3.1 contract, a hosted MCP server with 30+ tools, and published Python/TypeScript SDKs plus a CLI.
finops:
- has_sources: true
  method: derived
  name: AlphaLoops FMCSA Carrier Data API Finops
  primary_unit: 1,000 credits/mo
  service_category: ''
  slug: alphaloops-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alphaloops.png
layout: provider
mcp_servers:
- description: ''
  name: AlphaLoops FMCSA Carrier Data API MCP Server
  slug: mcp
modified: '2026-10-06'
name: AlphaLoops FMCSA Carrier Data API
nav: Providers
network: true
overview: 'AlphaLoops FMCSA Carrier Data API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Carriers API, Contacts API, Inspections API, and 6 more. Tagged areas include fmcsa api, safer web api, dot lookup, carrier data, and Freight.


  The AlphaLoops FMCSA Carrier Data API catalog on APIs.io includes 1 Spectral governance ruleset.


  AlphaLoops FMCSA Carrier Data API''s developer surface includes engineering blog, authentication, CLI, changelog, pricing, support, and 35 more developer resources.'
plans:
- name: AlphaLoops FMCSA Carrier Data API Plans Pricing
  plan_count: 8
  slug: alphaloops-plans-pricing
- name: AlphaLoops FMCSA Carrier Data API Price Estimates
  plan_count: 0
  slug: alphaloops-price-estimates
random_paper: 35
rate_limits:
- limit_count: 5
  name: AlphaLoops FMCSA Carrier Data API Rate Limits
  slug: alphaloops-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: AlphaLoops FMCSA Carrier Data API API Rules
  rule_count: 67
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 7
  slug: alphaloops-rules
score:
  band: exemplar
  composite: 74.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    base: 71.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.09
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 66.7
    developer_ergonomics: 73.8
    discoverability: 78.3
    operational_transparency: 76.2
  previous_composite: 74.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/alphaloops/alphaloops-2026-07-25T195758.png
security:
- kind: authentication
  name: AlphaLoops FMCSA Carrier Data API Authentication
  slug: alphaloops-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AlphaLoops FMCSA Carrier Data API Domain Security
  slug: alphaloops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AlphaLoops FMCSA Carrier Data API Vulnerability Disclosure
  slug: alphaloops-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: AlphaLoops FMCSA Carrier Data API Trust Center
  slug: alphaloops-trust-center
  summary_line: SOC 2 Type II, ISO 27001, NIST Cybersecurity Framework, COBIT
skill_count: 2
skills:
- name: alphaloops-carrier-prospecting
  slug: alphaloops-carrier-prospecting
  url: https://artifacts.apis.io/alphaloops/skills/alphaloops-carrier-prospecting.md
- name: alphaloops-carrier-vetting
  slug: alphaloops-carrier-vetting
  url: https://artifacts.apis.io/alphaloops/skills/alphaloops-carrier-vetting.md
slug: alphaloops
tags:
- fmcsa api
- safer web api
- dot lookup
- carrier data
- Freight
- Trucking
- Motor Carrier
- fleet intelligence
- Sales Intelligence
- MCP Server
- Contact Enrichment
- Risk Management
- Fraud Prevention
website: https://www.runalphaloops.com/
---
