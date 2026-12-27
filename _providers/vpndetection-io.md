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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 2
  name: VPNDetection Agentic Access
  operation_count: 23
  slug: vpndetection-io-agentic-access
  summary_line: 23 operations · 8 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.vpndetection.io
  baseurl_source: declared
  description: Who the credential belongs to, and what it may do.
  name: VPNDetection Account API
  slug: vpndetection-io-account-api
- baseURL: https://api.vpndetection.io
  baseurl_source: declared
  description: Creating, listing and rotating credentials.
  name: VPNDetection API keys API
  slug: vpndetection-io-api-keys-api
- baseURL: https://api.vpndetection.io
  baseurl_source: declared
  description: Obtaining and revoking tokens.
  name: VPNDetection Authorization API
  slug: vpndetection-io-authorization-api
- baseURL: https://api.vpndetection.io
  baseurl_source: declared
  description: List and download the licensed databases.
  name: VPNDetection Database API
  slug: vpndetection-io-database-api
- baseURL: https://api.vpndetection.io
  baseurl_source: declared
  description: What your key may spend, and what it has.
  name: VPNDetection Entitlement API
  slug: vpndetection-io-entitlement-api
- baseURL: https://api.vpndetection.io
  baseurl_source: declared
  description: Classify an IP address.
  name: VPNDetection Lookup API
  slug: vpndetection-io-lookup-api
- baseURL: https://api.vpndetection.io
  baseurl_source: declared
  description: The organization it is scoped to.
  name: VPNDetection Organization API
  slug: vpndetection-io-organization-api
artifact_total: 23
asyncapis:
- description: ''
  name: Vpndetection Io Webhooks
  slug: vpndetection-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vpndetection-io/capabilities/vpndetection-io-capability-edges.yml
  title: VPNDetection Business Capability Map
  type: CapabilityMap
  url: capabilities/vpndetection-io-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/vpndetection-io/integrations/vpndetection-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vpndetection-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/vpndetection-io/changelog/vpndetection-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vpndetection-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vpndetection-io/well-known/vpndetection-io-s3-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vpndetection-io-s3-security.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vpndetection.io/get-started/first-lookup.mdx
- group: agent
  href: https://artifacts.apis.io/vpndetection-io/agentic-access/vpndetection-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vpndetection-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vpndetection-io/plans/vpndetection-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vpndetection-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vpndetection-io/rules/vpndetection-io-rules.yml
  title: ''
  type: Spectral
  url: rules/vpndetection-io-rules.yml
- group: design
  href: https://artifacts.apis.io/vpndetection-io/json-ld/vpndetection-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vpndetection-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/vpndetection-io/vocabulary/vpndetection-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vpndetection-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vpndetection-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vpndetection-io/asyncapi/vpndetection-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vpndetection-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vpndetection-io/data-model/vpndetection-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vpndetection-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/vpndetection-io/cli/vpndetection-io-cli.yml
  title: ''
  type: CLI
  url: cli/vpndetection-io-cli.yml
- group: design
  href: https://artifacts.apis.io/vpndetection-io/conventions/vpndetection-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vpndetection-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://vpndetection.io/aup
- group: auth
  href: https://artifacts.apis.io/vpndetection-io/authentication/vpndetection-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vpndetection-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/vpndetection-io/errors/vpndetection-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vpndetection-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vpndetection-io/conformance/vpndetection-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vpndetection-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vpndetection-io/llms/vpndetection-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vpndetection-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/vpndetection-io/well-known/vpndetection-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vpndetection-io-security.txt
- group: auth
  href: https://artifacts.apis.io/vpndetection-io/well-known/vpndetection-io-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vpndetection-io-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/vpndetection-io/well-known/vpndetection-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vpndetection-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/vpndetection-io/well-known/vpndetection-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vpndetection-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/vpndetection-io/well-known/vpndetection-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vpndetection-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/vpndetection-io/hosts/vpndetection-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vpndetection-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/vpndetection-io/packages/vpndetection-io-packages.yml
  title: ''
  type: SDKs
  url: packages/vpndetection-io-packages.yml
- group: build
  href: https://artifacts.apis.io/vpndetection-io/packages/vpndetection-io-packages.yml
  title: ''
  type: Packages
  url: packages/vpndetection-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vpndetection.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vpndetection.io/privacy
- group: start
  title: ''
  type: Login
  url: https://app.vpndetection.io/auth/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vpndetection-io
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/vpndetection-io/cli/releases
- group: auth
  href: https://artifacts.apis.io/vpndetection-io/security/vpndetection-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vpndetection-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vpndetection-io/security/vpndetection-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vpndetection-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vpndetection.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vpndetection.io/
- group: docs
  title: ''
  type: APIReference
  url: https://vpndetection.io/api
- group: commercial
  title: ''
  type: Pricing
  url: https://vpndetection.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://vpndetection.io/blog
created: '2026-11-14'
description: VPNDetection provides a comprehensive API service that classifies any IP address as VPN, residential proxy, hosting server, Tor node, CDN, relay, or public proxy, and supplies operator details. The platform offers extensive databases, bulk lookup tools, CLI, MCP integration, and SDKs across multiple languages, enabling developers and enterprises to detect and mitigate VPN and proxy traffic in real time. No key is needed to try VPNDetection's API, and a free API key answers every field up to a daily limit; paid plans add volume. Data is updated daily and covers millions of IPs.
image: https://vpndetection.io/opengraph-image.jpg
json_schemas:
- name: DatabaseMetadata
  property_count: 9
  slug: vpndetection-io-database-metadata
- name: Database
  property_count: 12
  slug: vpndetection-io-database
- name: Download
  property_count: 11
  slug: vpndetection-io-download
- name: LookupResponse
  property_count: 23
  slug: vpndetection-io-lookup-response
- name: OauthMetadata
  property_count: 14
  slug: vpndetection-io-oauth-metadata
- name: TokenResponse
  property_count: 7
  slug: vpndetection-io-token-response
jsonld:
- class_count: 46
  name: Vpndetection Io Context
  property_count: 155
  slug: vpndetection-io-context
layout: provider
modified: '2026-12-05'
name: VPNDetection
nav: Providers
network: true
overview: 'VPNDetection publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, API keys API, Authorization API, and 4 more. Tagged areas include VPN, IP, Security, Data, and Detection.


  The VPNDetection catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  VPNDetection''s developer surface includes changelog, getting-started guide, CLI, authentication, documentation, API reference, pricing, and 33 more developer resources.'
plans:
- name: VPNDetection Plans Pricing
  plan_count: 3
  slug: vpndetection-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: VPNDetection Rate Limits
  slug: vpndetection-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: VPNDetection API Rules
  rule_count: 70
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 10
  slug: vpndetection-io-rules
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.0
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 59.9
    discoverability: 91.1
    operational_transparency: 35.7
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VPNDetection Authentication
  slug: vpndetection-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: VPNDetection Domain Security
  slug: vpndetection-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VPNDetection Vulnerability Disclosure
  slug: vpndetection-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: vpndetection-io-manage-api-keys
  slug: vpndetection-io-manage-api-keys
  url: https://artifacts.apis.io/vpndetection-io/skills/vpndetection-io-manage-api-keys.md
slug: vpndetection-io
tags:
- VPN
- IP
- Security
- Data
- Detection
website: https://vpndetection.io/
---
