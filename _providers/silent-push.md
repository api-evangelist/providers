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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.silentpush.com/api/v1/merge-api/
  baseurl_source: declared
  description: Unified REST gateway for Silent Push threat intelligence. Sections cover Enrich (single and bulk domain, IPv4 and IPv6 enrichment plus IP diversity), Export (CSV, JSON, TXT, RPZ, STIX), Feeds, Feed In
  name: Silent Push API
  slug: silent-push-api
- description: SaaS-hosted Model Context Protocol server announced in Release 6.0 (2026-06-12, beta). Exposes 33 read-only investigation tools across enrichment, PADNS, reputation, live scanning and SPQL fingerprint
  name: Silent Push MCP Server
  slug: silent-push-mcp-server
artifact_total: 11
collections:
- collection_type: postman
  name: Silent Push Web Scanner Quick Help Requests
  slug: postman-silent-push-web-scanner
common:
- group: auth
  href: https://artifacts.apis.io/silent-push/security/silent-push-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silent-push-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.silentpush.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.silentpush.com/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://help.silentpush.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://help.silentpush.com/apidocs/perform-a-live-scan
- group: start
  title: ''
  type: GettingStarted
  url: https://help.silentpush.com/docs/get-started-with-api
- group: operate
  title: ''
  type: Support
  url: https://www.silentpush.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.silentpush.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Silent-Push
- group: start
  title: ''
  type: SignUp
  url: https://explore.silentpush.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.silentpush.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.silentpush.com/privacy-policy/
- group: build
  href: https://artifacts.apis.io/silent-push/postman/silent-push-web-scanner.postman_collection.json
  title: ''
  type: Postman
  url: postman/silent-push-web-scanner.postman_collection.json
- group: agent
  href: https://artifacts.apis.io/silent-push/llms/silent-push-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silent-push-llms.txt
- group: agent
  href: https://artifacts.apis.io/silent-push/well-known/silent-push-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/silent-push-well-known.yml
- group: agent
  href: https://artifacts.apis.io/silent-push/mcp/silent-push-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/silent-push-mcp.yml
- group: build
  href: https://artifacts.apis.io/silent-push/mcp/silent-push-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/silent-push-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/silent-push/packages/silent-push-packages.yml
  title: ''
  type: Packages
  url: packages/silent-push-packages.yml
- group: build
  href: https://artifacts.apis.io/silent-push/packages/silent-push-packages.yml
  title: ''
  type: SDKs
  url: packages/silent-push-packages.yml
- group: build
  href: https://artifacts.apis.io/silent-push/cli/silent-push-cli.yml
  title: ''
  type: CLI
  url: cli/silent-push-cli.yml
- group: operate
  href: https://artifacts.apis.io/silent-push/changelog/silent-push-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/silent-push-changelog.yml
- group: design
  href: https://artifacts.apis.io/silent-push/lifecycle/silent-push-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/silent-push-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/silent-push/authentication/silent-push-authentication.yml
  title: ''
  type: Authentication
  url: authentication/silent-push-authentication.yml
- group: design
  href: https://artifacts.apis.io/silent-push/conventions/silent-push-conventions.yml
  title: ''
  type: Conventions
  url: conventions/silent-push-conventions.yml
- group: design
  href: https://artifacts.apis.io/silent-push/errors/silent-push-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/silent-push-problem-types.yml
- group: design
  href: https://artifacts.apis.io/silent-push/conformance/silent-push-conformance.yml
  title: ''
  type: Conformance
  url: conformance/silent-push-conformance.yml
- group: design
  href: https://artifacts.apis.io/silent-push/data-model/silent-push-data-model.yml
  title: ''
  type: DataModel
  url: data-model/silent-push-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/silent-push/plans/silent-push-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/silent-push-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/silent-push/rate-limits/silent-push-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/silent-push-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/silent-push/security/silent-push-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/silent-push-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.silentpush.com/responsible-disclosure/
- group: commercial
  href: https://artifacts.apis.io/silent-push/terms/silent-push-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/silent-push-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/silent-push/privacy/silent-push-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silent-push-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/silent-push/eligibility/silent-push-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/silent-push-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/silent-push/ai-preferences/silent-push-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/silent-push-ai-preferences.yml
created: '2026-08-27'
description: Silent Push is a preemptive cyber defense company that maps adversary infrastructure before it is weaponized, using a continuously scanned view of the global DNS, web content, certificate and WHOIS landscape. Its platform turns that data into Indicators of Future Attack (IOFA), risk scores for domains and IP addresses, and threat intelligence feeds that security teams push into SIEM, SOAR and blocking infrastructure. The developer surface is a REST API gateway at api.silentpush.com covering enrichment, Passive Active DNS (PADNS), live web scanning and screenshots, SPQL search, feed and indicator CRUD, Threat Check, TLP reports and export in CSV, JSON, TXT, RPZ and STIX formats, authenticated with an x-api-key header. Silent Push also runs a hosted Model Context Protocol server that exposes 33 read-only investigation tools to MCP-compatible AI clients over OAuth 2.1.
finops:
- has_sources: true
  method: derived
  name: Silent Push Finops
  primary_unit: ''
  service_category: ''
  slug: silent-push-finops
  template: true
image: https://www.silentpush.com/wp-content/uploads/Silent-Push-Logo-@2x.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.silentpush.com over HTTP requiring OAuth; 33 tools listed.
  name: Silent Push MCP Server
  slug: silent-push
modified: '2026-08-27'
name: Silent Push
nav: Providers
network: true
overview: 'Silent Push is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Threat Intelligence, Cybersecurity, and DNS.


  Silent Push''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, CLI, and 28 more developer resources.'
plans:
- name: Silent Push Plans Pricing
  plan_count: 2
  slug: silent-push-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Silent Push Rate Limits
  slug: silent-push-rate-limits
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 32.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.69
  coverage:
    artifact_dirs: 29
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 71.6
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 33.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silent-push/silent-push-2026-09-02T155457.png
security:
- kind: authentication
  name: Silent Push Authentication
  slug: silent-push-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Silent Push Domain Security
  slug: silent-push-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Silent Push Vulnerability Disclosure
  slug: silent-push-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Silent Push Trust Center
  slug: silent-push-trust-center
  summary_line: trust center published
slug: silent-push
tags:
- Company
- Security
- Threat Intelligence
- Cybersecurity
- DNS
- Domain Intelligence
- Passive DNS
- Data Enrichment
- Threat Feeds
- WHOIS
- MCP
website: https://www.silentpush.com/
---
